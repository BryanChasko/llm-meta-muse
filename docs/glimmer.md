# muse glimmer: how to run it

Source: [muse-glimmer-open](https://github.com/BryanChasko/muse-glimmer-open) at commit 09dffc6, read 2026-12-13. Each claim links to the file it comes from. Figures marked "not measured" have no run behind them yet.

## the model

| fact          | value                                                                                          | source                                                                                                                  |
| ------------- | ---------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| name          | Muse Glimmer 30B, open weights                                                                 | [model card](https://huggingface.co/meta-models/Muse-Glimmer-30B), [meta page](https://dev.meta.ai/models/muse-glimmer) |
| license       | Apache 2.0 for all artifacts, including commercial use                                         | [README.md](https://github.com/BryanChasko/muse-glimmer-open/blob/09dffc6/README.md)                                    |
| input         | text in, text out for that lab. The model reads images, but the lab deploys no image projector | [README.md](https://github.com/BryanChasko/muse-glimmer-open/blob/09dffc6/README.md)                                    |
| local weights | 17.3 GB q4_k_m text GGUF                                                                       | [README.md](https://github.com/BryanChasko/muse-glimmer-open/blob/09dffc6/README.md)                                    |

## serving

- The lab runs the model on llama.cpp with hipblas, context 4096, in its current supervisor setup. Hosted serving is used where the provider offers it. Source: [README.md](https://github.com/BryanChasko/muse-glimmer-open/blob/09dffc6/README.md).
- The supervisor, GPU lock and idle teardown are not in the public repo. The public repo links to them and records their state in each run. Source: [README.md](https://github.com/BryanChasko/muse-glimmer-open/blob/09dffc6/README.md), section "supervisor boundary".

## running an agent job

Each job gets its own git worktree and repeats three steps. Source: [README.md](https://github.com/BryanChasko/muse-glimmer-open/blob/09dffc6/README.md), section "agent jobs":

1. Send the task, the conversation so far and a tool list through the model API.
2. Receive a tool call: a tool name and its arguments.
3. Run that tool in the worktree and send the output back as the next message.

A job ends when the model calls `finish`, or when it reaches its turn limit. Only the target repo's tests, checks and gate count as a pass.

## the lab's checks

- `bin/check` runs ruff format, ruff check, pytest, the runlog check and shellcheck. It makes no live model calls. Source: [README.md](https://github.com/BryanChasko/muse-glimmer-open/blob/09dffc6/README.md), section "what is here".
- Run logs are in `runs/`, with ledger files `calls.jsonl` and `tasks.jsonl`. Source: the same section.

## limits and open questions

- Open questions the lab has not closed: throughput on one ROCm node, context that holds up over a long agent loop, and cost per finished task compared with hosted models. Source: [README.md](https://github.com/BryanChasko/muse-glimmer-open/blob/09dffc6/README.md), section "the model".
- Cost and GPU memory: not measured. The lab keeps these null until a run records them. Source: [README.md](https://github.com/BryanChasko/muse-glimmer-open/blob/09dffc6/README.md), status line.

## sources

- [muse-glimmer-open README](https://github.com/BryanChasko/muse-glimmer-open/blob/09dffc6/README.md)
- [model card](https://huggingface.co/meta-models/Muse-Glimmer-30B)
- [meta page](https://dev.meta.ai/models/muse-glimmer)
