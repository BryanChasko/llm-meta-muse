# muse ember api procedure

Source: Meta Model Cookbook, `08_muse_ember/` (https://github.com/meta-models/meta-model-cookbook) and the run notes in https://github.com/chasko-labs/muse-ember-buddy-loop (docs/LESSONS.md). Numbers below come from those sources. Where a value is our own measurement, it says so.

## setup

- The Model API is OpenAI-compatible.
- Base URL: `MODEL_API_BASE`, default `https://api.meta.ai/v1`.
- Key: `MODEL_API_KEY`. Muse Code reads `META_API_KEY` or runs `muse login`.
- Model id: `EMBER_MODEL`, for example `muse-ember-1.1` (cookbook default) or `muse-ember-1.0`. Muse Ember 1.1 is the version Meta recommends for new work.
- Store the key in the environment or the secret store. Never in a file in the repo.

## muse ember 1.1 facts (meta model api docs)

Source: [Models](https://dev.meta.ai/docs/models) and the [docs index](https://dev.meta.ai/docs), read 2026-12-13.

- Context window: 1,048,576 tokens. Max output: 524,288 tokens.
- Input: text, image, video, audio, PDF. Output: text.
- Endpoints: Responses (`POST /v1/responses`), Chat Completions and Messages. The request body is the same as Muse Spark, so switching models is a model id change.
- Mode: Standard mode only on Model API.
- Catalog check: `GET /v1/models` lists the models your key can use. Run it once per session to confirm `muse-ember-1.1` is enabled.
- Rate limits: the docs point to a "Pricing and rate limits" page. The URLs we tried returned 404, so no per-minute limit for 1.1 is confirmed from the docs. Until it is, start with 4 workers, back off on 429 with `Retry-After` or a jittered delay, and raise the count only after a documented limit supports it. The 60 requests a minute figure below is our measurement on 1.0, not a documented limit.

Example, the Responses call from the docs (curl, with the key from the environment):

```bash
curl -X POST "https://api.meta.ai/v1/responses" \
  -H "Authorization: Bearer $MODEL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "muse-ember-1.1", "input": "<prompt>"}'
```

## the pattern

1. Sample first. Run about 32 items through the model and read the answers before you fan out.
2. Write one script that sends the work in batches. Use 8 items per request and 512 px images. Use `minimal` reasoning effort for captions and triage. Use `high` or `max` only for judging that decides a result.
3. Fan out with a bounded worker count. Our team limit measured 60 requests a minute, not the 3,000 listed in the docs (our measurement, from `x-ratelimit-remaining-requests`). Eight workers hit 429 responses; retries with backoff cleared them.
4. Put a deterministic gate after every stage. Count the outputs, fail when a row is missing, and log every call with its token counts.

## retries and errors

- 429: wait for `Retry-After` when present. Otherwise back off from 5 s, doubling to 60 s, with jitter. Cap at 8 tries.
- 408 and 409: retry like 429.
- Other 4xx (for example 400): do not retry. A bad request fails the same way every time.
- A failed call is still a row in the trace. A missing trace is a gap, not a pass.

## structured output

- Send `response_format` with a json_schema. Decoding is then constrained, and the reply parses on the first call. Our runs stopped repairing malformed JSON after this change.
- Ask for an exact item count in the schema, for example 8 items for an 8-photo batch, and match replies to inputs by file name, not by position.

## caching

- Put the same reference content first in every request, and set `prompt_cache_key`. In our run, the second call served 429 of 431 input tokens from cache (our measurement).

## muse code runs with subagents

The cookbook runs Muse Code with Muse Ember as the main agent and workers (`08_muse_ember/02_organizing_images_with_subagents/run.sh`). The flags it passes:

- `--model muse-ember-1.1 --reasoning-effort high` for the main agent.
- `--agents` with a generic ember-worker at low effort and a 20-turn limit.
- `agents.execution_capacity=17` for 16 workers and the main agent.
- `run.workflow_trigger_mode="off"`.
- `provider_retry.*` to retry a busy endpoint after 2 to 4 seconds.
- `--parallel-tool-calls` so the main agent can start all workers in one step.
- `--yolo` auto-approves shell commands. Run it only in a folder you can rebuild, and only with a key you can share with the agents.

The cookbook's reference run: 10,000 photos, 1,251 Ember requests, 2.97M input and 0.67M output tokens for the photo work (cookbook figures). Without the three settings (8 photos, 512 px, minimal effort), the same job sent 11,477 requests.

## cost

- Token counts are in the cookbook. Dollar figures depend on plan and credit. Our ember run recorded $0.58 of $10.37 credit for 769 minimal-effort calls (our ledger).

## recipes to copy from

- `01_python_to_rust`: one agent, `max` reasoning effort, builds a lexer and ports 16 lexers.
- `02_organizing_images_with_subagents`: the fan-out pattern above.
- `03_find_the_one_photo`: describe once, then query the whole library in one prompt.
