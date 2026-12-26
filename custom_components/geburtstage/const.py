"""Constants for the Geburtstage integration."""

from __future__ import annotations

from homeassistant.const import Platform

DOMAIN = "geburtstage"


def integration_name(language: str) -> str:
    """Display name. The domain stays ``geburtstage`` so existing setups keep working."""
    return "Grüße & Anlässe" if (language or "").lower().startswith("de") else "Greetings & Occasions"
PLATFORMS: list[Platform] = [Platform.CALENDAR, Platform.SENSOR, Platform.EVENT]

STORAGE_KEY = "geburtstage.data"
STORAGE_VERSION = 1

PANEL_URL_PATH = "geburtstage"
STATIC_URL = "/geburtstage_static"

SALUTATIONS = ("herr", "frau", "")
STYLES = ("personal", "formal")

EVENT_BIRTHDAY = f"{DOMAIN}_birthday"
EVENT_REMINDER = f"{DOMAIN}_reminder"
EVENT_TYPE_BIRTHDAY = "birthday"
EVENT_TYPE_REMINDER = "reminder"
EVENT_HOLIDAY = f"{DOMAIN}_holiday"
EVENT_TYPE_HOLIDAY = "holiday"

UPCOMING_WINDOW_DAYS = 30
MAX_REMINDER_DAYS = 60
