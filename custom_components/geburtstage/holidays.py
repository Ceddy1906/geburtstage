"""Holiday greetings: default texts, validation and message building (no Home Assistant imports)."""

from __future__ import annotations

import random
import uuid
from datetime import date
from typing import Any

from .logic import VOICES, apply_voice, format_short_date, greeting_for, occurrence, render

BUILTIN_OCCASIONS: dict[str, tuple[int, int]] = {"christmas": (12, 24), "newyear": (1, 1)}
OCCASION_NAMES = {
    "de": {"christmas": "Weihnachten", "newyear": "Neujahr", "custom": "Anlass"},
    "en": {"christmas": "Christmas", "newyear": "New Year", "custom": "Occasion"},
}
RECIPIENT_STYLES = ("personal", "formal", "group")
GROUP_GREETING = {"de": "Hallo ihr Lieben", "en": "Hello everyone"}
TEXT_KEYS = tuple(f"texts_{style}" for style in RECIPIENT_STYLES)
MAX_TEXTS = 50
MAX_TEXT_LENGTH = 600

# {ich wünsche|wir wünschen}: left side for one sender, right side for several (see apply_voice).
HOLIDAY_TEXTS: dict[str, dict[str, dict[str, list[str]]]] = {
    "de": {
        "christmas": {
            "personal": [
                "{gruss}, {ich wünsche|wir wünschen} dir frohe Weihnachten und ein paar richtig erholsame Tage! 🎄",
                "{gruss}, {ich wünsche|wir wünschen} dir ein wunderschönes Weihnachtsfest mit viel Zeit für die Liebsten! ✨",
                "{gruss}, frohe Weihnachten! {Ich hoffe|Wir hoffen}, du kannst die Feiertage richtig genießen. 🎅",
                "{gruss}, {ich wünsche|wir wünschen} dir gemütliche Feiertage, gutes Essen und viel Ruhe – frohe Weihnachten! 🕯️",
                "{gruss}, {ich sende|wir senden} dir zu Weihnachten alles Liebe und {ich wünsche|wir wünschen} dir eine friedliche Zeit! ⭐",
                "{gruss}, frohe Weihnachten! {Ich wünsche|Wir wünschen} dir leuchtende Augen unterm Baum. 🎁",
                "{gruss}, {ich hoffe|wir hoffen}, dein Weihnachtsfest wird warm, fröhlich und entspannt! ❄️",
                "{gruss}, {ich wünsche|wir wünschen} dir schöne Weihnachtstage und ganz viel Freude mit deinen Lieben! 🎄",
                "{gruss}, frohes Fest! {Ich wünsche|Wir wünschen} dir viele schöne Momente und keine Hektik. 🌟",
                "{gruss}, {ich sende|wir senden} dir herzliche Weihnachtsgrüße – hab eine besinnliche Zeit! 🕯️",
            ],
            "formal": [
                "{gruss}, {ich wünsche|wir wünschen} Ihnen frohe Weihnachten und erholsame Feiertage! 🎄",
                "{gruss}, {ich wünsche|wir wünschen} Ihnen und Ihren Angehörigen ein friedvolles Weihnachtsfest.",
                "{gruss}, {ich wünsche|wir wünschen} Ihnen ein besinnliches Weihnachtsfest und eine ruhige Zeit.",
                "{gruss}, {ich sende|wir senden} Ihnen herzliche Weihnachtsgrüße und {wünsche|wünschen} Ihnen angenehme Festtage.",
                "{gruss}, {ich wünsche|wir wünschen} Ihnen gesegnete Weihnachten und viele schöne Stunden im Kreise Ihrer Liebsten.",
                "{gruss}, zum Weihnachtsfest {sende ich|senden wir} Ihnen die besten Wünsche für Ruhe und Erholung.",
                "{gruss}, frohe Festtage! {Ich wünsche|Wir wünschen} Ihnen und Ihrer Familie alles Gute.",
                "{gruss}, {ich hoffe|wir hoffen}, das Weihnachtsfest bringt Ihnen Freude und Zuversicht.",
                "{gruss}, {ich wünsche|wir wünschen} Ihnen ein schönes Weihnachtsfest und entspannte Feiertage.",
                "{gruss}, mit den besten Wünschen für ein harmonisches Weihnachtsfest.",
            ],
            "group": [
                "{gruss}, {ich wünsche|wir wünschen} euch allen frohe Weihnachten! 🎄",
                "{gruss}, {ich wünsche|wir wünschen} euch ein wunderschönes Weihnachtsfest und erholsame Tage! ✨",
                "{gruss}, {ich wünsche|wir wünschen} euch gemütliche Feiertage, gutes Essen und viel Spaß miteinander! 🎅",
                "{gruss}, frohe Weihnachten! {Ich hoffe|Wir hoffen}, ihr könnt die Zeit mit euren Liebsten genießen. 🕯️",
                "{gruss}, {ich wünsche|wir wünschen} euch allen ein friedliches und fröhliches Fest! ⭐",
                "{gruss}, schöne Bescherung! {Ich wünsche|Wir wünschen} euch ganz viel Freude unterm Baum. 🎁",
                "{gruss}, {ich wünsche|wir wünschen} euch warme Stunden und eine entspannte Weihnachtszeit! ❄️",
                "{gruss}, frohes Fest für die ganze Runde – {ich denke|wir denken} an euch! 🎄",
                "{gruss}, {ich wünsche|wir wünschen} euch wunderbare Weihnachtstage! 🌟",
                "{gruss}, {ich sende|wir senden} euch allen herzliche Weihnachtsgrüße! 🎄",
            ],
        },
        "newyear": {
            "personal": [
                "{gruss}, ein frohes neues Jahr! {Ich wünsche|Wir wünschen} dir Gesundheit, Glück und viele schöne Momente. 🎆",
                "{gruss}, {ich wünsche|wir wünschen} dir alles Gute für {neues_jahr}! 🥂",
                "{gruss}, guten Start ins neue Jahr! {Ich hoffe|Wir hoffen}, es wird richtig gut für dich. 🍀",
                "{gruss}, prosit Neujahr! {Ich wünsche|Wir wünschen} dir ein Jahr voller Freude. 🎉",
                "{gruss}, {ich wünsche|wir wünschen} dir für {neues_jahr} nur das Beste: Gesundheit, Zeit und gute Laune! ✨",
                "{gruss}, {ich wünsche|wir wünschen} dir ein glückliches neues Jahr und viel Erfolg bei allem, was du vorhast! 🌟",
                "{gruss}, {ich hoffe|wir hoffen}, {neues_jahr} schenkt dir viele Gründe zum Lachen! 😄",
                "{gruss}, frohes Neues! {Ich wünsche|Wir wünschen} dir, dass du gesund und zuversichtlich bleibst. 🍀",
                "{gruss}, {ich wünsche|wir wünschen} dir neue Abenteuer und schöne Begegnungen in {neues_jahr}! 🎇",
                "{gruss}, komm gut ins neue Jahr – {ich sende|wir senden} dir alles Liebe! 🥂",
            ],
            "formal": [
                "{gruss}, {ich wünsche|wir wünschen} Ihnen ein glückliches und gesundes neues Jahr! 🎆",
                "{gruss}, für das Jahr {neues_jahr} {sende ich|senden wir} Ihnen die besten Wünsche.",
                "{gruss}, {ich wünsche|wir wünschen} Ihnen zum Jahreswechsel alles Gute, Gesundheit und Erfolg.",
                "{gruss}, {ich wünsche|wir wünschen} Ihnen einen guten Start in ein erfolgreiches neues Jahr.",
                "{gruss}, {ich wünsche|wir wünschen} Ihnen für {neues_jahr} Gesundheit, Glück und Zufriedenheit.",
                "{gruss}, {ich sende|wir senden} Ihnen und Ihrer Familie herzliche Neujahrsgrüße.",
                "{gruss}, {ich hoffe|wir hoffen}, das neue Jahr hält viel Gutes für Sie bereit.",
                "{gruss}, {ich wünsche|wir wünschen} Ihnen ein frohes neues Jahr und viele erfreuliche Ereignisse.",
                "{gruss}, mit den besten Wünschen zum neuen Jahr – {ich denke|wir denken} an Sie.",
                "{gruss}, {ich wünsche|wir wünschen} Ihnen ein gesegnetes und friedvolles Jahr {neues_jahr}.",
            ],
            "group": [
                "{gruss}, {ich wünsche|wir wünschen} euch allen ein frohes neues Jahr! 🎆",
                "{gruss}, {ich wünsche|wir wünschen} euch alles Gute für {neues_jahr}! 🥂",
                "{gruss}, kommt gut ins neue Jahr – {ich denke|wir denken} an euch! 🍀",
                "{gruss}, prosit Neujahr in die Runde! {Ich wünsche|Wir wünschen} euch ein fröhliches Jahr. 🎉",
                "{gruss}, {ich wünsche|wir wünschen} euch Gesundheit, Glück und viele schöne Momente im neuen Jahr! ✨",
                "{gruss}, {ich wünsche|wir wünschen} euch ein richtig gutes Jahr {neues_jahr}! 🌟",
                "{gruss}, {ich hoffe|wir hoffen}, das neue Jahr gibt euch viel zu lachen! 😄",
                "{gruss}, frohes Neues! {Ich wünsche|Wir wünschen} euch, dass ihr alle gesund bleibt. 🍀",
                "{gruss}, {ich hoffe|wir hoffen} auf viele gemeinsame Erlebnisse mit euch in {neues_jahr}! 🎇",
                "{gruss}, {ich wünsche|wir wünschen} euch und euren Lieben ein glückliches neues Jahr! 🥂",
            ],
        },
        "custom": {
            "personal": [
                "{gruss}, {ich wünsche|wir wünschen} dir alles Gute zu diesem besonderen Tag: {anlass}! 🎉",
                "{gruss}, heute ist {anlass} – {ich wünsche|wir wünschen} dir einen wunderschönen Tag! ✨",
                "{gruss}, {ich sende|wir senden} dir liebe Grüße zum Anlass {anlass}! 💐",
                "{gruss}, {anlass} will gefeiert werden – {ich wünsche|wir wünschen} dir viel Freude! 🥳",
                "{gruss}, {ich wünsche|wir wünschen} dir einen schönen Tag und alles Liebe! ({anlass}) 🌟",
                "{gruss}, {anlass}! {Ich hoffe|Wir hoffen}, du genießt den Tag. 🎈",
                "{gruss}, {ich sende|wir senden} dir herzliche Grüße: {anlass}! 🍀",
                "{gruss}, ein Gruß zu {anlass} – {ich denke|wir denken} an dich! 😊",
                "{gruss}, {anlass} – {ich wünsche|wir wünschen} dir schöne Stunden und gute Laune! ☀️",
                "{gruss}, {ich wünsche|wir wünschen} dir heute alles Liebe! Anlass: {anlass}. 🎊",
            ],
            "formal": [
                "{gruss}, {ich wünsche|wir wünschen} Ihnen zum Anlass {anlass} alles Gute.",
                "{gruss}, {ich sende|wir senden} Ihnen herzliche Grüße: {anlass}.",
                "{gruss}, {ich wünsche|wir wünschen} Ihnen zu diesem besonderen Tag ({anlass}) alles Gute.",
                "{gruss}, {ich wünsche|wir wünschen} Ihnen einen angenehmen Tag zum Anlass {anlass}.",
                "{gruss}, mit den besten Wünschen: {anlass}. {Ich denke|Wir denken} an Sie.",
                "{gruss}, {ich wünsche|wir wünschen} Ihnen alles Gute und viel Freude ({anlass}).",
                "{gruss}, zum heutigen Anlass, {anlass}, {sende ich|senden wir} Ihnen herzliche Grüße.",
                "{gruss}, {anlass} – {ich wünsche|wir wünschen} Ihnen einen schönen Tag.",
                "{gruss}, {ich sende|wir senden} Ihnen freundliche Grüße zum Anlass {anlass}.",
                "{gruss}, für {anlass} {sende ich|senden wir} Ihnen die herzlichsten Wünsche.",
            ],
            "group": [
                "{gruss}, {ich wünsche|wir wünschen} euch alles Gute zu diesem besonderen Tag: {anlass}! 🎉",
                "{gruss}, heute ist {anlass} – {ich wünsche|wir wünschen} euch einen schönen Tag! ✨",
                "{gruss}, {ich sende|wir senden} liebe Grüße in die Runde: {anlass}! 💐",
                "{gruss}, {ich wünsche|wir wünschen} euch viel Spaß beim Feiern – {anlass}! 🥳",
                "{gruss}, {ich wünsche|wir wünschen} euch alles Liebe! ({anlass}) 🌟",
                "{gruss}, {anlass}! {Ich hoffe|Wir hoffen}, ihr genießt den Tag. 🎈",
                "{gruss}, {ich sende|wir senden} euch herzliche Grüße: {anlass}! 🍀",
                "{gruss}, ein Gruß zu {anlass} – {ich denke|wir denken} an euch! 😊",
                "{gruss}, {anlass} – {ich wünsche|wir wünschen} euch schöne Stunden zusammen! ☀️",
                "{gruss}, {ich wünsche|wir wünschen} euch alles Gute! Anlass: {anlass}. 🎊",
            ],
        },
    },
    "en": {
        "christmas": {
            "personal": [
                "{greeting}, {I wish|we wish} you a Merry Christmas and a few really relaxing days! 🎄",
                "{greeting}, {I wish|we wish} you a wonderful Christmas with lots of time for your loved ones! ✨",
                "{greeting}, Merry Christmas! {I hope|We hope} you enjoy the holidays. 🎅",
                "{greeting}, {I wish|we wish} you cosy days, good food and plenty of rest – Merry Christmas! 🕯️",
                "{greeting}, {I send|we send} you love and {I wish|we wish} you a peaceful time this Christmas! ⭐",
                "{greeting}, Merry Christmas! {I wish|We wish} you sparkling eyes under the tree. 🎁",
                "{greeting}, {I hope|we hope} your Christmas is warm, cheerful and relaxed! ❄️",
                "{greeting}, {I wish|we wish} you happy holidays and lots of joy with your family! 🎄",
                "{greeting}, season's greetings! {I wish|We wish} you good moments and no stress. 🌟",
                "{greeting}, {I send|we send} you warm Christmas wishes – have a restful time! 🕯️",
            ],
            "formal": [
                "{greeting}, {I wish|we wish} you a Merry Christmas and restful holidays. 🎄",
                "{greeting}, {I wish|we wish} you and your family a peaceful Christmas.",
                "{greeting}, {I wish|we wish} you a reflective Christmas and a quiet time.",
                "{greeting}, {I send|we send} you warm season's greetings and {I wish|we wish} you pleasant holidays.",
                "{greeting}, {I wish|we wish} you a blessed Christmas with many happy hours among your loved ones.",
                "{greeting}, {I wish|we wish} you a restful Christmas.",
                "{greeting}, happy holidays! {I wish|We wish} you and your family all the best.",
                "{greeting}, {I hope|we hope} Christmas brings you joy and confidence.",
                "{greeting}, {I wish|we wish} you a lovely Christmas and relaxing days.",
                "{greeting}, with {my|our} best wishes for a harmonious Christmas.",
            ],
            "group": [
                "{greeting}, {I wish|we wish} all of you a Merry Christmas! 🎄",
                "{greeting}, {I wish|we wish} you all a wonderful Christmas and relaxing days! ✨",
                "{greeting}, {I wish|we wish} you cosy holidays, good food and lots of fun together! 🎅",
                "{greeting}, Merry Christmas! {I hope|We hope} you enjoy the time with your loved ones. 🕯️",
                "{greeting}, {I wish|we wish} everyone a peaceful and cheerful season! ⭐",
                "{greeting}, {I wish|we wish} you lots of joy under the tree! 🎁",
                "{greeting}, {I wish|we wish} you warm hours and a relaxed Christmas time! ❄️",
                "{greeting}, happy holidays to the whole group – {I'm|we're} thinking of you! 🎄",
                "{greeting}, {I wish|we wish} you wonderful Christmas days! 🌟",
                "{greeting}, {I send|we send} warm Christmas wishes to all of you! 🎄",
            ],
        },
        "newyear": {
            "personal": [
                "{greeting}, happy New Year! {I wish|We wish} you health, luck and lots of good moments. 🎆",
                "{greeting}, {I wish|we wish} you all the best for {new_year}! 🥂",
                "{greeting}, a good start into the new year! {I hope|We hope} it will be a great one for you. 🍀",
                "{greeting}, cheers! {I wish|We wish} you a year full of joy. 🎉",
                "{greeting}, {I wish|we wish} you only the best for {new_year}: health, time and good spirits! ✨",
                "{greeting}, {I wish|we wish} you a happy new year and success with all your plans! 🌟",
                "{greeting}, {I hope|we hope} {new_year} gives you many reasons to laugh! 😄",
                "{greeting}, happy New Year! {I wish|We wish} you a healthy and confident year. 🍀",
                "{greeting}, {I wish|we wish} you new adventures in {new_year}! 🎇",
                "{greeting}, slide well into the new year – {I send|we send} you much love! 🥂",
            ],
            "formal": [
                "{greeting}, {I wish|we wish} you a happy and healthy New Year. 🎆",
                "{greeting}, {I send|we send} you {my|our} best wishes for {new_year}.",
                "{greeting}, {I wish|we wish} you all the best, health and success at the turn of the year.",
                "{greeting}, {I wish|we wish} you a good start into a successful new year.",
                "{greeting}, {I wish|we wish} you health, happiness and contentment for {new_year}.",
                "{greeting}, {I send|we send} warm New Year's greetings to you and your family.",
                "{greeting}, {I hope|we hope} the new year holds many good things for you.",
                "{greeting}, {I wish|we wish} you a happy New Year with many pleasant events.",
                "{greeting}, with {my|our} best wishes for the new year.",
                "{greeting}, {I wish|we wish} you a blessed and peaceful {new_year}.",
            ],
            "group": [
                "{greeting}, {I wish|we wish} all of you a happy New Year! 🎆",
                "{greeting}, {I wish|we wish} you all the best for {new_year}! 🥂",
                "{greeting}, have a great start into the new year – {I'm|we're} thinking of you! 🍀",
                "{greeting}, cheers everyone! {I wish|We wish} you a happy year. 🎉",
                "{greeting}, {I wish|we wish} you all health, luck and lots of good moments! ✨",
                "{greeting}, {I wish|we wish} you a really good {new_year}! 🌟",
                "{greeting}, {I hope|we hope} the new year makes you laugh a lot! 😄",
                "{greeting}, happy New Year! {I wish|We wish} you all a healthy one. 🍀",
                "{greeting}, {I hope|we hope} for many shared experiences with you in {new_year}! 🎇",
                "{greeting}, {I wish|we wish} you and your loved ones a happy New Year! 🥂",
            ],
        },
        "custom": {
            "personal": [
                "{greeting}, {I wish|we wish} you all the best on this special day: {occasion}! 🎉",
                "{greeting}, today is {occasion} – {I wish|we wish} you a wonderful day! ✨",
                "{greeting}, {I send|we send} you warm greetings for {occasion}! 💐",
                "{greeting}, {occasion} deserves a celebration – {I wish|we wish} you lots of fun! 🥳",
                "{greeting}, {I wish|we wish} you a lovely day and much love! ({occasion}) 🌟",
                "{greeting}, {occasion}! {I hope|We hope} you enjoy your day. 🎈",
                "{greeting}, {I send|we send} you greetings: {occasion}! 🍀",
                "{greeting}, a little hello for {occasion} – {I'm|we're} thinking of you! 😊",
                "{greeting}, {occasion} – {I wish|we wish} you happy hours and good spirits! ☀️",
                "{greeting}, {I wish|we wish} you all the best today! Occasion: {occasion}. 🎊",
            ],
            "formal": [
                "{greeting}, {I wish|we wish} you all the best on the occasion of {occasion}.",
                "{greeting}, {I send|we send} you warm greetings: {occasion}.",
                "{greeting}, {I wish|we wish} you all the best on this special day ({occasion}).",
                "{greeting}, {I wish|we wish} you a pleasant day on the occasion of {occasion}.",
                "{greeting}, with {my|our} best wishes: {occasion}.",
                "{greeting}, {I wish|we wish} you all the best and much joy ({occasion}).",
                "{greeting}, {I send|we send} you kind regards on today's occasion, {occasion}.",
                "{greeting}, {occasion} – {I hope|we hope} you have a lovely day.",
                "{greeting}, {I send|we send} you friendly greetings for {occasion}.",
                "{greeting}, {I send|we send} you {my|our} warmest wishes for {occasion}.",
            ],
            "group": [
                "{greeting}, {I wish|we wish} you all the best on this special day: {occasion}! 🎉",
                "{greeting}, today is {occasion} – {I wish|we wish} you a great day! ✨",
                "{greeting}, {I send|we send} greetings to everyone: {occasion}! 💐",
                "{greeting}, {I wish|we wish} you a great celebration – {occasion}! 🥳",
                "{greeting}, {I send|we send} much love to all of you! ({occasion}) 🌟",
                "{greeting}, {occasion}! {I hope|We hope} you enjoy the day. 🎈",
                "{greeting}, {I send|we send} warm greetings to you all: {occasion}! 🍀",
                "{greeting}, a hello for {occasion} – {I'm|we're} thinking of you! 😊",
                "{greeting}, {occasion} – {I wish|we wish} you happy hours together! ☀️",
                "{greeting}, {I wish|we wish} you all the best! Occasion: {occasion}. 🎊",
            ],
        },
    },
}


