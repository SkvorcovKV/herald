"""PyInstaller runtime-hook для каталога с DLL Cairo (GTK-рантайм).

Добавляет каталог `_MEIPASS/cairo_dlls` в PATH, чтобы cairosvg/cairocffi
могли загрузить `libcairo-2.dll` и зависимости без установленного GTK на целевой машине.
DLL включаются в бандл при сборке через --add-binary.
"""

from __future__ import annotations

import os
import sys

CAIRO_DLL_DIR = "cairo_dlls"


def main() -> None:
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        dll_dir = os.path.join(sys._MEIPASS, CAIRO_DLL_DIR)
        if os.path.isdir(dll_dir):
            os.environ["PATH"] = dll_dir + os.pathsep + os.environ.get("PATH", "")


main()
