"""Tests for holiday greetings, signatures and AI text suggestions."""

from __future__ import annotations

from datetime import date, datetime, timedelta

import pytest
from homeassistant.core import HomeAssistant, ServiceCall, SupportsResponse
from homeassistant.exceptions import HomeAssistantError
from homeassistant.util import dt as dt_util
from pytest_homeassistant_custom_component.common import (
    async_capture_events,
    async_fire_time_changed,
    async_mock_service,
)

from custom_components.geburtstage import ai, holidays, logic
from custom_components.geburtstage import websocket as ws
from custom_components.geburtstage.const import EVENT_HOLIDAY

from .test_integration import _born, _setup
from .test_websocket import _call, _conn


def _anna(**extra) -> dict:
    return {"first_name": "Anna", "salutation": "frau", "style": "personal", "target": "notify.anna", **extra}


def _occasion_today(recipient_ids: list[str], **extra) -> dict:
    today = dt_util.now().date()
    return {
        "name": "Testtag",
        "month": today.month,
        "day": today.day,
        "enabled": True,
        "send_time": "00:00:00",
        "recipient_ids": recipient_ids,
        **extra,
    }


def test_ten_default_texts_everywhere() -> None:
    for lang in ("de", "en"):
        for kind in ("christmas", "newyear", "custom"):
            for style in holidays.RECIPIENT_STYLES:
                texts = holidays.HOLIDAY_TEXTS[lang][kind][style]
                assert len(texts) == len(set(texts)) == 10, (lang, kind, style)


def test_every_default_text_renders() -> None:
    occasion = holidays.normalize_occasion({"id": "newyear"})
    for lang in ("de", "en"):
        for style in holidays.RECIPIENT_STYLES:
            for template in holidays.HOLIDAY_TEXTS[lang]["newyear"][style]:
                recipient = holidays.normalize_recipient(_anna(style=style, last_name="Test"))
                own = {**occasion, f"texts_{style}": [template]}
                message = holidays.build_holiday_message(own, recipient, date(2026, 12, 31), lang)
                assert "{" not in message, message


def test_greeting_signature_and_year() -> None:
    occasion = holidays.normalize_occasion(
        {"id": "newyear", "texts_group": ["{gruss}, alles Gute für {neues_jahr}!"]}
    )
    group = holidays.normalize_recipient(_anna(first_name="Familie", style="group"))
    message = holidays.build_holiday_message(occasion, group, date(2027, 1, 1), "de", "Alex")
    assert message == "Hallo ihr Lieben, alles Gute für 2027!\nAlex"
    # A greeting on 31 December talks about the coming year.
    assert "2027" in holidays.build_holiday_message(occasion, group, date(2026, 12, 31), "de")
    own_line = holidays.normalize_recipient(_anna(greeting_line="Hallo Familie", style="group"))
    assert holidays.build_holiday_message(occasion, own_line, date(2027, 1, 1), "de").startswith(
        "Hallo Familie,"
    )
    settings = {"signatures": [{"id": "a", "text": "Alex"}, {"id": "b", "text": "Alex & Eva"}],
                "default_signature": "a"}
    assert holidays.signature_text(settings, "") == "Alex"
    assert holidays.signature_text(settings, "b") == "Alex & Eva"
    assert holidays.signature_text(settings, "none") == ""


def test_validation() -> None:
    for bad in (
        {"name": ""},
        {"name": "x", "month": 2, "day": 30},
        {"id": "christmas", "send_time": "10:00", "send_time_end": "09:00"},
    ):
        with pytest.raises(ValueError):
            holidays.normalize_occasion(bad)
    for bad in ({"target": ""}, {"first_name": ""}, {"style": "x"}):
        with pytest.raises(ValueError):
            holidays.normalize_recipient(_anna(**bad))
    assert [o["enabled"] for o in holidays.default_occasions()] == [False, False]