def clean_str(value: Any, field: str, max_len: int = 120) -> str:
    """Return a stripped string, rejecting overlong input."""
    text = "" if value is None else str(value).strip()
    if len(text) > max_len:
        raise ValueError(f"{field} is too long")
    return text


def clean_texts(value: Any, field: str) -> list[str] | None:
    """Return a list of non-empty texts or None (= use the defaults)."""
    if value is None:
        return None
    if not isinstance(value, list):
        raise ValueError(f"{field} must be a list")
    items = [str(v).strip() for v in value if str(v).strip()]
    if len(items) > MAX_TEXTS or any(len(v) > MAX_TEXT_LENGTH for v in items):
        raise ValueError(f"{field} is too long")
    return items or None


def clean_time(value: Any, field: str) -> str:
    """Return 'HH:MM:SS' or an empty string."""
    if value in (None, ""):
        return ""
    try:
        parts = [int(p) for p in str(value).split(":")]
        while len(parts) < 3:
            parts.append(0)
        hour, minute, second = parts[:3]
        if not (0 <= hour < 24 and 0 <= minute < 60 and 0 <= second < 60):
            raise ValueError
    except ValueError as err:
        raise ValueError(f"{field} must be HH:MM[:SS]") from err
    return f"{hour:02d}:{minute:02d}:{second:02d}"


