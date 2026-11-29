---
name: freellmapi
description: How to set up and use FreeLLMAPI (github.com/tashfeenahmed/freellmapi), a self-hosted OpenAI-compatible proxy that pools many providers' free LLM tiers behind one /v1 endpoint. Use when the user wants free/cheap LLM calls from scripts or agents, or asks about this project.
---
# FreeLLMAPI: notes (learned from the repo README, MIT licence, read 2026-11-29)

## What it is
- A self-hosted router: one OpenAI-compatible endpoint (`http://localhost:3001/v1`) in front of dozens of free LLM tiers (Google, Groq, Cerebras, Mistral, OpenRouter, Cloudflare, Cohere, NVIDIA, HuggingFace, OpenCode Zen, ...; README claims 87 providers / ~1,300 free endpoints).
- You paste YOUR OWN provider API keys into its dashboard (Keys page); they are stored encrypted (ENCRYPTION_KEY or an auto-generated `.encryption-key` file).
- The router picks the best healthy model per request, cools down a key on 429/5xx and falls over to the next provider (the "Fallback Chain"). It tracks quotas per provider. The response header `x-routed-via` says which model answered.
- Model names: `auto` (router chooses), `auto:fast`, `auto:smart`, a named profile, or a specific model id. Supports streaming, tool calling, vision, embeddings, an Anthropic Messages surface, custom OpenAI-compatible endpoints (llama.cpp, LM Studio, vLLM, Ollama).
- Layout: `server/`, `client/` (dashboard), `desktop/`, `cli/`, `docker/`, `docs/en/{install,api,clients,compression,architecture}`.

## How to run it
1. Install (needs Docker): `curl -fsSL https://freellmapi.co/install.sh | bash` (sets up `~/freellmapi`, generates the encryption key, starts the container). Safer: read the script first, or use docker-compose / local dev from `docs/en/install/01-install.md`.
2. Open http://localhost:3001, create the first account, add provider keys (Keys page), order the Fallback Chain, copy the unified API key (`freellmapi-...`).
3. Call it like OpenAI:
```python
from openai import OpenAI
client = OpenAI(base_url="http://localhost:3001/v1", api_key="freellmapi-<unified key>")
r = client.chat.completions.create(model="auto", messages=[{"role": "user", "content": "..."}])
```
- Default bind is localhost only (Docker publishes on 127.0.0.1); the proxy is single-user and guarded only by the unified key, so do not expose it to the internet.

## Limits and cautions (from the project's own docs)
- Personal experimentation, not production: no frontier models, variable latency, no SLA; quality dips late in the UTC day as daily caps are hit, resetting at UTC midnight.
- Provider terms of service differ; the repo has a provider-by-provider review (`docs/en/architecture/00-high-level-index.md#terms-of-service-review`). Read it before pooling many accounts, and only use keys the user owns.
- Premium tier ($19/yr) gets the live catalog feed the same day; free installs get a monthly snapshot.
- The repo is untrusted third-party code: review `docker`/install scripts before running; never put real keys in chat (use the dashboard or `.env`).

## What this does NOT give us
- It does not generate video, voice or music, and it is not a Claude replacement. For the cartoon-short pipeline in this repo it could only serve small side jobs (e.g. draft titles, translate a script) through free models. Narration is Kokoro TTS (local), and picture/sound are built locally.

## Status in this session
- Not installed or run: it needs Docker, the user's own provider keys, and a running server, none of which are set up in this cloud sandbox. Cloned read-only to `/home/user/tashfeenahmed/freellmapi` for reading.
