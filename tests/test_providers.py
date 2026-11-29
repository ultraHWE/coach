"""Providers: the offline matcher is deterministic and quotes verbatim; the HTTP providers send
the right shape and fail with a plain message; a missing key or model id is caught before any call."""

from __future__ import annotations

import json

import httpx
import pytest
import yaml

from coachkit import providers
from coachkit.providers import Provider, ProviderError, build_provider, offline_complete

INPUT = {
    "transcript": [
        {
            "role": "answer",
            "text": "The network layer carries packets between end systems across many subnetworks. It gives the transport layer independence from routing. A router works at layer 2 of the model.",
        },
    ],
    "criteria": [
        {
            "id": "c1",
            "text": "States its purpose: carries packets between end systems across subnetworks, giving the transport layer independence from routing",
            "must_not": False,
        },
        {
            "id": "c2",
            "text": "Explains flow control windows and retransmission timers",
            "must_not": False,
        },
        {"id": "m2", "text": "Claims a router works at layer 2", "must_not": True},
    ],
}


def test_offline_marks_present_absent_and_must_not_with_verbatim_quotes():
    out = json.loads(offline_complete("Input:\n" + json.dumps(INPUT)))
    marks = {m["id"]: m for m in out["marks"]}
    assert marks["c1"]["mark"] == "present"
    assert marks["c1"]["quote"] in INPUT["transcript"][0]["text"]
    assert marks["c2"]["mark"] == "absent" and marks["c2"]["quote"] is None
    assert out["must_not_hits"][0]["id"] == "m2"
    assert "layer 2" in out["must_not_hits"][0]["quote"]
    assert out["grader_confidence"] == "low"
    assert offline_complete("same " + json.dumps(INPUT)) == offline_complete(
        "same " + json.dumps(INPUT)
    )


def test_offline_tolerates_bad_input():
    assert "error" in json.loads(offline_complete("not json at all"))


def _set_grader(workspace, provider: str, model: str = "m"):
    cfg = yaml.safe_load(workspace.config_models.read_text(encoding="utf-8"))
    cfg["roles"]["grader"] = {"provider": provider, "model": model, "samples": 1}
    workspace.config_models.write_text(yaml.safe_dump(cfg), encoding="utf-8")


