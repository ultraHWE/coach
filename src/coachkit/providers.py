"""Model providers for every role that calls a model: the grader adapter and the tutor and prober
of the session runner.

Each provider turns (system instructions, user message, temperature) into the model's text reply,
over plain HTTP or, for `claude-cli`, through the user's own Claude Code login (`claude -p`).
Keys come from the environment variable the config names; they are never logged, never put in a
URL, and never stored in a record. Every failure is a ProviderError with a message
a person can act on: which role, which provider, which variable or endpoint.

The `offline` provider is a deterministic keyword matcher used by the tests and for dry runs
before a real grader is configured. It is not a grade and says so in every sample it returns.
"""

from __future__ import annotations

import json
import os
import re
import time
from dataclasses import dataclass

import httpx
from dotenv import load_dotenv

from .config import load_models
from .paths import Paths

TIMEOUT_SECONDS = 120.0
RETRIES = 5  # tries per model call when the connection drops or the server answers 5xx
RETRY_WAIT = 0.6  # seconds, times the attempt number
_sleep = time.sleep  # patched in tests
OLLAMA_CONTEXT = 8192  # Ollama serves 4096 tokens by default and cuts longer prompts silently
CHARS_PER_TOKEN = 3.2  # conservative, for English and JSON: refuse a prompt that will not fit
ANTHROPIC_VERSION = "2023-06-01"


class ProviderError(Exception):
    """A clear, one-line reason the model could not be called or did not answer."""


