"""Websocket API used by the sidebar panel (admin only)."""

from __future__ import annotations

from typing import Any

import voluptuous as vol

from homeassistant.components import websocket_api
from homeassistant.core import HomeAssistant, callback
from homeassistant.exceptions import HomeAssistantError

from .ai import ai_entities, async_generate_texts
from .holidays import RECIPIENT_STYLES, occasion_name
from .manager import get_manager


@callback
def async_register_websocket(hass: HomeAssistant) -> None:
    """Register the websocket commands."""
    for handler in (
        ws_list,
        ws_upsert,
        ws_delete,
        ws_import,
        ws_settings_set,
        ws_notify_targets,
        ws_preview,
        ws_send_test,
        ws_occasion_upsert,
        ws_occasion_delete,
        ws_occasion_preview,
        ws_occasion_test,
        ws_recipient_upsert,
        ws_recipient_delete,
        ws_ai_generate,
    ):
        websocket_api.async_register_command(hass, handler)


def _manager(hass: HomeAssistant, connection: websocket_api.ActiveConnection, msg: dict[str, Any]):
    try:
        return get_manager(hass)
    except HomeAssistantError as err:
        connection.send_error(msg["id"], "not_loaded", str(err))
        return None


@websocket_api.require_admin
@websocket_api.websocket_command({vol.Required("type"): "geburtstage/list"})
@websocket_api.async_response
async def ws_list(hass: HomeAssistant, connection: websocket_api.ActiveConnection, msg: dict[str, Any]) -> None:
    """Return persons and settings."""
    if (manager := _manager(hass, connection, msg)) is None:
        return
    connection.send_result(
        msg["id"],
        {
            "persons": manager.describe_all(),
            "settings": manager.settings_view(),
            "language": manager.lang,
            "holidays": manager.holidays_view(),
            "ai_entities": ai_entities(hass),
        },
    )


@websocket_api.require_admin
@websocket_api.websocket_command(
    {vol.Required("type"): "geburtstage/upsert", vol.Required("person"): dict}
)
@websocket_api.async_response
async def ws_upsert(hass: HomeAssistant, connection: websocket_api.ActiveConnection, msg: dict[str, Any]) -> None:
    """Create or update a person."""
    if (manager := _manager(hass, connection, msg)) is None:
        return
    try:
        desc = manager.async_upsert_person(msg["person"])
    except ValueError as err:
        connection.send_error(msg["id"], "invalid_format", str(err))
        return
    connection.send_result(msg["id"], {"person": desc})


@websocket_api.require_admin
@websocket_api.websocket_command({vol.Required("type"): "geburtstage/delete", vol.Required("person_id"): str})
@websocket_api.async_response
async def ws_delete(hass: HomeAssistant, connection: websocket_api.ActiveConnection, msg: dict[str, Any]) -> None:
    """Delete a person."""
    if (manager := _manager(hass, connection, msg)) is None:
        return
    try:
        manager.async_remove_person(msg["person_id"])
    except HomeAssistantError as err:
        connection.send_error(msg["id"], "not_found", str(err))
        return
    connection.send_result(msg["id"])


@websocket_api.require_admin
@websocket_api.websocket_command(
    {vol.Required("type"): "geburtstage/import", vol.Required("rows"): [dict]}
)
@websocket_api.async_response
async def ws_import(hass: HomeAssistant, connection: websocket_api.ActiveConnection, msg: dict[str, Any]) -> None:
    """Import several persons."""
    if (manager := _manager(hass, connection, msg)) is None:
        return
    connection.send_result(msg["id"], manager.async_import_persons(msg["rows"]))


@websocket_api.require_admin
@websocket_api.websocket_command(
    {vol.Required("type"): "geburtstage/settings_set", vol.Required("settings"): dict}
)
@websocket_api.async_response
async def ws_settings_set(
    hass: HomeAssistant, connection: websocket_api.ActiveConnection, msg: dict[str, Any]
) -> None:
    """Save settings."""
    if (manager := _manager(hass, connection, msg)) is None:
        return
    try:
        manager.async_set_settings(msg["settings"])
    except ValueError as err:
        connection.send_error(msg["id"], "invalid_format", str(err))
        return
    connection.send_result(msg["id"], {"settings": manager.settings_view()})


@websocket_api.require_admin
@websocket_api.websocket_command({vol.Required("type"): "geburtstage/notify_targets"})
@websocket_api.async_response
async def ws_notify_targets(
    hass: HomeAssistant, connection: websocket_api.ActiveConnection, msg: dict[str, Any]
) -> None:
    """List notify services and entities."""
    if (manager := _manager(hass, connection, msg)) is None:
        return
    connection.send_result(msg["id"], {"targets": manager.notify_targets()})


