# STATUS: Low-Energy Productivity CLI

## What was built

A Python CLI tool for ADHD-friendly low-energy productivity, implemented as a small local-first package with the following commands:

- `low-energy-productivity-cli break-down "Task description"` — Break a task into energy-level steps (low/medium/high), auto-detected via keyword heuristic or configurable OpenAI-compatible endpoint.
- `low-energy-productivity-cli timer start [--duration N]` — Body-double timer counting down with live display; default 25 minutes.
- `low-energy-productivity-cli schedule [task ...]` — List existing tasks sorted by energy level (low first).
- `low-energy-productivity-cli progress` — Show progress: number of done/pending tasks and their details.

Configurable OpenAI-compatible endpoint (`--endpoint URL`) can suggest energy levels via `/v1/chat/completions`; falls back to local keyword heuristic when no endpoint is set, or when the endpoint is unavailable.

Data is stored locally in `~/.low_energy_productivity/tasks.json` and `~/.low_energy_productivity/progress.log`. No API keys are required for basic operation.

## How to run it

```bash
# Install from the current directory
pip install -e .

# Break down a task
low-energy-productivity-cli break-down "Write chapter 1"

# Start a body-double timer
low-energy-productivity-cli timer start 25

# Schedule existing tasks
low-energy-productivity-cli schedule

# Check progress
low-energy-productivity-cli progress
```

## Verification results

- All 8 pytest tests pass: `test_suggest_energy_low`, `test_suggest_energy_high`, `test_suggest_energy_medium`, `test_load_and_save_tasks`, `test_append_progress`, `test_break_down_creates_task`, `test_break_down_with_energy_arg`, `test_break_down_uses_local_heuristic_when_no_endpoint`
- CLI builds and runs successfully with `pip install -e .`
- MIT LICENSE file present with exact copyright: `Copyright (c) 2026 Asdale Dynamics, LLC`
- README.md has Usage section with copy-paste commands
- No stubs, TODOs, or placeholder content
- No API keys required; optional OpenAI-compatible endpoint only

## Known gaps

- Timer is interactive (keyboard interrupt to stop); no non-interactive mode yet
- No persistent task status marking (done/in-progress) via CLI yet
- No virtual body-double visualization, only text timer
- OpenAI endpoint integration untested without a running server
- Energy-level heuristic is simple keyword-matching; could be expanded with ML
- No GUI or mobile companion

## Who this is for

ADHD adults who struggle with standard productivity tools. Today they cope with anxiety, nagging partners, or abandoned apps — using paper lists that pile up guilt, or complex apps like Todoist/Notion that demand energy they do not have.

## License

MIT LICENSE — Copyright (c) 2026 Asdale Dynamics, LLC