def default_occasions() -> list[dict[str, Any]]:
    """The built-in occasions, switched off."""
    return [normalize_occasion({"id": kind}) for kind in BUILTIN_OCCASIONS]


def normalize_occasion(data: dict[str, Any], base: dict[str, Any] | None = None) -> dict[str, Any]:
    """Validate an occasion. ``base`` provides defaults when updating."""
    merged = {**(base or {}), **data}
    ident = str(merged.get("id") or uuid.uuid4().hex)
    builtin = ident in BUILTIN_OCCASIONS
    kind = ident if builtin else "custom"
    default_month, default_day = BUILTIN_OCCASIONS.get(ident, (0, 0))
    name = clean_str(merged.get("name"), "name", 60)
    if not builtin and not name:
        raise ValueError("name is required")
    try:
        month = int(merged.get("month") or default_month)
        day = int(merged.get("day") or default_day)
        date(2000, month, day)  # leap year, so 29 February is accepted
    except (TypeError, ValueError) as err:
        raise ValueError("date is invalid") from err
    send_time = clean_time(merged.get("send_time"), "send_time")
    send_time_end = clean_time(merged.get("send_time_end"), "send_time_end") if send_time else ""
    if send_time_end and send_time_end <= send_time:
        raise ValueError("send_time_end must be later than send_time")
    recipient_ids = merged.get("recipient_ids") or []
    if not isinstance(recipient_ids, list):
        raise ValueError("recipient_ids must be a list")
    return {
        "id": ident,
        "kind": kind,
        "name": name,
        "enabled": bool(merged.get("enabled", False)),
        "month": month,
        "day": day,
        "send_time": send_time,
        "send_time_end": send_time_end,
        "title": clean_str(merged.get("title"), "title", 100),
        "title_enabled": bool(merged.get("title_enabled", True)),
        "recipient_ids": list(dict.fromkeys(str(r) for r in recipient_ids)),
        **{key: clean_texts(merged.get(key), key) for key in TEXT_KEYS},
    }