@websocket_api.require_admin
@websocket_api.websocket_command(
    {
        vol.Required("type"): "geburtstage/preview",
        vol.Required("person"): dict,
        vol.Optional("kind", default="greeting"): vol.In(["greeting", "reminder"]),
        vol.Optional("days", default=1): vol.Coerce(int),
    }
)
@websocket_api.async_response
async def ws_preview(hass: HomeAssistant, connection: websocket_api.ActiveConnection, msg: dict[str, Any]) -> None:
    """Render an example message for unsaved form data."""
    if (manager := _manager(hass, connection, msg)) is None:
        return
    from .manager import normalize_person  # noqa: PLC0415

    try:
        person = normalize_person({**msg["person"], "greeting_enabled": False})
    except ValueError as err:
        connection.send_error(msg["id"], "invalid_format", str(err))
        return
    if msg["kind"] == "greeting":
        text = manager.greeting_text(person)
    else:
        text = manager.reminder_text(person, msg["days"])
    connection.send_result(msg["id"], {"message": text})


@websocket_api.require_admin
@websocket_api.websocket_command(
    {
        vol.Required("type"): "geburtstage/send_test",
        vol.Optional("person_id"): str,
        vol.Optional("person"): dict,
        vol.Optional("kind", default="greeting"): vol.In(["greeting", "reminder"]),
    }
)
@websocket_api.async_response
async def ws_send_test(hass: HomeAssistant, connection: websocket_api.ActiveConnection, msg: dict[str, Any]) -> None:
    """Send a test message for a stored person or for the (unsaved) form data."""
    if (manager := _manager(hass, connection, msg)) is None:
        return
    from .manager import normalize_person  # noqa: PLC0415

    try:
        if "person" in msg:
            person = normalize_person({**msg["person"], "greeting_enabled": False})
        elif "person_id" in msg:
            person = manager.find_person(msg["person_id"])
        else:
            raise ValueError("person or person_id is required")
    except (ValueError, HomeAssistantError) as err:
        connection.send_error(msg["id"], "invalid_format", str(err))
        return
    if msg["kind"] == "greeting":
        text = manager.greeting_text(person)
        title = manager.greeting_title
    else:
        text = manager.reminder_text(person, 1)
        title = manager.reminder_title
    # A test must never reach the person: it always goes to the admin's own target
    # ("send reminders to" in the settings).
    target = manager.settings.get("reminder_notify", "")
    if not target:
        connection.send_error(
            msg["id"],
            "no_target",
            'No target for test messages: set "Send reminders to" in the settings',
        )
        return
    ok = await manager.async_send(target, f"[Test für {person.get('first_name', '')}] {text}", title)
    if not ok:
        connection.send_error(msg["id"], "send_failed", f"Sending via {target} failed")
        return
    connection.send_result(msg["id"], {"message": text, "notify": target})


@websocket_api.require_admin
@websocket_api.websocket_command(
    {vol.Required("type"): "geburtstage/occasion_upsert", vol.Required("occasion"): dict}
)
@websocket_api.async_response
async def ws_occasion_upsert(
    hass: HomeAssistant, connection: websocket_api.ActiveConnection, msg: dict[str, Any]
) -> None:
    """Create or update an occasion."""
    if (manager := _manager(hass, connection, msg)) is None:
        return
    try:
        occasion = manager.async_upsert_occasion(msg["occasion"])
    except ValueError as err:
        connection.send_error(msg["id"], "invalid_format", str(err))
        return
    connection.send_result(msg["id"], {"occasion": occasion, "holidays": manager.holidays_view()})


@websocket_api.require_admin
@websocket_api.websocket_command(
    {vol.Required("type"): "geburtstage/occasion_delete", vol.Required("occasion_id"): str}
)
@websocket_api.async_response
async def ws_occasion_delete(
    hass: HomeAssistant, connection: websocket_api.ActiveConnection, msg: dict[str, Any]
) -> None:
    """Delete an own occasion."""
    if (manager := _manager(hass, connection, msg)) is None:
        return
    try:
        manager.async_remove_occasion(msg["occasion_id"])
    except HomeAssistantError as err:
        connection.send_error(msg["id"], "not_found", str(err))
        return
    connection.send_result(msg["id"], {"holidays": manager.holidays_view()})


