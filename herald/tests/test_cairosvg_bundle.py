"""Проверка cairosvg внутри окружения бандла (с вложенными DLL Cairo)."""

from __future__ import annotations

import cairosvg

svg = '<svg width="100" height="100" xmlns="http://www.w3.org/2000/svg"><rect width="100" height="100" fill="#C8102E"/></svg>'
png = cairosvg.svg2png(bytestring=svg.encode("utf-8"))
assert len(png) > 0, "cairosvg вернул пустой результат"
assert png[:8] == b"\x89PNG\r\n\x1a\n", "Результат не является PNG"
print(f"CAIROSVG С ВЛОЖЕННЫМИ DLL: OK, PNG {len(png)} байт")
