"""Spoken forms of compact notations used by the Esperanto sentence quiz."""

# Match the entire displayed string so a later text edit cannot silently inherit
# an old reading. Derive audio keys from speech, keeping previous URLs distinct.
READINGS = {
    "Mi revenos je la 13:30": "Mi revenos je la dek-tria kaj duono",
    "La loka tempo estas 21:34": "La loka tempo estas la dudek-unua kaj tridek kvar minutoj",
    "Pordegoj 1-32": "Pordegoj de unu ĝis tridek du",
    "Mi malofte kondukas pli rapide ol 100 km/h":
        "Mi malofte kondukas pli rapide ol cent kilometroj hore",
    "Kajo 11 por la 10:22 al Varsovio": "Kajo dek unu por la deka kaj dudek du al Varsovio",
    "Vespermanĝo estas servata inter la 18-a kaj la 21:30":
        "Vespermanĝo estas servata de la dek-oka ĝis la dudek-unua kaj duono",
    "Mia retpoŝtadreso estas name@example.com":
        "Mia retpoŝtadreso estas name ĉe example punkto com",
    "Estas 22°C": "Estas dudek du celsiaj gradoj",
    "Verŝajne ĉirkaŭ 30°C": "Verŝajne ĉirkaŭ tridek celsiaj gradoj",
}


def phrase_reading(phrase: str) -> str:
    """Use the original text except where Spomenka would drop meaning."""
    return READINGS.get(phrase, phrase)
