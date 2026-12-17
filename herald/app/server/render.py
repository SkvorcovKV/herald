"""Экспорт PNG / SVG / PDF (раздел 3.9, ФТ-80–ФТ-83 ТЗ)."""

from __future__ import annotations

from typing import Any


def export(state: dict[str, Any], fmt: str, params: dict[str, Any]) -> bytes:
    """Возвращает байты экспортированного файла (заглушка Этапа 0)."""
    raise NotImplementedError("Экспорт реализуется на Этапе 9.")
