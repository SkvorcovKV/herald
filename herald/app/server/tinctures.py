"""Словарь тинктур и проверка правила тинктур (разделы 6.2, 8.1 ТЗ)."""

from __future__ import annotations

TINCTURES: dict[str, dict[str, str]] = {
    "or": {"name": "золото", "category": "metal", "hex": "#F8D000"},
    "argent": {"name": "серебро", "category": "metal", "hex": "#F5F5F5"},
    "gules": {"name": "червлень", "category": "color", "hex": "#C8102E"},
    "azure": {"name": "лазурь", "category": "color", "hex": "#0F4CA8"},
    "vert": {"name": "зелень", "category": "color", "hex": "#1E7A2E"},
    "sable": {"name": "чернь", "category": "color", "hex": "#1A1A1A"},
    "purpure": {"name": "пурпур", "category": "color", "hex": "#7A2E6F"},
    "tenne": {"name": "тан", "category": "color", "hex": "#C8702A"},
    "sanguine": {"name": "сангвин", "category": "color", "hex": "#8A1A2F"},
    "ermine": {"name": "горностай", "category": "fur", "hex": "#F5F5F5"},
    "ermines": {"name": "противогорностай", "category": "fur", "hex": "#1A1A1A"},
}


def get_tincture(code: str) -> dict[str, str] | None:
    return TINCTURES.get(code)