@dataclass
class Provider:
    role: str
    name: str
    type: str
    model: str
    family: str
    base_url: str | None
    key_env: str | None
    key: str | None
    timeout: float = TIMEOUT_SECONDS
    context_length: int | None = None  # ollama only: the context window asked for (num_ctx)

    @property
    def label(self) -> str:
        return f"{self.name}:{self.model}"

    def complete(self, system: str, user: str, temperature: float = 0.2) -> str:
        if self.type == "offline":
            return offline_complete(user)
        if self.type == "claude-cli":
            return self._claude_cli(system, user)
        if self.type == "gemini":
            return self._gemini(system, user, temperature)
        if self.type == "anthropic":
            return self._anthropic(system, user, temperature)
        if self.type in ("openai", "openai-compatible"):
            return self._openai(system, user, temperature)
        if self.type == "ollama":
            return self._ollama(system, user, temperature)
        raise ProviderError(f"provider '{self.name}' has unknown type '{self.type}'")

    @property
    def local(self) -> bool:
        """True when the model runs on this PC (nothing leaves the machine)."""
        if self.type in ("ollama", "offline"):
            return True
        url = (self.base_url or "").lower()
        return self.type == "openai-compatible" and ("localhost" in url or "127.0.0.1" in url)

    # --- the wire formats ------------------------------------------------------------

    def _claude_cli(self, system: str, user: str) -> str:
        import tempfile
        from pathlib import Path as _Path

        from .claudecli import ClaudeCliError, run_print

        if not self.base_url:
            raise ProviderError(
                f"role '{self.role}': Claude Code (the claude program) was not found on this PC; "
                "install it or set app.claude_command in config/coach.yaml"
            )
        try:
            return run_print(
                self.base_url,
                user,
                system=system,
                model=self.model,
                cwd=_Path(tempfile.gettempdir()),
                timeout=self.timeout,
            )
        except ClaudeCliError as e:
            raise ProviderError(f"{self.label}: {e}") from e

    def _post(self, url: str, headers: dict, body: dict) -> dict:
        """One model call. A dropped connection or a server-side 5xx is retried (a model call has
        no side effect, and a local runtime's internal hiccup clears on the next try); a timeout,
        a refused key or a bad model id is not."""
        where = url.split("?")[0]
        for attempt in range(1, RETRIES + 1):
            try:
                reply = httpx.post(url, headers=headers, json=body, timeout=self.timeout)
            except httpx.TimeoutException as e:
                raise ProviderError(
                    f"{self.label}: no answer within {self.timeout:.0f}s ({e})"
                ) from e
            except httpx.TransportError as e:  # refused, reset, protocol error
                if attempt < RETRIES:
                    _sleep(RETRY_WAIT * attempt)
                    continue
                kind = (
                    "cannot connect to"
                    if isinstance(e, httpx.ConnectError)
                    else "lost the connection to"
                )
                raise ProviderError(
                    f"{self.label}: {kind} {where} after {RETRIES} tries ({e}). "
                    "Is the endpoint running, and is this PC online?"
                ) from e
            if reply.status_code >= 500 and attempt < RETRIES:
                _sleep(RETRY_WAIT * attempt)
                continue
            break
        if reply.status_code >= 400:
            hint = ""
            if reply.status_code in (401, 403):
                hint = f" The key in {self.key_env} was rejected; check it in .env."
            elif reply.status_code == 404:
                hint = f" Model id '{self.model}' may be wrong; copy it from the provider's list."
            elif reply.status_code == 429:
                hint = " Rate limit or quota; wait and retry."
            raise ProviderError(
                f"{self.label}: HTTP {reply.status_code} from {url.split('?')[0]}.{hint} "
                f"Reply: {reply.text[:300]}"
            )
        try:
            return reply.json()
        except ValueError as e:
            raise ProviderError(f"{self.label}: reply was not JSON ({e})") from e

    def _gemini(self, system: str, user: str, temperature: float) -> str:
        url = (
            f"{self.base_url or 'https://generativelanguage.googleapis.com/v1beta'}"
            f"/models/{self.model}:generateContent"
        )
        body = {
            "system_instruction": {"parts": [{"text": system}]},
            "contents": [{"role": "user", "parts": [{"text": user}]}],
            "generationConfig": {
                "temperature": temperature,
                "responseMimeType": "application/json",
            },
        }
        data = self._post(
            url, {"x-goog-api-key": self.key or "", "Content-Type": "application/json"}, body
        )
        try:
            return "".join(p.get("text", "") for p in data["candidates"][0]["content"]["parts"])
        except (KeyError, IndexError, TypeError) as e:
            raise ProviderError(
                f"{self.label}: unexpected reply shape ({e}): {str(data)[:300]}"
            ) from e

    def _anthropic(self, system: str, user: str, temperature: float) -> str:
        url = f"{self.base_url or 'https://api.anthropic.com'}/v1/messages"
        body = {
            "model": self.model,
            "max_tokens": 4096,
            "temperature": temperature,
            "system": system,
            "messages": [{"role": "user", "content": user}],
        }
        headers = {
            "x-api-key": self.key or "",
            "anthropic-version": ANTHROPIC_VERSION,
            "Content-Type": "application/json",
        }
        data = self._post(url, headers, body)
        try:
            return "".join(block.get("text", "") for block in data["content"])
        except (KeyError, TypeError) as e:
            raise ProviderError(
                f"{self.label}: unexpected reply shape ({e}): {str(data)[:300]}"
            ) from e

    def _openai(self, system: str, user: str, temperature: float) -> str:
        url = f"{self.base_url or 'https://api.openai.com/v1'}/chat/completions"
        body: dict = {
            "model": self.model,
            "temperature": temperature,
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
        }
        if self.type == "openai":
            body["response_format"] = {"type": "json_object"}
        headers = {"Content-Type": "application/json"}
        if self.key:
            headers["Authorization"] = f"Bearer {self.key}"
        data = self._post(url, headers, body)
        try:
            return data["choices"][0]["message"]["content"] or ""
        except (KeyError, IndexError, TypeError) as e:
            raise ProviderError(
                f"{self.label}: unexpected reply shape ({e}): {str(data)[:300]}"
            ) from e

    def _ollama(self, system: str, user: str, temperature: float) -> str:
        """Ollama's own chat endpoint: unlike its OpenAI-compatible one, it takes the context
        window (num_ctx) and JSON mode, and reports how many prompt tokens it read."""
        ctx = self.context_length or OLLAMA_CONTEXT
        estimate = int((len(system) + len(user)) / CHARS_PER_TOKEN)
        if estimate > ctx - 512:
            raise ProviderError(
                f"{self.label}: the prompt is about {estimate} tokens and the context is {ctx}; "
                "raise context_length for this provider in config/models.yaml."
            )
        url = f"{self.base_url or 'http://localhost:11434'}/api/chat"
        body = {
            "model": self.model,
            "stream": False,
            "format": "json",
            "options": {"num_ctx": ctx, "temperature": temperature},
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
        }
        data = self._post(url, {"Content-Type": "application/json"}, body)
        read = data.get("prompt_eval_count") if isinstance(data, dict) else None
        if isinstance(read, int) and read >= ctx - 8:
            raise ProviderError(
                f"{self.label}: Ollama cut the prompt to {read} tokens (context {ctx}); "
                "raise context_length for this provider in config/models.yaml."
            )
        try:
            return data["message"]["content"] or ""
        except (KeyError, TypeError) as e:
            raise ProviderError(
                f"{self.label}: unexpected reply shape ({e}): {str(data)[:300]}"
            ) from e


