"""PyInstaller runtime-hook для каталога с DLL Cairo (GTK-рантайм).

Копирует необходимые DLL из системного каталога GTK во временную папку
PyInstaller (`_MEIPASS`) и добавляет её в PATH, чтобы cairosvg/cairocffi
могли загрузить `libcairo-2.dll` и зависимости без установленного GTK на целевой машине.
"""

from __future__ import annotations

import os
import shutil
import sys

# Имена DLL, которые требуются cairosvg/cairocffi на Windows.
# Pango / gdk-pixbuf не требуются (см. уточнение заказчика).
CAIRO_DLLS = [
    "libcairo-2.dll",
    "libpixman-1-0.dll",
    "libfreetype-6.dll",
    "libfontconfig-1.dll",
    "libpng16-16.dll",
    "zlib1.dll",
    "libexpat-1.dll",
    "libbz2-1.dll",
    "libintl-8.dll",
    "libglib-2.0-0.dll",
    "libiconv-2.dll",
    "libwinpthread-1.dll",
]

# Возможные場所 установки GTK-рантайма на машине сборки.
GTK_CANDIDATES = [
    r"C:\Program Files\GTK3 Runtime\bin",
    r"C:\Program Files (x86)\GTK3 Runtime\bin",
    r"C:\GTK\bin",
    os.environ.get("GTK_BASEPATH", "") + r"\bin" if os.environ.get("GTK_BASEPATH") else "",
]


def find_gtk_bin() -> str | None:
    for candidate in GTK_CANDIDATES:
        if candidate and os.path.isdir(candidate):
            if any(os.path.isfile(os.path.join(candidate, dll)) for dll in CAIRO_DLLS):
                return candidate
    return None


def main() -> None:
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        gtk_bin = find_gtk_bin()
        if gtk_bin is None:
            return  # GTK не найден — cairosvg вернёт понятную ошибку на целевой машине
        meipass_bin = os.path.join(sys._MEIPASS, "cairo_dlls")
        os.makedirs(meipass_bin, exist_ok=True)
        for dll in CAIRO_DLLS:
            src = os.path.join(gtk_bin, dll)
            dst = os.path.join(meipass_bin, dll)
            if os.path.isfile(src) and not os.path.exists(dst):
                shutil.copy2(src, dst)
        # Добавляем каталог с DLL в PATH, чтобы cairocffi нашёл библиотеку
        os.environ["PATH"] = meipass_bin + os.pathsep + os.environ.get("PATH", "")


main()