def clean_voice(value: Any) -> str:
    """Return 'ich', 'wir' or '' (= decided by signature or settings)."""
    voice = clean_str(value, "voice").lower()
    if voice and voice not in VOICES:
        raise ValueError("voice must be 'ich', 'wir' or empty")
    return voice


def clean_occasion_texts(value: Any) -> dict[str, list[str]]:
    """Own texts of a recipient per occasion id; empty entries are dropped."""
    if value is None:
        return {}
    if not isinstance(value, dict) or len(value) > 100:
        raise ValueError("custom_texts must map occasions to texts")
    result = {}
    for occasion_id, texts in value.items():
        if cleaned := clean_texts(texts, "custom_texts"):
            result[str(occasion_id)] = cleaned
    return result


def normalize_recipient(data: dict[str, Any], base: dict[str, Any] | None = None) -> dict[str, Any]:
    """Validate a recipient of holiday greetings."""
    merged = {**(base or {}), **data}
    style = clean_str(merged.get("style") or "personal", "style").lower()
    if style not in RECIPIENT_STYLES:
        raise ValueError("style must be 'personal', 'formal' or 'group'")
    salutation = clean_str(merged.get("salutation"), "salutation").lower()
    if salutation not in ("herr", "frau", ""):
        raise ValueError("salutation must be 'herr', 'frau' or empty")
    first = clean_str(merged.get("first_name"), "first_name")
    if not first:
        raise ValueError("first_name is required")
    target = clean_str(merged.get("target"), "target", 200)
    if not target:
        raise ValueError("target is required")
    return {
        "id": str(merged.get("id") or uuid.uuid4().hex),
        "first_name": first,
        "last_name": clean_str(merged.get("last_name"), "last_name"),
        "salutation": salutation,
        "style": style,
        "target": target,
        "greeting_line": clean_str(merged.get("greeting_line"), "greeting_line", 100),
        "signature_id": clean_str(merged.get("signature_id"), "signature_id", 60),
        "voice": clean_voice(merged.get("voice")),
        "ai_note": clean_str(merged.get("ai_note"), "ai_note", 500),
        "custom_texts": clean_occasion_texts(merged.get("custom_texts")),
    }


