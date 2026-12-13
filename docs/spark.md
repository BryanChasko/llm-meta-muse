# muse spark: what is known and what is not

Source: [muse-spark-open](https://github.com/BryanChasko/muse-spark-open) at commit f7715de, read 2026-12-13. Each claim links to the file it comes from. Spark has no measured run yet, so every cost and speed figure below is a projection or unknown.

## status

- The lab is a scaffold with no measured runs. Every number in its README is an estimate until a run says otherwise. Source: [README.md](https://github.com/BryanChasko/muse-spark-open/blob/f7715de/README.md), status line.
- The lab projects spark open. It does not run it. The cheapest EC2 shape that fits the NVFP4 floor is priced at USD 63.296 per hour before storage and transfer. No instance is running. Source: [README.md](https://github.com/BryanChasko/muse-spark-open/blob/f7715de/README.md), decision paragraph, and [cost projections](https://github.com/BryanChasko/muse-spark-open/blob/f7715de/docs/cost-and-usage-projections.md).
- Hosted partner APIs are out of scope for the lab. Source: the same decision paragraph.

## the model

| fact       | value                                                                                                                    | source                                                                                            |
| ---------- | ------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------- |
| name       | Muse Spark Open, 816B open weights                                                                                       | [README.md](https://github.com/BryanChasko/muse-spark-open/blob/f7715de/README.md), model section |
| parameters | 816B total, per the open-weights listing. Active parameters per token are not measured                                   | same section                                                                                      |
| input      | text in, text out for the lab. Multimodal behavior is left to Ember                                                      | same section                                                                                      |
| serving    | self-host with vLLM or SGLang is priced as a projection only                                                             | same section                                                                                      |
| license    | Muse model license. Commercial use above USD 20M in 12 months needs a separate agreement. Read the model card before use | same section                                                                                      |

The README says spark is listed on Meta's open-weight models page alongside Glimmer 30B. It does not link that page, so this doc does not cite one.

## open questions

These stay open until a run is funded on purpose. None is funded today. Source: [README.md](https://github.com/BryanChasko/muse-spark-open/blob/f7715de/README.md), model section.

- active parameters per token
- context length over a long agent loop
- throughput on one node
- cost per finished task

## agent jobs

The lab uses the same job loop as the glimmer lab: a git worktree per job, a tool call from the model, the tool run in the worktree, and the output sent back. A job ends on `finish` or at its turn limit. Only the target repo's tests, checks and gate count as a pass. Source: [README.md](https://github.com/BryanChasko/muse-spark-open/blob/f7715de/README.md), agent jobs section.

## sources

- [muse-spark-open README](https://github.com/BryanChasko/muse-spark-open/blob/f7715de/README.md)
- [muse-spark-open cost projections](https://github.com/BryanChasko/muse-spark-open/blob/f7715de/docs/cost-and-usage-projections.md)