def build_provider(paths: Paths, role: str = "grader") -> Provider:
    """The provider for a role, from config/models.yaml and .env. Raises ProviderError with a
    plain reason when the role, provider, model or key is missing."""
    load_dotenv(paths.dotenv)
    try:
        cfg = load_models(paths)
    except FileNotFoundError as e:
        raise ProviderError(f"config file is missing: {e.filename}") from e
    roles = cfg.get("roles") or {}
    role_cfg = roles.get(role)
    if not role_cfg:
        raise ProviderError(f"role '{role}' is not in config/models.yaml")
    pname = str(role_cfg.get("provider") or "")
    provider = (cfg.get("providers") or {}).get(pname)
    if not provider:
        raise ProviderError(f"role '{role}' names unknown provider '{pname}' (config/models.yaml)")
    model = str(role_cfg.get("model") or "")
    if not model or model == "FILL_IN_EXACT_MODEL_ID":
        raise ProviderError(
            f"role '{role}': model id is not filled in (config/models.yaml -> roles.{role}.model)"
        )
    ptype = str(provider.get("type") or "")
    key_env = provider.get("api_key_env")
    key_env = None if key_env in (None, "", "null") else str(key_env)
    key = os.environ.get(key_env) if key_env else None
    if key_env and not key and ptype not in ("claude-cli", "offline"):
        raise ProviderError(
            f"role '{role}': environment variable {key_env} is not set. "
            "Put the key in .env (see .env.example) and run coach check-config."
        )
    family = str(role_cfg.get("family") or provider.get("family") or "")
    if not family and "/" in model:
        family = model.split("/", 1)[0].lower()
    return Provider(
        role=role,
        name=pname,
        type=ptype,
        model=model,
        family=family or pname,
        base_url=_claude_exe(paths) if ptype == "claude-cli" else _base_url(provider),
        key_env=key_env,
        key=key,
        timeout=float(
            provider.get("timeout_seconds") or role_cfg.get("timeout_seconds") or TIMEOUT_SECONDS
        ),
        context_length=int(role_cfg.get("context_length") or provider.get("context_length") or 0)
        or None,
    )


def _base_url(provider: dict) -> str | None:
    return str(provider["base_url"]).rstrip("/") if provider.get("base_url") else None


def _claude_exe(paths: Paths) -> str | None:
    """For claude-cli the "endpoint" is the claude program itself."""
    from .claudecli import find_claude
    from .config import load_coach

    try:
        settings = load_coach(paths)
    except Exception:  # noqa: BLE001 - an unreadable coach.yaml only means no configured path
        settings = {}
    return find_claude(settings)