def normalize_signatures(value: Any) -> list[dict[str, str]]:
    """Validate the list of signatures."""
    if value is None:
        return []
    if not isinstance(value, list) or len(value) > 20:
        raise ValueError("signatures must be a list")
    result = []
    for item in value:
        if not isinstance(item, dict):
            raise ValueError("signatures must be a list")
        text = clean_str(item.get("text"), "signature", 200)
        if not text:
            continue
        result.append(
            {
                "id": str(item.get("id") or uuid.uuid4().hex),
                "text": text,
                "voice": clean_voice(item.get("voice")),
            }
        )
    return result


def _signature(settings: dict[str, Any], signature_id: str) -> dict[str, str]:
    """Return the signature to use: '' = default, 'none' = without."""
    if signature_id == "none":
        return {}
    by_id = {s["id"]: s for s in settings.get("signatures", [])}
    return by_id.get(signature_id) or by_id.get(settings.get("default_signature", ""), {})


def signature_text(settings: dict[str, Any], signature_id: str) -> str:
    """Return the text of the signature to use."""
    return _signature(settings, signature_id).get("text", "")


def resolve_voice(settings: dict[str, Any], entry: dict[str, Any]) -> str:
    """'ich' or 'wir': own choice, else that of the signature, else the general one."""
    return (
        entry.get("voice")
        or _signature(settings, entry.get("signature_id", "")).get("voice")
        or settings.get("default_voice")
        or "ich"
    )