async def test_send_once_per_channel(hass: HomeAssistant) -> None:
    entry = await _setup(hass)
    manager = entry.runtime_data
    anna = async_mock_service(hass, "notify", "anna")
    group = async_mock_service(hass, "notify", "group")
    events = async_capture_events(hass, EVENT_HOLIDAY)
    manager.async_set_settings({"signatures": [{"id": "s", "text": "Liebe Grüße, Alex"}], "default_signature": "s"})
    a = manager.async_upsert_recipient(_anna())
    b = manager.async_upsert_recipient(_anna(first_name="Bernd", target="notify.group", style="group"))
    c = manager.async_upsert_recipient(_anna(first_name="Cora", target="notify.group"))
    occasion = manager.async_upsert_occasion(_occasion_today([a["id"], b["id"], c["id"]]))

    # Saving after the time has passed must not send anything afterwards.
    await manager.async_run_holidays()
    assert not anna and not group

    manager.sent.clear()
    await manager.async_run_holidays()
    await manager.async_run_holidays()
    await hass.async_block_till_done()
    assert len(anna) == 1 and len(group) == 1
    assert anna[0].data["title"] == "Testtag"
    assert anna[0].data["message"].endswith("Liebe Grüße, Alex")
    assert "Testtag" in anna[0].data["message"] or anna[0].data["message"].startswith("Liebe Anna")
    assert len(events) == 2

    preview = manager.holiday_preview({"id": occasion["id"]})
    assert [row["duplicate"] for row in preview["rows"]] == [False, False, True]


async def test_disabled_or_other_day_sends_nothing(hass: HomeAssistant) -> None:
    entry = await _setup(hass)
    manager = entry.runtime_data
    anna = async_mock_service(hass, "notify", "anna")
    a = manager.async_upsert_recipient(_anna())
    tomorrow = dt_util.now().date() + timedelta(days=1)
    manager.async_upsert_occasion(_occasion_today([a["id"]], enabled=False))
    manager.async_upsert_occasion(_occasion_today([a["id"]], month=tomorrow.month, day=tomorrow.day))
    manager.sent.clear()
    await manager.async_run_daily()
    assert not anna


async def test_remove_recipient_and_builtin(hass: HomeAssistant) -> None:
    entry = await _setup(hass)
    manager = entry.runtime_data
    a = manager.async_upsert_recipient(_anna())
    manager.async_upsert_occasion({"id": "christmas", "recipient_ids": [a["id"], "unknown"]})
    assert manager.occasions["christmas"]["recipient_ids"] == [a["id"]]
    manager.async_remove_recipient(a["id"])
    assert manager.occasions["christmas"]["recipient_ids"] == []
    with pytest.raises(HomeAssistantError):
        manager.async_remove_occasion("christmas")


async def test_default_texts_stay_default_and_survive_reload(hass: HomeAssistant) -> None:
    entry = await _setup(hass)
    manager = entry.runtime_data
    view = next(o for o in manager.holidays_view()["occasions"] if o["id"] == "christmas")
    manager.async_upsert_occasion(view)
    stored = manager.occasions["christmas"]
    assert stored["texts_group"] is None and stored["name"] == "" and stored["title"] == ""
    data = manager._data_to_save()
    manager.occasions, manager.recipients = {}, {}
    manager._load_holidays(data)
    assert set(manager.occasions) == {"christmas", "newyear"}


async def test_test_message_only_goes_to_admin(hass: HomeAssistant) -> None:
    entry = await _setup(hass)
    manager = entry.runtime_data
    anna = async_mock_service(hass, "notify", "anna")
    admin = async_mock_service(hass, "notify", "admin")
    a = manager.async_upsert_recipient(_anna())
    conn = _conn()
    message = {"type": "geburtstage/occasion_test", "occasion": _occasion_today([a["id"]])}
    await _call(hass, ws.ws_occasion_test, conn, dict(message))
    assert conn.send_error.call_args[0][1] == "no_target"
    manager.async_set_settings({"reminder_notify": "notify.admin"})
    await _call(hass, ws.ws_occasion_test, conn, dict(message))
    assert len(admin) == 1 and not anna
    assert admin[0].data["message"].startswith("[Test Testtag für Anna] ")