def test_missing_key_and_placeholder_model_are_plain_errors(workspace, monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    _set_grader(workspace, "gemini", "FILL_IN_EXACT_MODEL_ID")
    with pytest.raises(ProviderError) as e:
        build_provider(workspace, "grader")
    assert "not filled in" in str(e.value)
    _set_grader(workspace, "gemini", "gemini-x")
    with pytest.raises(ProviderError) as e:
        build_provider(workspace, "grader")
    assert "GEMINI_API_KEY is not set" in str(e.value) and ".env" in str(e.value)
    monkeypatch.setenv("GEMINI_API_KEY", "k")
    p = build_provider(workspace, "grader")
    assert p.type == "gemini" and p.key == "k" and p.label == "gemini:gemini-x"


def test_claude_cli_role_without_the_program_fails_plainly(workspace):
    p = build_provider(workspace, "tutor")  # claude-code, and the test workspace finds no claude
    assert p.type == "claude-cli" and p.family == "anthropic" and not p.local
    with pytest.raises(ProviderError) as e:
        p.complete("s", "u")
    assert "not found" in str(e.value)


class FakeReply:
    def __init__(self, status: int, data=None, text: str = ""):
        self.status_code = status
        self._data = data
        self.text = text or json.dumps(data)

    def json(self):
        if self._data is None:
            raise ValueError("no json")
        return self._data


def test_gemini_openai_anthropic_request_shapes(monkeypatch):
    calls = []

    def fake_post(url, headers=None, json=None, timeout=None):
        calls.append((url, headers, json))
        if "generateContent" in url:
            return FakeReply(
                200, {"candidates": [{"content": {"parts": [{"text": '{"marks": []}'}]}}]}
            )
        if "messages" in url:
            return FakeReply(200, {"content": [{"type": "text", "text": '{"marks": [1]}'}]})
        return FakeReply(200, {"choices": [{"message": {"content": '{"marks": [2]}'}}]})

    monkeypatch.setattr(providers.httpx, "post", fake_post)
    g = Provider("grader", "gemini", "gemini", "gem-1", "google", None, "GEMINI_API_KEY", "secret")
    assert g.complete("sys", "usr", 0.1) == '{"marks": []}'
    url, headers, body = calls[-1]
    assert "gem-1:generateContent" in url and "secret" not in url
    assert headers["x-goog-api-key"] == "secret"
    assert body["generationConfig"]["responseMimeType"] == "application/json"
    assert body["system_instruction"]["parts"][0]["text"] == "sys"

    a = Provider(
        "grader",
        "anthropic",
        "anthropic",
        "claude-x",
        "anthropic",
        None,
        "COACH_ANTHROPIC_API_KEY",
        "k2",
    )
    assert a.complete("sys", "usr") == '{"marks": [1]}'
    url, headers, body = calls[-1]
    assert url.endswith("/v1/messages") and headers["x-api-key"] == "k2" and body["system"] == "sys"

    o = Provider("grader", "openai", "openai", "gpt-x", "openai", None, "OPENAI_API_KEY", "k3")
    assert o.complete("sys", "usr") == '{"marks": [2]}'
    url, headers, body = calls[-1]
    assert url.endswith("/chat/completions") and headers["Authorization"] == "Bearer k3"
    assert body["response_format"] == {"type": "json_object"}

    c = Provider(
        "grader",
        "ollama",
        "openai-compatible",
        "qwen3:8b",
        "qwen",
        "http://localhost:11434/v1",
        None,
        None,
    )
    assert c.complete("sys", "usr") == '{"marks": [2]}'
    url, headers, body = calls[-1]
    assert url == "http://localhost:11434/v1/chat/completions" and "Authorization" not in headers
    assert "response_format" not in body


def test_http_errors_become_plain_messages(monkeypatch):
    monkeypatch.setattr(providers, "_sleep", lambda seconds: None)
    g = Provider("grader", "gemini", "gemini", "gem-1", "google", None, "GEMINI_API_KEY", "secret")

    monkeypatch.setattr(
        providers.httpx, "post", lambda *a, **k: FakeReply(401, {"error": "bad key"})
    )
    with pytest.raises(ProviderError) as e:
        g.complete("s", "u")
    assert (
        "HTTP 401" in str(e.value)
        and "GEMINI_API_KEY" in str(e.value)
        and "secret" not in str(e.value)
    )

    monkeypatch.setattr(
        providers.httpx, "post", lambda *a, **k: FakeReply(404, {"error": "no model"})
    )
    with pytest.raises(ProviderError) as e:
        g.complete("s", "u")
    assert "Model id" in str(e.value)

    def boom(*a, **k):
        raise httpx.ConnectError("refused")

    monkeypatch.setattr(providers.httpx, "post", boom)
    with pytest.raises(ProviderError) as e:
        g.complete("s", "u")
    assert "cannot connect" in str(e.value)

    monkeypatch.setattr(providers.httpx, "post", lambda *a, **k: FakeReply(200, {"weird": True}))
    with pytest.raises(ProviderError) as e:
        g.complete("s", "u")
    assert "unexpected reply shape" in str(e.value)


def test_ollama_native_shape_context_and_cut_prompt(monkeypatch):
    """The ollama type asks for its context window and JSON mode on /api/chat, refuses a prompt
    that cannot fit, and says so when Ollama reports it read a cut prompt."""
    calls = []
    read = {"n": 900}

    def fake_post(url, headers=None, json=None, timeout=None):
        calls.append((url, json))
        return FakeReply(200, {"message": {"content": '{"ok": 1}'}, "prompt_eval_count": read["n"]})

    monkeypatch.setattr(providers.httpx, "post", fake_post)
    o = Provider(
        "tutor", "ollama", "ollama", "llama3.1:8b", "meta", "http://localhost:11434", None, None
    )
    assert o.complete("sys", "usr", 0.3) == '{"ok": 1}'
    url, body = calls[-1]
    assert url == "http://localhost:11434/api/chat" and body["format"] == "json"
    assert body["options"] == {"num_ctx": providers.OLLAMA_CONTEXT, "temperature": 0.3}
    assert body["stream"] is False
    with pytest.raises(ProviderError, match="context_length"):
        o.complete("x" * 40000, "usr")
    read["n"] = providers.OLLAMA_CONTEXT
    with pytest.raises(ProviderError, match="cut the prompt"):
        o.complete("sys", "usr")
    big = Provider("tutor", "ollama", "ollama", "m", "meta", None, None, None, context_length=32768)
    read["n"] = 10
    assert big.complete("x" * 40000, "usr") == '{"ok": 1}'
    assert calls[-1][1]["options"]["num_ctx"] == 32768


def test_a_dropped_connection_or_a_5xx_is_retried_but_a_timeout_is_not(monkeypatch):
    monkeypatch.setattr(providers, "_sleep", lambda seconds: None)
    calls = {"n": 0}

    def flaky(url, headers=None, json=None, timeout=None):
        calls["n"] += 1
        if calls["n"] == 1:
            raise httpx.ReadError("connection forcibly closed")
        if calls["n"] == 2:
            return FakeReply(500, {"error": "tokenize: wsarecv: forcibly closed"})
        return FakeReply(200, {"message": {"content": '{"ok": 1}'}, "prompt_eval_count": 5})

    monkeypatch.setattr(providers.httpx, "post", flaky)
    o = Provider("tutor", "ollama", "ollama", "m", "meta", None, None, None)
    assert o.complete("sys", "usr") == '{"ok": 1}' and calls["n"] == 3

    calls["n"] = 0

    def always_500(url, headers=None, json=None, timeout=None):
        calls["n"] += 1
        return FakeReply(503, {"error": "overloaded"})

    monkeypatch.setattr(providers.httpx, "post", always_500)
    with pytest.raises(ProviderError, match="HTTP 503"):
        o.complete("sys", "usr")
    assert calls["n"] == providers.RETRIES

    calls["n"] = 0

    def reset(url, headers=None, json=None, timeout=None):
        calls["n"] += 1
        raise httpx.RemoteProtocolError("peer closed")

    monkeypatch.setattr(providers.httpx, "post", reset)
    with pytest.raises(ProviderError, match="lost the connection"):
        o.complete("sys", "usr")
    assert calls["n"] == providers.RETRIES

    calls["n"] = 0

    def slow(url, headers=None, json=None, timeout=None):
        calls["n"] += 1
        raise httpx.ReadTimeout("too slow")

    monkeypatch.setattr(providers.httpx, "post", slow)
    with pytest.raises(ProviderError, match="no answer within"):
        o.complete("sys", "usr")
    assert calls["n"] == 1
