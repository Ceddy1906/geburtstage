"""Holiday greetings part of the manager: occasions, recipients and their schedule."""

from __future__ import annotations

from datetime import date, datetime, time, timedelta
from typing import Any

from homeassistant.core import callback
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.event import async_track_point_in_time
from homeassistant.util import dt as dt_util

from .const import EVENT_HOLIDAY, EVENT_TYPE_HOLIDAY
from .holidays import (
    BUILTIN_OCCASIONS,
    HOLIDAY_TEXTS,
    OCCASION_NAMES,
    RECIPIENT_STYLES,
    build_holiday_message,
    default_occasions,
    normalize_occasion,
    normalize_recipient,
    occasion_date,
    occasion_name,
    resolve_voice,
    signature_text,
    texts_for,
)
from .logic import random_offset


class HolidayMixin:
    """Occasions such as Christmas with their own recipients. Used by ``GeburtstageManager``."""

    occasions: dict[str, dict[str, Any]]
    recipients: dict[str, dict[str, Any]]

    # ------------------------------------------------------------------ #
    # Persistence
    # ------------------------------------------------------------------ #

    def _load_holidays(self, data: dict[str, Any]) -> None:
        self.occasions = {o["id"]: o for o in data.get("occasions", []) if "id" in o}
        for occasion in default_occasions():
            self.occasions.setdefault(occasion["id"], occasion)
        self.recipients = {r["id"]: r for r in data.get("recipients", []) if "id" in r}

    def _holiday_data(self) -> dict[str, Any]:
        return {
            "occasions": list(self.occasions.values()),
            "recipients": list(self.recipients.values()),
        }

    # ------------------------------------------------------------------ #
    # Views
    # ------------------------------------------------------------------ #

    def next_occasion_date(self, occasion: dict[str, Any], today: date | None = None) -> date:
        """Return the next date (today included) of an occasion."""
        today = today or self.today
        day = occasion_date(occasion, today.year)
        return day if day >= today else occasion_date(occasion, today.year + 1)

    def occasion_view(self, occasion: dict[str, Any]) -> dict[str, Any]:
        """Return an occasion including the effective texts."""
        lang = self.lang
        view = dict(occasion)
        for style in RECIPIENT_STYLES:
            view[f"texts_{style}_is_default"] = occasion.get(f"texts_{style}") is None
            view[f"texts_{style}"] = list(texts_for(occasion, style, lang))
        view["name"] = occasion_name(occasion, lang)
        view["title"] = occasion.get("title") or view["name"]
        view["builtin"] = occasion["id"] in BUILTIN_OCCASIONS
        upcoming = self.next_occasion_date(occasion)
        view["next_date"] = upcoming.isoformat()
        view["days_until"] = (upcoming - self.today).days
        return view

    def holidays_view(self) -> dict[str, Any]:
        """Return occasions (by next date) and recipients."""
        occasions = [self.occasion_view(o) for o in self.occasions.values()]
        occasions.sort(key=lambda o: (o["days_until"], o["name"].lower()))
        recipients = sorted(
            self.recipients.values(),
            key=lambda r: (r["first_name"].lower(), r["last_name"].lower()),
        )
        return {"occasions": occasions, "recipients": [dict(r) for r in recipients]}

    # ------------------------------------------------------------------ #
    # CRUD
    # ------------------------------------------------------------------ #

    def _occasion_from(self, data: dict[str, Any]) -> dict[str, Any]:
        """Validate occasion data; values equal to the defaults are stored as default."""
        base = self.occasions.get(data.get("id") or "")
        occasion = normalize_occasion(data, base)
        lang = self.lang
        if occasion["id"] in BUILTIN_OCCASIONS and occasion["name"] == OCCASION_NAMES[lang][occasion["kind"]]:
            occasion["name"] = ""
        if occasion["title"] == occasion_name(occasion, lang):
            occasion["title"] = ""
        for style in RECIPIENT_STYLES:
            if occasion[f"texts_{style}"] == HOLIDAY_TEXTS[lang][occasion["kind"]][style]:
                occasion[f"texts_{style}"] = None
        occasion["recipient_ids"] = [r for r in occasion["recipient_ids"] if r in self.recipients]
        return occasion

    @callback
    def async_upsert_occasion(self, data: dict[str, Any]) -> dict[str, Any]:
        """Create or update an occasion. Raises ValueError on invalid input."""
        occasion = self._occasion_from(data)
        self.occasions[occasion["id"]] = occasion
        self._save()
        self.async_replan_holidays()
        return self.occasion_view(occasion)

    @callback
    def async_remove_occasion(self, occasion_id: str) -> None:
        """Delete an own occasion."""
        if occasion_id in BUILTIN_OCCASIONS:
            raise HomeAssistantError("Built-in occasions can only be switched off")
        if self.occasions.pop(occasion_id, None) is None:
            raise HomeAssistantError(f"Occasion '{occasion_id}' not found")
        for recipient in self.recipients.values():
            recipient.get("custom_texts", {}).pop(occasion_id, None)
        self._save()
        self.async_replan_holidays()

    @callback
    def async_upsert_recipient(self, data: dict[str, Any]) -> dict[str, Any]:
        """Create or update a recipient. Raises ValueError on invalid input."""
        base = self.recipients.get(data.get("id") or "")
        recipient = normalize_recipient(data, base)
        self.recipients[recipient["id"]] = recipient
        self._save()
        self.async_replan_holidays()
        return dict(recipient)

    @callback
    def async_remove_recipient(self, recipient_id: str) -> None:
        """Delete a recipient and take it off all occasions."""
        if self.recipients.pop(recipient_id, None) is None:
            raise HomeAssistantError(f"Recipient '{recipient_id}' not found")
        for occasion in self.occasions.values():
            occasion["recipient_ids"] = [r for r in occasion["recipient_ids"] if r != recipient_id]
        self._save()
        self.async_replan_holidays()

    # ------------------------------------------------------------------ #
    # Messages
    # ------------------------------------------------------------------ #

    def holiday_recipients(self, occasion: dict[str, Any]) -> list[dict[str, Any]]:
        """Return the selected recipients; a channel is only used once per occasion."""
        seen: set[str] = set()
        result = []
        for recipient_id in occasion["recipient_ids"]:
            recipient = self.recipients.get(recipient_id)
            if recipient is None or recipient["target"] in seen:
                continue
            seen.add(recipient["target"])
            result.append(recipient)
        return result

    def holiday_text(self, occasion: dict[str, Any], recipient: dict[str, Any], day: date) -> str:
        """Return a random text of an occasion for a recipient."""
        signature = signature_text(self.settings, recipient.get("signature_id", ""))
        voice = resolve_voice(self.settings, recipient)
        return build_holiday_message(occasion, recipient, day, self.lang, signature, self._rng, voice)

    def holiday_title(self, occasion: dict[str, Any]) -> str:
        """Title of the message (empty = send no title)."""
        if not occasion.get("title_enabled", True):
            return ""
        return occasion.get("title") or occasion_name(occasion, self.lang)

    def holiday_preview(self, data: dict[str, Any]) -> dict[str, Any]:
        """Return who would get what for (unsaved) occasion data."""
        occasion = self._occasion_from(data)
        day = self.next_occasion_date(occasion)
        used = {r["id"] for r in self.holiday_recipients(occasion)}
        rows = []
        for recipient_id in occasion["recipient_ids"]:
            recipient = self.recipients[recipient_id]
            rows.append(
                {
                    "recipient_id": recipient_id,
                    "name": " ".join(p for p in (recipient["first_name"], recipient["last_name"]) if p),
                    "target": recipient["target"],
                    "duplicate": recipient_id not in used,
                    "message": self.holiday_text(occasion, recipient, day),
                }
            )
        start, end = self._window(occasion)
        return {"date": day.isoformat(), "send_time": start, "send_time_end": end, "rows": rows}

    async def async_test_holiday(self, data: dict[str, Any]) -> dict[str, Any]:
        """Send one example to the admin's own target. Never reaches a recipient."""
        occasion = self._occasion_from(data)
        target = self.settings.get("reminder_notify", "")
        if not target:
            raise LookupError("no_target")
        recipients = self.holiday_recipients(occasion)
        recipient = recipients[0] if recipients else {
            "first_name": "Max",
            "last_name": "Muster",
            "salutation": "herr",
            "style": "personal",
            "signature_id": "",
        }
        message = self.holiday_text(occasion, recipient, self.next_occasion_date(occasion))
        label = occasion_name(occasion, self.lang)
        ok = await self.async_send(
            target, f"[Test {label} für {recipient['first_name']}] {message}", self.holiday_title(occasion)
        )
        return {"ok": ok, "notify": target, "message": message}

    # ------------------------------------------------------------------ #
    # Schedule
    # ------------------------------------------------------------------ #

    def _window(self, occasion: dict[str, Any]) -> tuple[str, str]:
        """Own time of the occasion, otherwise the general one."""
        if occasion.get("send_time"):
            return occasion["send_time"], occasion.get("send_time_end", "")
        return self.settings["send_time"], self.settings.get("send_time_end", "")

    def _holiday_moment(self, occasion: dict[str, Any], key: str, today: date) -> datetime:
        start_raw, end_raw = self._window(occasion)
        tz = dt_util.get_default_time_zone()
        start = datetime.combine(today, time.fromisoformat(start_raw), tzinfo=tz)
        window = 0
        if end_raw:
            end = datetime.combine(today, time.fromisoformat(end_raw), tzinfo=tz)
            window = int((end - start).total_seconds())
        return start + timedelta(seconds=random_offset(key, today, window))

    def _due_today(self, today: date) -> list[tuple[str, dict[str, Any], dict[str, Any]]]:
        """Return (key, occasion, recipient) for everything that belongs to today."""
        return [
            (f"occ:{occasion['id']}:{recipient['id']}", occasion, recipient)
            for occasion in self.occasions.values()
            if occasion["enabled"] and occasion_date(occasion, today.year) == today
            for recipient in self.holiday_recipients(occasion)
        ]

    async def async_run_holidays(self) -> None:
        """Send what is due now and plan what is due later today."""
        today = self.today
        now = dt_util.now()
        for key, occasion, recipient in self._due_today(today):
            if self.sent.get(key) == today.isoformat():
                continue
            when = self._holiday_moment(occasion, key, today)
            if when <= now:
                await self._async_send_holiday(occasion["id"], recipient["id"])
            else:
                self._plan_holiday(key, occasion["id"], recipient["id"], when)

    @callback
    def _plan_holiday(self, key: str, occasion_id: str, recipient_id: str, when: datetime) -> None:
        if key in self._pending:
            return

        async def _fire(_now: datetime) -> None:
            self._pending.pop(key, None)
            await self._async_send_holiday(occasion_id, recipient_id)

        self._pending[key] = async_track_point_in_time(self.hass, _fire, when)

    @callback
    def async_replan_holidays(self) -> None:
        """Plan again after a change in the panel.

        Unlike after a restart, nothing is sent immediately: saving an occasion whose
        time has already passed today must not fire messages at real recipients.
        """
        for key in [k for k in self._pending if k.startswith("occ:")]:
            self._pending.pop(key)()
        today = self.today
        now = dt_util.now()
        for key, occasion, recipient in self._due_today(today):
            if self.sent.get(key) == today.isoformat():
                continue
            when = self._holiday_moment(occasion, key, today)
            if when <= now:
                self.sent[key] = today.isoformat()
                self._save()
            else:
                self._plan_holiday(key, occasion["id"], recipient["id"], when)

    async def _async_send_holiday(self, occasion_id: str, recipient_id: str) -> None:
        """Send one greeting after re-checking that it is still wanted."""
        today = self.today
        occasion = self.occasions.get(occasion_id)
        if not occasion or not occasion["enabled"] or occasion_date(occasion, today.year) != today:
            return
        recipient = next((r for r in self.holiday_recipients(occasion) if r["id"] == recipient_id), None)
        key = f"occ:{occasion_id}:{recipient_id}"
        if recipient is None or self.sent.get(key) == today.isoformat():
            return
        self.sent[key] = today.isoformat()
        self._save()
        message = self.holiday_text(occasion, recipient, today)
        sent = await self.async_send(recipient["target"], message, self.holiday_title(occasion))
        payload = {
            "occasion_id": occasion_id,
            "occasion": occasion_name(occasion, self.lang),
            "recipient_id": recipient_id,
            "first_name": recipient["first_name"],
            "last_name": recipient["last_name"],
            "message": message,
            "notify": recipient["target"],
            "sent": sent,
        }
        self.hass.bus.async_fire(EVENT_HOLIDAY, payload)
        if self.event_entity is not None:
            self.event_entity.fire(EVENT_TYPE_HOLIDAY, payload)