async def test_birthday_uses_own_texts_and_signature(hass: HomeAssistant) -> None:
    entry = await _setup(hass)
    manager = entry.runtime_data
    person = manager.async_upsert_person(
        {"first_name": "Max", "birthdate": _born(3), "custom_texts": ["{gruss}, nur für dich"], "signature_id": "b"}
    )
    manager.async_set_settings({"signatures": [{"id": "b", "text": "Alex & Eva"}]})
    assert manager.greeting_text(manager.persons[person["id"]]) == "Hi Max, nur für dich\nAlex & Eva"
    assert "custom_texts" not in manager.public_list()[0]
    assert "ai_note" not in manager.public_list()[0]


async def test_ai_generate(hass: HomeAssistant) -> None:
    entry = await _setup(hass)
    entry.runtime_data.async_upsert_person({"first_name": "Geheim", "birthdate": _born(3)})
    calls: list[ServiceCall] = []

    async def _generate(call: ServiceCall) -> dict:
        calls.append(call)
        return {"data": "Hier sind die Texte:\n1. {gruss}, eins\n2. \"{gruss}, zwei\"\n\n- {gruss}, drei"}

    conn = _conn()
    payload = {"type": "geburtstage/ai_generate", "style": "group", "occasion_id": "christmas", "wishes": "locker"}
    await _call(hass, ws.ws_ai_generate, conn, dict(payload))
    assert conn.send_error.call_args[0][1] == "ai_failed"

    hass.services.async_register("ai_task", "generate_data", _generate, supports_response=SupportsResponse.ONLY)
    hass.states.async_set("ai_task.demo", "unknown", {"friendly_name": "Demo", "supported_features": 1})
    conn = _conn()
    await _call(hass, ws.ws_ai_generate, conn, dict(payload))
    assert conn.send_result.call_args[0][1]["texts"] == ["{gruss}, eins", "{gruss}, zwei", "{gruss}, drei"]
    instructions = calls[0].data["instructions"]
    assert "Christmas" in instructions and "locker" in instructions and "Geheim" not in instructions
    assert ai.ai_entities(hass) == [{"value": "ai_task.demo", "label": "Demo"}]


def test_voice_notation_and_priority() -> None:
    text = "{gruss}, {ich wünsche|wir wünschen} dir und {meine|unsere} Grüße, {name}!"
    assert logic.apply_voice(text, "ich") == "{gruss}, ich wünsche dir und meine Grüße, {name}!"
    assert logic.apply_voice(text, "wir") == "{gruss}, wir wünschen dir und unsere Grüße, {name}!"
    settings = {
        "signatures": [{"id": "both", "text": "Alex & Eva", "voice": "wir"}],
        "default_signature": "",
        "default_voice": "ich",
    }
    assert holidays.resolve_voice(settings, {}) == "ich"
    assert holidays.resolve_voice(settings, {"signature_id": "both"}) == "wir"
    assert holidays.resolve_voice(settings, {"signature_id": "both", "voice": "ich"}) == "ich"
    assert holidays.resolve_voice({**settings, "default_voice": "wir"}, {}) == "wir"
    with pytest.raises(ValueError):
        holidays.normalize_recipient(_anna(voice="du"))


def test_default_texts_resolve_in_both_forms() -> None:
    texts = [t for lang in logic.DEFAULT_TEXTS.values() for lst in lang.values() for t in lst]
    texts += [t for lang in holidays.HOLIDAY_TEXTS.values() for kind in lang.values() for lst in kind.values() for t in lst]
    for template in texts:
        for voice in ("ich", "wir"):
            assert "|" not in logic.apply_voice(template, voice), template


