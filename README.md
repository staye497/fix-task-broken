# fix-task-broken

A repaired Harbor task: `dynamo/log-report`.

The task as delivered was broken in six ways — it failed Harbor's schema and so would
not load, it shipped the reference solution inside the agent image, and its verifier
handed out full marks without the work being done. This repo contains the corrected
task.

## The task

Parse an Apache-style access log (`log-report/environment/access.log`) into a small
JSON summary report at `/app/report.json`:

```json
{"total_requests": 6, "unique_ips": 3, "top_path": "/index.html"}
```

## Defects fixed

| # | Defect | Fix |
|---|---|---|
| 1 | `task.toml`: `artifacts` was the string `"/app/out.json"` — fails Harbor's schema (`Input should be a valid list`), and nothing ever produced `out.json` | `artifacts = ["/app/report.json"]`, a top-level array naming the file the task actually writes |
| 2 | `environment/Dockerfile`: `FROM python:latest` — unpinned, non-reproducible | Pinned `python:3.13-slim` by `@sha256` digest |
| 3 | `environment/solution_hint.py` — the reference solution, `COPY`'d into the agent image at `/app/solution_hint.py` | File deleted, `COPY` line removed |
| 4 | Verifier only asserted `report.json` exists and is non-empty — `echo x > /app/report.json` scored 1.0 | Five assertions on the parsed JSON: object shape, exact key set, and each of the three values |
| 5 | `tests/test.sh` wrote the reward to `/app/reward.txt` (Harbor reads `/logs/verifier/reward.txt`) and never emitted a CTRF report, despite `pytest-json-ctrf` being installed for that purpose | Reward written to `/logs/verifier/reward.txt`; `--ctrf /logs/verifier/ctrf.json` added |
| 6 | `instruction.md` never named the output path, the format, or the field names the verifier demanded — no agent could have known what to produce | Rewritten with an explicit output path, field definitions, and five numbered success criteria |

`allow_internet` was also set to `false`; the task is pure offline text processing.

## Instruction / verifier alignment

`instruction.md` states five numbered success criteria. `tests/test_outputs.py` contains
exactly five tests — one per criterion, each docstring naming the criterion it covers.
No missing checks, no extra ones.

## Calibration

Run from the `log-report/` directory:

```bash
harbor run -p . --agent oracle   # expect reward 1.0
harbor run -p . --agent nop      # expect reward < 1.0
cat /logs/verifier/reward.txt
```

The oracle solution was already correct and is unchanged.