@websocket_api.require_admin
@websocket_api.websocket_command(
    {vol.Required("type"): "geburtstage/occasion_preview", vol.Required("occasion"): dict}
)
@websocket_api.async_response
async def ws_occasion_preview(
    hass: HomeAssistant, connection: websocket_api.ActiveConnection, msg: dict[str, Any]
) -> None:
    """Show who would get what."""
    if (manager := _manager(hass, connection, msg)) is None:
        return
    try:
        result = manager.holiday_preview(msg["occasion"])
    except ValueError as err:
        connection.send_error(msg["id"], "invalid_format", str(err))
        return
    connection.send_result(msg["id"], result)


@websocket_api.require_admin
@websocket_api.websocket_command(
    {vol.Required("type"): "geburtstage/occasion_test", vol.Required("occasion"): dict}
)
@websocket_api.async_response
async def ws_occasion_test(
    hass: HomeAssistant, connection: websocket_api.ActiveConnection, msg: dict[str, Any]
) -> None:
    """Send one example to the admin's own target."""
    if (manager := _manager(hass, connection, msg)) is None:
        return
    try:
        result = await manager.async_test_holiday(msg["occasion"])
    except ValueError as err:
        connection.send_error(msg["id"], "invalid_format", str(err))
        return
    except LookupError:
        connection.send_error(
            msg["id"],
            "no_target",
            'No target for test messages: set "Send reminders to" in the settings',
        )
        return
    if not result["ok"]:
        connection.send_error(msg["id"], "send_failed", f"Sending via {result['notify']} failed")
        return
    connection.send_result(msg["id"], result)


@websocket_api.require_admin
@websocket_api.websocket_command(
    {vol.Required("type"): "geburtstage/recipient_upsert", vol.Required("recipient"): dict}
)
@websocket_api.async_response
async def ws_recipient_upsert(
    hass: HomeAssistant, connection: websocket_api.ActiveConnection, msg: dict[str, Any]
) -> None:
    """Create or update a recipient."""
    if (manager := _manager(hass, connection, msg)) is None:
        return
    try:
        recipient = manager.async_upsert_recipient(msg["recipient"])
    except ValueError as err:
        connection.send_error(msg["id"], "invalid_format", str(err))
        return
    connection.send_result(msg["id"], {"recipient": recipient, "holidays": manager.holidays_view()})


@websocket_api.require_admin
@websocket_api.websocket_command(
    {vol.Required("type"): "geburtstage/recipient_delete", vol.Required("recipient_id"): str}
)
@websocket_api.async_response
async def ws_recipient_delete(
    hass: HomeAssistant, connection: websocket_api.ActiveConnection, msg: dict[str, Any]
) -> None:
    """Delete a recipient."""
    if (manager := _manager(hass, connection, msg)) is None:
        return
    try:
        manager.async_remove_recipient(msg["recipient_id"])
    except HomeAssistantError as err:
        connection.send_error(msg["id"], "not_found", str(err))
        return
    connection.send_result(msg["id"], {"holidays": manager.holidays_view()})


@websocket_api.require_admin
@websocket_api.websocket_command(
    {
        vol.Required("type"): "geburtstage/ai_generate",
        vol.Required("style"): vol.In(list(RECIPIENT_STYLES)),
        vol.Optional("occasion_id"): str,
        vol.Optional("occasion_name", default=""): vol.All(str, vol.Length(max=60)),
        vol.Optional("wishes", default=""): vol.All(str, vol.Length(max=800)),
    }
)
@websocket_api.async_response
async def ws_ai_generate(
    hass: HomeAssistant, connection: websocket_api.ActiveConnection, msg: dict[str, Any]
) -> None:
    """Let the AI suggest ten texts. Nothing is stored; the user reviews them first."""
    if (manager := _manager(hass, connection, msg)) is None:
        return
    occasion = manager.occasions.get(msg.get("occasion_id", ""))
    name = msg["occasion_name"].strip() or (occasion_name(occasion, manager.lang) if occasion else "")
    birthday = not name
    if birthday:
        name = "Geburtstag" if manager.lang == "de" else "birthday"
    try:
        texts = await async_generate_texts(
            hass,
            entity_id=manager.settings.get("ai_entity", ""),
            lang=manager.lang,
            occasion=name,
            style=msg["style"],
            birthday=birthday,
            wishes=" ".join(msg["wishes"].split()),
        )
    except Exception as err:  # noqa: BLE001 - every provider fails in its own way
        connection.send_error(msg["id"], "ai_failed", str(err))
        return
    connection.send_result(msg["id"], {"texts": texts})