async def test_messages_follow_the_voice(hass: HomeAssistant) -> None:
    entry = await _setup(hass)
    manager = entry.runtime_data
    person = manager.async_upsert_person(
        {"first_name": "Max", "birthdate": _born(3), "custom_texts": ["{ich grüße|wir grüßen} dich"]}
    )
    assert manager.greeting_text(manager.persons[person["id"]]) == "ich grüße dich"
    manager.async_set_settings({"default_voice": "wir"})
    assert manager.greeting_text(manager.persons[person["id"]]) == "wir grüßen dich"
    manager.async_upsert_person({"id": person["id"], "voice": "ich"})
    assert manager.greeting_text(manager.persons[person["id"]]) == "ich grüße dich"
    recipient = manager.async_upsert_recipient(_anna(voice="ich"))
    occasion = manager.async_upsert_occasion(
        _occasion_today([recipient["id"]], texts_personal=["{ich grüße|wir grüßen} dich"])
    )
    assert manager.holiday_preview({"id": occasion["id"]})["rows"][0]["message"] == "ich grüße dich"


async def test_own_texts_per_recipient_and_occasion(hass: HomeAssistant) -> None:
    entry = await _setup(hass)
    manager = entry.runtime_data
    recipient = manager.async_upsert_recipient(
        _anna(custom_texts={"christmas": ["nur für dich, {name}"], "newyear": ["  "]})
    )
    assert recipient["custom_texts"] == {"christmas": ["nur für dich, {name}"]}

    def _message(occasion_id: str) -> str:
        data = {"id": occasion_id, "recipient_ids": [recipient["id"]]}
        return manager.holiday_preview(data)["rows"][0]["message"]

    assert _message("christmas") == "nur für dich, Anna"
    assert _message("newyear") != "nur für dich, Anna"

    own = manager.async_upsert_occasion(_occasion_today([recipient["id"]], enabled=False))
    manager.async_upsert_recipient(
        {"id": recipient["id"], "custom_texts": {own["id"]: ["eigener Gruß"]}}
    )
    assert _message(own["id"]) == "eigener Gruß"
    manager.async_remove_occasion(own["id"])
    assert manager.recipients[recipient["id"]]["custom_texts"] == {}


def test_ai_is_told_to_keep_years_as_placeholders() -> None:
    for lang, placeholder in (("de", "{neues_jahr}"), ("en", "{new_year}")):
        holiday = ai.build_instructions(lang, "Neujahr", "personal", False, "")
        assert placeholder in holiday
        assert placeholder not in ai.build_instructions(lang, "Geburtstag", "personal", True, "")


async def test_new_year_is_sent_in_the_window_after_midnight(hass: HomeAssistant, freezer) -> None:
    await hass.config.async_set_time_zone("Europe/Vienna")
    zone = dt_util.get_time_zone("Europe/Vienna")
    freezer.move_to(datetime(2026, 12, 31, 12, 0, tzinfo=zone))
    entry = await _setup(hass)
    manager = entry.runtime_data
    calls = async_mock_service(hass, "notify", "anna")
    recipient = manager.async_upsert_recipient(_anna(custom_texts={"newyear": ["Hallo {neues_jahr}"]}))
    manager.async_upsert_occasion(
        {
            "id": "newyear",
            "enabled": True,
            "send_time": "00:01",
            "send_time_end": "00:58",
            "recipient_ids": [recipient["id"]],
        }
    )
    for moment, expected in (((0, 0, 11), 0), ((0, 59, 0), 1), ((8, 0, 0), 1)):
        now = datetime(2027, 1, 1, *moment, tzinfo=zone)
        freezer.move_to(now)
        async_fire_time_changed(hass, now)
        await hass.async_block_till_done(wait_background_tasks=True)
        assert len(calls) >= expected if expected else not calls, moment
    assert [c.data["message"] for c in calls] == ["Hallo 2027"]
