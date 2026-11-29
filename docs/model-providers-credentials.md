# Model Providers & Credentials

October 11, 2026 · Vig · Companion to `brief.md`

How the Coach gets its model credentials: every role names a provider and model in one config file, keys live only in environment variables, and local models need an endpoint but no key.

## Rules

Keys live only in environment variables, never in a file that goes into git.

- **Config names the variable, not the key.** `config/models.yaml` says which environment variable holds a provider's key (e.g. `ANTHROPIC_API_KEY`); it never contains the key itself.
- **One local `.env` file** in the workspace holds the keys and is listed in `.gitignore`. Commit a `.env.example` with the variable names and empty values instead.
- **Optional:** read keys from the operating system's credential store (via the Python `keyring` package) instead of `.env`.
- **Local models need no key**, only an endpoint URL on `localhost`.
- **Never log keys.** Records store provider, model and version, never credentials. The app never reads `.env`.
- **Startup check.** A script lists each role, its provider, and whether its key variable is set (yes/no, never the value). A role with a missing key fails clearly before the session starts.
- **Separate keys per project** where the provider allows it, with a spending limit set in the provider's console.

## How the config references credentials

Each provider is declared once with its type, endpoint and key variable. Each role then points at a provider and an exact model. Swapping a model or provider is an edit to the `roles` block only.

```yaml
# config/models.yaml  (committed to git: no secrets here)
providers:
  anthropic:
    type: anthropic
    api_key_env: COACH_ANTHROPIC_API_KEY   # see "Claude Code as the runner"
  openai:
    type: openai
    api_key_env: OPENAI_API_KEY
  gemini:
    type: gemini
    api_key_env: GEMINI_API_KEY
  openrouter:
    type: openai-compatible
    base_url: https://openrouter.ai/api/v1
    api_key_env: OPENROUTER_API_KEY
  ollama:
    type: ollama                         # Ollama's own API: context window and JSON mode
    base_url: http://localhost:11434
    api_key_env: null                    # local: no key
    context_length: 8192                 # Ollama's default is 4096 and it cuts longer prompts silently

roles:
  tutor:      { provider: ollama,    model: "<local model tag>" }
  prober:     { provider: ollama,    model: "<local model tag>" }
  grader:     { provider: anthropic, model: "<exact model ID>" }
  researcher: { provider: anthropic, model: "<exact model ID>" }
```

```bash
# .env.example  (committed; copy to .env, which is gitignored, and fill in)
COACH_ANTHROPIC_API_KEY=
OPENAI_API_KEY=
GEMINI_API_KEY=
OPENROUTER_API_KEY=
```

The adapter loads `.env` itself (e.g. with `python-dotenv`) instead of exporting it into the shell. Only providers that a role actually uses need a key.

## Cloud providers

Every cloud provider follows the same pattern: one key, one environment variable, one endpoint. Keys are billed by usage.

