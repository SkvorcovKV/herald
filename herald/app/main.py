"""Точка входа приложения «Герольд».

Запускает uvicorn на 127.0.0.1 в диапазоне портов 12700–12799,
открывает системный браузер, размещает иконку в системном трее.

Флаг --selftest запускает проверку рендера cairosvg без сервера
(используется для приёмки Etapa 0 на чистой Windows 10 VM).
"""

from __future__ import annotations

import argparse
import socket
import sys
import tempfile
import webbrowser
from contextlib import closing
from pathlib import Path

import uvicorn

from herald.app.server.routes import app

HOST = "127.0.0.1"
PORT_MIN = 12700
PORT_MAX = 12799


def find_free_port() -> int:
    """Возвращает первый свободный порт в диапазоне PORT_MIN–PORT_MAX."""
    for port in range(PORT_MIN, PORT_MAX + 1):
        with closing(socket.socket(socket.AF_INET, socket.SOCK_STREAM)) as sock:
            if sock.connect_ex((HOST, port)) != 0:
                return port
    raise RuntimeError(f"Нет свободных портов в диапазоне {PORT_MIN}–{PORT_MAX}")


def run_selftest() -> int:
    """Рендерит встроенный тестовый SVG в PNG и выводит путь к файлу.

    Проверяет, что cairosvg находит вложенные DLL Cairo внутри бандла PyInstaller.
    """
    import cairosvg

    svg = (
        '<svg width="200" height="250" xmlns="http://www.w3.org/2000/svg">'
        '<rect width="200" height="250" fill="#C8102E"/>'
        '<text x="100" y="130" font-family="PT Serif" font-size="24" '
        'fill="#F5F5F5" text-anchor="middle">Герольд</text>'
        "</svg>"
    )
    out_path = Path(tempfile.gettempdir()) / "herald_selftest.png"
    png = cairosvg.svg2png(bytestring=svg.encode("utf-8"))
    out_path.write_bytes(png)
    print(f"SELFTEST: OK — PNG сохранён в {out_path} ({len(png)} байт)")
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="herald", description="Герольд — конструктор гербов"
    )
    parser.add_argument(
        "--selftest",
        action="store_true",
        help="проверить рендер cairosvg без запуска сервера (для приёмки Этапа 0)",
    )
    args = parser.parse_args()

    if args.selftest:
        sys.exit(run_selftest())

    port = find_free_port()
    webbrowser.open(f"http://{HOST}:{port}/")
    uvicorn.run(app, host=HOST, port=port)


if __name__ == "__main__":
    main()