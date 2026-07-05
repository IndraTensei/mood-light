#!/usr/bin/env python3
"""
mood_light.mood_synonyms
~~~~~~~~~~~~~~~~~~~~~~~~
Maps arbitrary mood words/emotions to canonical palette families.
Uses fuzzy matching so users don't have to guess exact keywords.
"""

from difflib import SequenceMatcher

# Canonical mood families → list of synonyms/associations
MOOD_SYNONYMS: dict[str, list[str]] = {
    "happy": [
        "happy", "joyful", "cheerful", "glad", "delighted", "elated",
        "upbeat", "content", "pleased", "blissful", "jovial", "sunny",
        "ecstatic", "euphoric", "thrilled", "overjoyed", "grateful",
    ],
    "sad": [
        "sad", "melancholy", "gloomy", "blue", "down", "unhappy",
        "sorrowful", "depressed", "mournful", "wistful", "nostalgic",
        "heartbroken", "lonely", "miserable", "despondent", "somber",
    ],
    "calm": [
        "calm", "peaceful", "serene", "tranquil", "relaxed", "zen",
        "mellow", "soothing", "gentle", "still", "placid", "composed",
        "centered", "mindful", "restful", "quiet",
    ],
    "energetic": [
        "energetic", "pumped", "hyped", "fired", "motivated", "amped",
        "lively", "vibrant", "dynamic", "spirited", "enthusiastic",
        "passionate", "driven", "determined", "powerful", "intense",
    ],
    "romantic": [
        "romantic", "loving", "affectionate", "tender", "passionate",
        "intimate", "dreamy", "flirty", "adoring", "enamored",
        "infatuated", "worshipful", "cherishing", "sweet",
    ],
    "mysterious": [
        "mysterious", "enigmatic", "dark", "shadowy", "ethereal",
        "otherworldly", "arcane", "cryptic", "haunting", "eerie",
        "nocturnal", "occult", "magical", "surreal", "dreamy",
    ],
    "creative": [
        "creative", "inspired", "imaginative", "artistic", "innovative",
        "inventive", "visionary", "expressive", "original", "resourceful",
        "curious", "experimental", "playful", "whimsical",
    ],
    "angry": [
        "angry", "furious", "rage", "mad", "irritated", "frustrated",
        "aggravated", "hostile", "bitter", "resentful", "outraged",
        "livid", "incensed", "seething", "stormy", "volatile",
    ],
    "hopeful": [
        "hopeful", "optimistic", "positive", "encouraged", "confident",
        "faithful", "expectant", "uplifted", "inspired", "bright",
        "promising", "aspirational", "empowered", "resilient",
    ],
    "cozy": [
        "cozy", "snug", "warm", "comfortable", "homely", "hygge",
        "intimate", "familiar", "welcoming", "soft", "wrapped",
        "blanket", "fireside", "autumnal", "rustic",
    ],
    "focused": [
        "focused", "determined", "disciplined", "sharp", "alert",
        "attentive", "diligent", " diligent", "rigorous", "precise",
        "methodical", "analytical", "productive", "efficient",
    ],
    "playful": [
        "playful", "fun", "silly", "goofy", "witty", "cheeky",
        "mischievous", "lighthearted", "carefree", "spontaneous",
        "adventurous", "bubbly", "whimsical", "quirky",
    ],
    "anxious": [
        "anxious", "worried", "nervous", "tense", "uneasy", "restless",
        "jittery", "on edge", "apprehensive", "fretful", "panicky",
        "stressed", "overwhelmed", "fidgety", "edgy",
    ],
    "confident": [
        "confident", "assured", "bold", "self-assured", "empowered",
        "certain", "poised", "strong", "determined", "fearless",
        "unwavering", "assertive", "resolute", "tenacious",
    ],
}

# Build a flat lookup: synonym → canonical mood
_SYNONYM_TO_CANONICAL: dict[str, str] = {}
for canonical, synonyms in MOOD_SYNONYMS.items():
    for syn in synonyms:
        _SYNONYM_TO_CANONICAL[syn] = canonical


def resolve_mood(word: str) -> str:
    """
    Resolve a user-provided mood word to a canonical mood family.
    Uses exact match first, then fuzzy matching against all known synonyms.
    Falls back to 'happy' if nothing matches.
    """
    word_lower = word.lower().strip()

    # Exact match
    if word_lower in _SYNONYM_TO_CANONICAL:
        return _SYNONYM_TO_CANONICAL[word_lower]

    # Fuzzy match
    best_score = 0.0
    best_mood = "happy"
    for syn, canonical in _SYNONYM_TO_CANONICAL.items():
        score = SequenceMatcher(None, word_lower, syn).ratio()
        if score > best_score and score >= 0.65:
            best_score = score
            best_mood = canonical

    return best_mood


def list_moods() -> list[str]:
    """Return all available canonical mood families."""
    return list(MOOD_SYNONYMS.keys())


def get_synonyms(canonical_mood: str) -> list[str]:
    """Return synonyms for a canonical mood family."""
    return MOOD_SYNONYMS.get(canonical_mood, [])