# --- the offline keyword matcher ----------------------------------------------------------------

STOPWORDS = set(
    "the a an and or of to in on for with that this it its is are be as by at from not no into "
    "than then which who what when where how why their there these those each one two may can "
    "says states explains gives lists names claims uses used also only does do did has have had "
    "between over under across about after before through without within both same other "
    "such".split()
)
_WORD = re.compile(r"[a-z0-9][a-z0-9'-]*")


def _words(text: str) -> list[str]:
    return [w for w in _WORD.findall(text.lower()) if len(w) > 2 and w not in STOPWORDS]


def _stem(w: str) -> str:
    for suffix in ("ing", "ies", "es", "ed", "s"):
        if len(w) > len(suffix) + 3 and w.endswith(suffix):
            return w[: -len(suffix)]
    return w


def _sentences(text: str) -> list[str]:
    parts = re.split(r"(?<=[.!?])\s+|\n+", text.strip())
    return [p.strip() for p in parts if p.strip()]


def _coverage(criterion_text: str, sentence: str) -> float:
    wanted = {_stem(w) for w in _words(criterion_text)}
    if not wanted:
        return 0.0
    have = {_stem(w) for w in _words(sentence)}
    return len(wanted & have) / len(wanted)


def offline_complete(user: str) -> str:
    """Grade by keyword coverage. Present at >= 0.6 coverage of a criterion's content words in
    one learner sentence (or across the whole answer at >= 0.75), partial at >= 0.35, else absent.
    A must_not criterion is a hit when one sentence covers >= 0.7 of its words. Quotes are the
    best-matching learner sentence, verbatim. Confidence is always low: this is not a grade."""
    try:
        payload = json.loads(user[user.index("{") : user.rindex("}") + 1])
    except (ValueError, json.JSONDecodeError):
        return json.dumps({"error": "offline grader: input was not JSON"})
    learner = [
        t.get("text", "") for t in payload.get("transcript", []) if t.get("role") == "answer"
    ]
    sentences = [s for t in learner for s in _sentences(t)]
    whole = " ".join(learner)
    marks, hits, gaps = [], [], []
    for c in payload.get("criteria", []):
        best_cov, best_sentence = 0.0, None
        for s in sentences:
            cov = _coverage(c["text"], s)
            if cov > best_cov:
                best_cov, best_sentence = cov, s
        if c.get("must_not"):
            if best_cov >= 0.7 and best_sentence:
                hits.append(
                    {
                        "id": c["id"],
                        "quote": best_sentence,
                        "note": "offline: wording matches the misconception",
                    }
                )
            continue
        overall_cov = _coverage(c["text"], whole)
        if best_cov >= 0.6 or overall_cov >= 0.75:
            mark = "present"
        elif best_cov >= 0.35 or overall_cov >= 0.5:
            mark = "partial"
        else:
            mark = "absent"
        quote = best_sentence if mark != "absent" and best_sentence else None
        marks.append(
            {
                "id": c["id"],
                "mark": mark,
                "quote": quote,
                "note": f"offline keyword coverage {best_cov:.2f}",
            }
        )
        if mark == "absent":
            gaps.append(
                {
                    "criterion": c["id"],
                    "type": "missing_fact",
                    "confident_wrong": False,
                    "note": "offline: key words absent",
                }
            )
    for h in hits:
        gaps.append(
            {
                "criterion": h["id"],
                "type": "flawed_model",
                "confident_wrong": True,
                "note": "offline: misconception stated",
            }
        )
    return json.dumps(
        {
            "marks": marks,
            "must_not_hits": hits,
            "gaps": gaps,
            "unverifiable_claims": [],
            "grader_confidence": "low",
            "grader_confidence_reason": "offline keyword matcher, not a model; "
            "for tests and dry runs only",
        }
    )
