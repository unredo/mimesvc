from typing import Any

from fastapi.testclient import TestClient
from pytest import MonkeyPatch

from .main import app, settings

client = TestClient(app)

mime_url = "/mime"

boundary = "--xxyyzz"
boundary_headers = [
	("Content-Type", "multipart/form-data; boundary=xxyyzz"),
]

js_sample = """
class Logger {
	log(x) {
		console.log(x)
	}
}

let text = "Hello World!";
let l = new Logger();

l.log(text);

"""

js_files = {
	"ufile": (
		"hello.js",
		"\r\n" + boundary + "\n\n" + js_sample,
	)
}

json_fail: dict[str, Any] = {
	"success": False,
	"description": "unknown",
	"score": -1.0,
	"is_text": False,
	"mime_type": "n/a",
}


def test_get_ready():
	response = client.get("/ready")
	assert response.status_code == 200
	assert response.json() == {"status": "ok"}


def test_post_mime_text():
	response = client.post(
		mime_url,
		headers=boundary_headers,
		files={"ufile": ("name.txt", "\r\n" + boundary + "\n\ntext")},
	)

	json = response.json()

	assert response.status_code == 200
	assert not json.get("success")
	assert json.get("mime_type") == "text/plain"
	assert json.get("is_text")
	assert json.get("description") == "Generic text document"
	assert json.get("score") > 0.5


def test_post_mime_js():
	response = client.post(mime_url, headers=boundary_headers, files=js_files)

	json = response.json()

	assert response.status_code == 200
	assert not json.get("success")
	assert json.get("mime_type") == "application/javascript"
	assert json.get("is_text")
	assert json.get("description") == "JavaScript source"
	assert json.get("score") > 0.5


def test_post_mime_empty():
	response = client.post(mime_url, headers=boundary_headers, files={"ufile": ("some.txt", "")})

	json = response.json()

	assert response.status_code == 200
	assert json == json_fail


def test_memory_limit_low(monkeypatch: MonkeyPatch):
	monkeypatch.setattr(settings, "memory_limit", 10)

	response = client.post(mime_url, headers=boundary_headers, files=js_files)

	assert response.status_code == 200
	assert response.json() == json_fail


def test_threshold_low(monkeypatch: MonkeyPatch):
	threshold = 0.1
	monkeypatch.setattr(settings, "threshold", threshold)

	response = client.post(mime_url, headers=boundary_headers, files=js_files)

	assert response.status_code == 200
	json = response.json()
	assert json.get("success")
	assert json.get("mime_type") == "application/javascript"
	assert json.get("is_text")
	assert json.get("description") == "JavaScript source"
	assert json.get("score") > threshold
