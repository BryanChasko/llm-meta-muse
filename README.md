# meta muse

Index and procedures for the Meta Muse models we use: Glimmer, Ember, Spark and Wonder.

## models

| model                  | what we use it for                                             | status                                                    | where                                                                         |
| ---------------------- | -------------------------------------------------------------- | --------------------------------------------------------- | ----------------------------------------------------------------------------- |
| Muse Ember 1.0 and 1.1 | high-volume, repeated work: triage, captions, scoring, judging | procedure written: [docs/ember-api.md](docs/ember-api.md) | [muse-ember-buddy-loop](https://github.com/chasko-labs/muse-ember-buddy-loop) |
| Muse Glimmer           | open model runs on our own hardware                            | repo docs only                                            | [muse-glimmer-open](https://github.com/BryanChasko/muse-glimmer-open)         |
| Muse Spark             | open model, self-host shapes                                   | repo docs only                                            | [muse-spark-open](https://github.com/BryanChasko/muse-spark-open)             |
| Muse Wonder            | planning model for multi-agent runs                            | no repo yet                                               | not started                                                                   |

## public repos

- [muse-ember-buddy-loop](https://github.com/chasko-labs/muse-ember-buddy-loop): ember pipeline that trains a LoRA on one cat. the public mirror of the private ember source.
- [muse-glimmer-open](https://github.com/BryanChasko/muse-glimmer-open): glimmer lab, serving client and field notes.
- [muse-spark-open](https://github.com/BryanChasko/muse-spark-open): spark lab, endpoint probe and self-host projections.
- [ergo](https://github.com/BryanChasko/ergo): cost and agent-loop study. the model for this index.
- [meta-model-cookbook](https://github.com/meta-models/meta-model-cookbook) (Meta, external): the recipes. `08_muse_ember/` holds the three ember recipes.

## private, not linked

- `heraldstack-firecracker` (muse-code folder): Muse Code ingest notes from the vendor docs.
- `muse-code-pro` and `muse-code` under the local heraldstack folder: local work, no remote found.

## ember procedures

- [docs/ember-api.md](docs/ember-api.md): call the Muse Ember API from a script, with the settings the cookbook uses and what our runs taught us.

## public site

The bryanchasko.com/meta-muse page is not built yet. The bryanchasko.com/ergo page is the model.

## checks

- `python3 scripts/check_links.py`: fetches every http(s) link in README.md, STATUS.md and docs/. Exits 1 on any non-200.