| Provider | Key variable | Endpoint | Where to get the key | Notes |
| --- | --- | --- | --- | --- |
| Anthropic (Claude API) | `COACH_ANTHROPIC_API_KEY` for the adapter (the SDK's own default is `ANTHROPIC_API_KEY`) | `https://api.anthropic.com` | Claude Console, API keys page | Billed separately from a Claude Pro or Max subscription |
| OpenAI | `OPENAI_API_KEY` | `https://api.openai.com/v1` | OpenAI platform, API keys page | — |
| Google Gemini | `GEMINI_API_KEY` (the SDK also accepts `GOOGLE_API_KEY`) | Gemini API, via the `google-genai` SDK | [Google AI Studio, API keys page](https://aistudio.google.com/apikey) | Each key belongs to a Google Cloud project; Google is moving from standard to authorization keys ([details](https://ai.google.dev/gemini-api/docs/api-key)) |
| OpenRouter | `OPENROUTER_API_KEY` | `https://openrouter.ai/api/v1` (OpenAI-compatible) | [openrouter.ai/settings/keys](https://openrouter.ai/settings/keys) | One key reaches many vendors; model IDs look like `vendor/model` ([source](https://openrouter.ai/blog/tutorials/any-coding-agent/)) |

Any other OpenAI-compatible provider fits the same `openai-compatible` entry: a base URL plus a key variable.

## Local models

A local runtime needs an endpoint on `localhost` and no real key. All three below speak the OpenAI-compatible API and fit an `openai-compatible` provider entry, but Ollama has its own provider type, `ollama`: its OpenAI-compatible endpoint cannot set the context window, and Ollama serves 4096 tokens by default and cuts a longer prompt without an error, which loses the instructions at the top. The `ollama` type calls `/api/chat` with `num_ctx` from `context_length` (default 8192) and JSON mode, refuses a prompt estimated not to fit, and reports when Ollama says it read a cut prompt.

| Runtime | Default endpoint | Key | Best for |
| --- | --- | --- | --- |
| [Ollama](https://docs.ollama.com/api/anthropic-compatibility) | `http://localhost:11434/v1`; also speaks the Anthropic Messages API from v0.14 | None; a placeholder such as `ollama` is accepted but not checked | Easiest setup; Claude Code can point at it directly |
| llama.cpp server (`llama-server`) | `http://localhost:8080/v1` | None | Lightest on a processor-only machine; runs GGUF model files |
| LM Studio | `http://localhost:1234/v1` | Any non-empty string | Trying models through a GUI |

On my current laptop (AMD Ryzen 7 5700U, 24 GB RAM, no dedicated graphics), local models run on the processor. Use them for light roles, benchmark them as the build brief describes, and keep the grader on a cloud model until a local one matches my own grades.

## Claude Code in the app (`claude-code` provider and research jobs)

Since 0.7.0 the app calls Claude Code headless (`claude -p`) in two places: background research jobs (always), and the tutor and prober when Settings > Models sets them to the `claude-code` provider (type `claude-cli`, model `sonnet`, `opus`, `haiku` or `session`). Both use Claude Code's own login, so they need no key in `.env` and draw on the subscription.

- **Log in once:** `claude auth login` in a terminal (the app shows the full path of the program it found, including the copy bundled with the Claude desktop app). Inbox > Research jobs has a "check the Claude Code login" link that runs `claude auth status`.
- **Restricted runs:** every call is `--restricted` with `--permission-mode dontAsk`: no settings files, file tools confined to this folder, and only the tools named. The tutor gets no tools at all; a research job gets read, search, fetch, writes under `inbox/`, `sources/`, `graph-reviews/` and `concepts/`, and `coach validate`; `.env` is denied.
- **Family:** `claude-code` counts as `anthropic`, so the grader must then be another family (the local `qwen2.5:7b` qualifies).

## Claude Code as an interactive session

Claude Code has its own credentials, separate from the coach's `.env`. Keep them apart so the coach never changes how Claude Code is billed.

- **Subscription vs API key.** Signed in with `/login`, Claude Code uses my Claude subscription. If `ANTHROPIC_API_KEY` is set in its environment, it uses that key instead, even when signed in ([source](https://code.claude.com/docs/en/env-vars)). That is why the coach's own key is named `COACH_ANTHROPIC_API_KEY`.
- **Pointing it at a local model.** In the workspace's `.claude/settings.local.json` (personal, kept out of git), set `ANTHROPIC_BASE_URL` to `http://localhost:11434` and `ANTHROPIC_AUTH_TOKEN` to `ollama`, then start it with `claude --model <local model>` ([Ollama guide](https://docs.ollama.com/api/anthropic-compatibility)).
- **Map Claude Code's model tiers too.** Set `ANTHROPIC_DEFAULT_OPUS_MODEL`, `ANTHROPIC_DEFAULT_SONNET_MODEL` and `ANTHROPIC_DEFAULT_HAIKU_MODEL` to the local model, or background requests still ask for Claude models that the local server does not have.
- **One endpoint per session.** Subagents can take their own model (a `model` field in the agent definition, or `CLAUDE_CODE_SUBAGENT_MODEL`), but all calls go to the same base URL. To mix a local tutor with a cloud grader, run the grader through the coach's provider adapter, or point Claude Code at a gateway such as LiteLLM that routes each model name to its own provider.
- **Slow local models.** On providers other than Anthropic's API, Claude Code aborts a response after 5 minutes of silence; set `API_FORCE_IDLE_TIMEOUT=0` if a processor-only model pauses that long.
- **Expect rough edges.** Some features switch off with a non-Anthropic base URL, and some users report hangs with local backends ([example](https://github.com/anthropics/claude-code/issues/51239)). Test a short session before relying on it.

## Sources

- [Claude Code environment variables](https://code.claude.com/docs/en/env-vars)
- [Claude Code settings files](https://code.claude.com/docs/en/settings)
- [Ollama: Anthropic compatibility](https://docs.ollama.com/api/anthropic-compatibility)
- [Ollama blog: Claude Code with Anthropic API compatibility](https://registry.ollama.ai/blog/claude)
- [Google: Using Gemini API keys](https://ai.google.dev/gemini-api/docs/api-key)
- [OpenRouter: using it with any coding agent](https://openrouter.ai/blog/tutorials/any-coding-agent/)
- [KDnuggets: Pairing Claude Code with local models](https://www.kdnuggets.com/pairing-claude-code-with-local-models)
- [Default local ports for LM Studio and llama.cpp (open-agent-sdk source)](https://docs.rs/crate/open-agent-sdk/0.6.2/source/src/config.rs)