def sign(message: str, template: str, signature: str) -> str:
    """Append the signature unless the template places it itself."""
    if not signature or "{unterschrift}" in template or "{signature}" in template:
        return message
    return f"{message}\n{signature}"


def occasion_name(occasion: dict[str, Any], lang: str) -> str:
    """Return the display name."""
    return occasion.get("name") or OCCASION_NAMES[lang][occasion["kind"]]


def occasion_date(occasion: dict[str, Any], year: int) -> date:
    """Return the date of the occasion in a year (29 Feb -> 1 Mar)."""
    return occurrence(occasion["month"], occasion["day"], year)


def texts_for(occasion: dict[str, Any], style: str, lang: str) -> list[str]:
    """Return the own texts of an occasion or the defaults."""
    return occasion.get(f"texts_{style}") or HOLIDAY_TEXTS[lang][occasion["kind"]][style]


def recipient_greeting(recipient: dict[str, Any], lang: str) -> str:
    """Build the salutation line of a recipient."""
    if recipient.get("greeting_line"):
        return recipient["greeting_line"]
    if recipient["style"] == "group":
        return GROUP_GREETING[lang]
    return greeting_for(recipient, lang)


def build_holiday_message(
    occasion: dict[str, Any],
    recipient: dict[str, Any],
    day: date,
    lang: str,
    signature: str = "",
    rng: random.Random | None = None,
    voice: str = "ich",
) -> str:
    """Render a random text of the occasion for one recipient."""
    own = recipient.get("custom_texts", {}).get(occasion["id"])
    template = (rng or random).choice(own or texts_for(occasion, recipient["style"], lang))
    greeting = recipient_greeting(recipient, lang)
    first = recipient.get("first_name", "")
    last = recipient.get("last_name", "")
    full = " ".join(p for p in (first, last) if p)
    salutation = {
        "de": {"herr": "Herr", "frau": "Frau", "": ""},
        "en": {"herr": "Mr.", "frau": "Ms.", "": ""},
    }[lang][recipient.get("salutation", "")]
    name = occasion_name(occasion, lang)
    new_year = day.year + 1 if day.month == 12 else day.year
    context = {
        "gruss": greeting,
        "greeting": greeting,
        "name": first,
        "vorname": first,
        "first_name": first,
        "nachname": last,
        "last_name": last,
        "vollername": full,
        "full_name": full,
        "anrede": salutation,
        "salutation": salutation,
        "datum": format_short_date(day, lang),
        "date": format_short_date(day, lang),
        "anlass": name,
        "occasion": name,
        "jahr": day.year,
        "year": day.year,
        "neues_jahr": new_year,
        "new_year": new_year,
        "unterschrift": signature,
        "signature": signature,
    }
    return sign(render(apply_voice(template, voice), context), template, signature)
