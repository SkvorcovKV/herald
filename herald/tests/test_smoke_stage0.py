"""Smoke-тест Этапа 0 (раздел 9 ТЗ).

Проверяет:
- uvicorn поднимается на 127.0.0.1 в диапазоне 12700–12799;
- GET /api/ping возвращает {"app": "gerald"};
- GET /api/health возвращает {"status": "ok"};
- cairosvg рендерит тестовый SVG в PNG без системного GTK.
"""

from __future__ import annotations

import socket
import subprocess
import sys
import time
from contextlib import closing
from pathlib import Path

import cairosvg
import requests

HOST = "127.0.0.1"
PORT_MIN = 12700
PORT_MAX = 12799


def find_free_port() -> int:
    for port in range(PORT_MIN, PORT_MAX + 1):
        with closing(socket.socket(socket.AF_INET, socket.SOCK_STREAM)) as sock:
            if sock.connect_ex((HOST, port)) != 0:
                return port
    raise RuntimeError(f"Нет свободных портов {PORT_MIN}–{PORT_MAX}")


def test_smoke_stage0() -> None:
    port = find_free_port()
    base_url = f"http://{HOST}:{port}"

    # Запускаем uvicorn как дочерний процесс
    proc = subprocess.Popen(
        [
            sys.executable,
            "-m",
            "uvicorn",
            "herald.app.server.routes:app",
            "--host",
            HOST,
            "--port",
            str(port),
        ],
        cwd=str(Path(__file__).resolve().parent.parent.parent),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    try:
        # Ждём готовности сервера (до 15 секунд)
        deadline = time.time() + 15
        ready = False
        while time.time() < deadline:
            try:
                r = requests.get(f"{base_url}/api/ping", timeout=1)
                if r.status_code == 200 and r.json() == {"app": "gerald"}:
                    ready = True
                    break
            except Exception:
                time.sleep(0.25)
        assert ready, "Сервер не отвечает на /api/ping"

        # health
        r = requests.get(f"{base_url}/api/health", timeout=2)
        assert r.status_code == 200
        assert r.json()["status"] == "ok"

        # cairosvg рендер тестового SVG в PNG
        svg = '<svg width="100" height="100" xmlns="http://www.w3.org/2000/svg"><rect width="100" height="100" fill="#C8102E"/></svg>'
        png = cairosvg.svg2png(bytestring=svg.encode("utf-8"))
        assert len(png) > 0, "cairosvg не вернул байты PNG"
        assert png[:8] == b"\x89PNG\r\n\x1a\n", "Результат не является PNG"

    finally:
        proc.terminate()
        proc.wait(timeout=5)


if __name__ == "__main__":
    test_smoke_stage0()
    print("SMOKE-TEST ЭТАПА 0: OK")
