"""Optional text suggestions from a Home Assistant AI task entity.

Only the occasion, the form of address and what the user typed are sent to the AI. Names,
birth dates and notify targets are never part of the request; texts use placeholders.
"""

from __future__ import annotations

import re

from homeassistant.core import HomeAssistant
from homeassistant.exceptions import HomeAssistantError

AI_DOMAIN = "ai_task"
_FEATURE_GENERATE_DATA = 1
_BULLET = re.compile(r"^\s*(?:\d{1,2}\s*[.)]|[-*•])\s*")

_STYLE = {
    "de": {
        "personal": "persönlich und herzlich, die Person wird geduzt",
        "formal": "förmlich und höflich, die Person wird gesiezt",
        "group": "herzlich an eine Gruppe, mit „ihr“ und „euch“",
    },
    "en": {
        "personal": "personal and warm, to one person you know well",
        "formal": "formal and polite",
        "group": "warm, addressed to a whole group",
    },
}


def ai_entities(hass: HomeAssistant) -> list[dict[str, str]]:
    """Return the AI task entities that can generate text."""
    return [
        {"value": state.entity_id, "label": state.name}
        for state in sorted(hass.states.async_all(AI_DOMAIN), key=lambda s: s.entity_id)
        if int(state.attributes.get("supported_features", 0)) & _FEATURE_GENERATE_DATA
    ]


def build_instructions(lang: str, occasion: str, style: str, birthday: bool, wishes: str) -> str:
    """Return the prompt for ten one-line messages."""
    if lang == "de":
        lines = [
            f"Schreibe genau 10 verschiedene, kurze Grußnachrichten auf Deutsch zum Anlass: {occasion}.",
            f"Stil: {_STYLE['de'][style]}.",
            "Jede Nachricht steht in genau einer Zeile und beginnt mit dem Platzhalter {gruss} und einem Komma.",
            "Die geschweiften Platzhalter bleiben unverändert stehen; schreibe keine Namen.",
            "Keine Nummerierung, keine Anführungszeichen, keine Unterschrift, keine Einleitung.",
            "Passende Emojis sind erlaubt.",
            "Die Texte müssen von einer Person oder von mehreren gesendet werden können. Wo der Absender "
            "von sich spricht, schreibe beide Formen als {ich-Form|wir-Form}, zum Beispiel "
            "{ich wünsche|wir wünschen}, {ich schicke|wir schicken} oder {mein|unser}. Ein Verb steht immer "
            "zusammen mit seinem Pronomen in den Klammern, damit beide Fassungen grammatisch richtig sind: "
            "nie {ich|wir} und das Verb außerhalb. Innerhalb dieser Klammern steht kein weiterer Platzhalter. "
            "Mindestens fünf Nachrichten enthalten eine solche Stelle.",
        ]
        if birthday:
            lines.append("Höchstens vier Nachrichten dürfen den Platzhalter {alter} für das erreichte Alter enthalten.")
            lines.append("Schreibe keine Jahreszahlen.")
        else:
            lines.append(
                "Schreibe nie eine Jahreszahl aus, weil die Texte jedes Jahr verwendet werden. Für das neue "
                "Jahr nach dem Jahreswechsel steht der Platzhalter {neues_jahr}, für das laufende Jahr {jahr}."
            )
        if wishes:
            lines.append(f"Wünsche des Absenders: {wishes}")
    else:
        lines = [
            f"Write exactly 10 different, short greeting messages in English for: {occasion}.",
            f"Style: {_STYLE['en'][style]}.",
            "Every message is exactly one line and starts with the placeholder {greeting} followed by a comma.",
            "Keep placeholders in curly braces unchanged; do not write any names.",
            "No numbering, no quotation marks, no signature, no introduction.",
            "Fitting emojis are welcome.",
            "The texts must work for one sender or several. Where the sender speaks about themselves, "
            "write both forms as {singular|plural}, for example {I wish|we wish}, {I am|we are} or {my|our}. "
            "Keep a verb inside the braces whenever it differs between both forms. "
            "Do not put another placeholder inside these braces. At least five messages contain such a spot.",
        ]
        if birthday:
            lines.append("At most four messages may contain the placeholder {age} for the age reached.")
            lines.append("Do not write any year numbers.")
        else:
            lines.append(
                "Never write a year as a number, because the texts are used every year. Use the placeholder "
                "{new_year} for the coming year after New Year and {year} for the current one."
            )
        if wishes:
            lines.append(f"Wishes of the sender: {wishes}")
    return "\n".join(lines)


def parse_texts(raw: str) -> list[str]:
    """Turn the answer of the AI into a clean list of messages."""
    texts = []
    for line in str(raw).splitlines():
        text = _BULLET.sub("", line).strip().strip('"„“”').strip()
        if not text or text.startswith(("#", "```")) or text.endswith(":"):
            continue
        texts.append(text[:600])
    return texts[:10]


async def async_generate_texts(
    hass: HomeAssistant,
    *,
    entity_id: str,
    lang: str,
    occasion: str,
    style: str,
    birthday: bool,
    wishes: str,
) -> list[str]:
    """Ask the AI for ten messages."""
    available = [e["value"] for e in ai_entities(hass)]
    if not hass.services.has_service(AI_DOMAIN, "generate_data") or not available:
        raise HomeAssistantError("No AI task entity is available")
    if entity_id not in available:
        entity_id = available[0]
    response = await hass.services.async_call(
        AI_DOMAIN,
        "generate_data",
        {
            "task_name": "geburtstage_texts",
            "entity_id": entity_id,
            "instructions": build_instructions(lang, occasion, style, birthday, wishes),
        },
        blocking=True,
        return_response=True,
    )
    texts = parse_texts((response or {}).get("data", ""))
    if not texts:
        raise HomeAssistantError("The AI did not return any texts")
    return texts
