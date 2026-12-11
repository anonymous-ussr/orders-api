import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "app"))

from app import application


def call(path):
    captured = {}

    def start_response(status, headers):
        captured["status"] = status

    body = b"".join(application({"PATH_INFO": path}, start_response))
    return captured["status"], json.loads(body)


def test_health():
    status, body = call("/health")
    assert status == "200 OK"
    assert body == {"status": "ok"}


def test_unknown_path():
    status, _ = call("/nope")
    assert status == "404 Not Found"
