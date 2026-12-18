# STATUS: Low-Energy Productivity CLI

## What was built

A small, local-first Python CLI for ADHD-friendly low-energy productivity. Commands:

- `break-down "Task"` — Split one task into 3 subtasks tagged by energy level (low/medium/high), auto-detected via keyword heuristic or configurable OpenAI-compatible endpoint (`--endpoint`).
- `done <id>` — Mark a task done (partial ID matching supported).
- `timer start [minutes]` — Body-double countdown timer (default 25 min) with live display.
- `schedule` — List pending tasks sorted low-energy-first.
- `progress` — Show done/pending counts and task details.

Data stored locally in `~/.low_energy_productivity/tasks.json` and `~/.low_energy_productivity/progress.log`. No API keys required; OpenAI-compatible endpoint integration is optional.

## How to run it

```bash
# Install from the current directory
pip install -e .

# Break down a task into 3 energy-level steps
low-energy-productivity-cli break-down "Write chapter 1"

# Mark a subtask done (use first 8 chars of its ID)
low-energy-productivity-cli done abc12345

# Start a body-double timer
low-energy-productivity-cli timer start 25

# Show pending tasks sorted by energy level
low-energy-productivity-cli schedule

# Check progress
low-energy-productivity-cli progress
```

## Verification results

- **12 pytest tests pass**: `test_suggest_energy_low`, `test_suggest_energy_high`, `test_suggest_energy_medium`, `test_load_and_save_tasks`, `test_append_progress`, `test_break_down_creates_three_subtasks`, `test_break_down_with_energy_arg_prioritizes`, `test_done_marks_task_done`, `test_done_ambiguous_id_fails`, `test_done_nonexistent_id_fails`, `test_schedule_shows_pending_only`, `test_progress_shows_done_and_pending`
- CLI builds and runs successfully with `pip install -e .`
- All manual end-to-end flows verified: break-down → done → schedule → progress
- MIT LICENSE present with exact copyright: `Copyright (c) 2026 Asdale Dynamics, LLC`
- README.md has Usage section with copy-paste commands, Asdale Dynamics credit
- No stubs, TODOs, or placeholder content in code
- No API keys required; optional OpenAI-compatible endpoint only

## Known gaps

- Timer is interactive only (Ctrl+C to stop); no non-interactive mode
- No task deletion or editing commands yet
- Energy-level heuristic is simple keyword matching; could be expanded
- OpenAI endpoint integration untested against a live server
- Task IDs are UUIDs; users must copy/paste first 8 chars for `done`

## Who this is for

ADHD adults who struggle with standard productivity tools. Today they cope with anxiety, nagging partners or spouses, or abandoned productivity apps; paper to-do lists pile up guilt, and complex apps like Todoist or Notion demand energy they do not have.

Built by **Asdale Dynamics, LLC** (Dylan Asdale, registered nurse turned AI author, Indiana — formed Oct 2026) — beginner-friendly AI education, books, and practical tools, explained "like a friend would": plain English, step by step, never condescending.

## License

MIT License — Copyright (c) 2026 Asdale Dynamics, LLC
