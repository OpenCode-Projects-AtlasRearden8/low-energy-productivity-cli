# Low-Energy Productivity CLI

> *A tiny terminal friend for ADHD brains on low-energy days*

Ever stare at a blank to-do list while your brain refuses to engage? Standard productivity tools assume steady executive function. This doesn't. Built by someone who gets it.

## What this does

**Break tasks into energy-level steps**  
One big task → three tiny steps tagged by energy (low / medium / high). Start with the low-energy one. Momentum builds from there.

**Body-double timer**  
A gentle countdown in your terminal. No browser tabs, no notifications. Just you and the clock.

**Energy-aware schedule**  
Lists your pending tasks sorted by energy level — low first. Work *with* your energy, not against it.

**Progress tracking**  
See what's done, what's waiting. Celebrate the wins, however small.

**Optional AI suggestions**  
Point it at any OpenAI-compatible endpoint (local LLM, proxy, etc.) for energy-level suggestions. No API keys required — works fully offline too.

## Quick start

```bash
# Install
pip install -e .

# Break a task into 3 energy-level steps
low-energy-productivity-cli break-down "Write chapter 1"

# Mark a step done (use the first 8 chars of its ID)
low-energy-productivity-cli done abc12345

# Start a body-double timer (default 25 min)
low-energy-productivity-cli timer start 25

# See your energy-sorted schedule
low-energy-productivity-cli schedule

# Check your progress
low-energy-productivity-cli progress
```

## Example session

```
$ low-energy-productivity-cli break-down "Finish the quarterly report"
Task broken down into 3 energy-level steps:
  [low] Finish the quarterly report — step 1 (low energy)  (ID: a1b2c3d4...)
  [medium] Finish the quarterly report — step 2 (medium energy)  (ID: e5f6g7h8...)
  [high] Finish the quarterly report — step 3 (high energy)  (ID: i9j0k1l2...)
  Energy source: local

$ low-energy-productivity-cli done a1b2c3d4
✓ Marked done: Finish the quarterly report — step 1 (low energy)

$ low-energy-productivity-cli timer start 15
Body-double timer started for 15 minutes...
  remaining: 14:59
```

## Why this exists

Dylan Asdale (registered nurse turned author, founder of **Asdale Dynamics, LLC**) built this for himself and for ADHD adults who've tried Todoist, Notion, paper planners, and the guilt spiral — and found they all demand energy you don't have on bad days.

This tool is:
- **Local-first** — your data stays in `~/.low_energy_productivity/`
- **Tiny** — single file CLI, no bloat
- **Tested** — 12 pytest tests, all passing offline
- **Open** — MIT licensed, no tracking, no accounts

## Commands reference

| Command | What it does |
|---------|--------------|
| `break-down "task"` | Split into 3 subtasks (low/medium/high energy) |
| `done <id>` | Mark a task done (partial ID works) |
| `timer start [min]` | Body-double countdown timer |
| `schedule` | List pending tasks, low energy first |
| `progress` | Show done/pending counts and details |

Optional: `break-down --endpoint http://localhost:1234` to use a local LLM for energy suggestions.

## License

MIT License — **Copyright (c) 2026 Asdale Dynamics, LLC**

Built with care by [Asdale Dynamics, LLC](https://dylanasdale.github.io) — beginner-friendly AI education, books, and practical tools that respect your privacy and your energy.
