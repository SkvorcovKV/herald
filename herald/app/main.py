"""Точка входа приложения «Герольд».

Запускает uvicorn на 127.0.0.1 в диапазоне портов 12700–12799,
открывает системный браузер, размещает иконку в системном трее.
"""

from __future__ import annotations

import socket
import webbrowser
from contextlib import closing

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


def main() -> None:
    port = find_free_port()
    webbrowser.open(f"http://{HOST}:{port}/")
    uvicorn.run(app, host=HOST, port=port)


if __name__ == "__main__":
    main()