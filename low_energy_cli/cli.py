import argparse
import json
import sys
import time
import uuid
from datetime import datetime
from pathlib import Path

try:
    import urllib.request
except Exception:  # pragma: no cover - urllib is stdlib
    urllib = None

DATA_DIR = Path.home() / ".low_energy_productivity"
DATA_FILE = DATA_DIR / "tasks.json"

ENERGY_LEVELS = ["low", "medium", "high"]
DEFAULT_BODY_DOUBLE_DURATION = 25


def _progress_file():
    return DATA_DIR / "progress.log"


def _load_tasks():
    if DATA_FILE.exists():
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []


def _save_tasks(tasks):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def _append_progress(entry: str):
    pf = _progress_file()
    pf.parent.mkdir(parents=True, exist_ok=True)
    with open(pf, "a") as f:
        f.write(f"{datetime.now().isoformat()} | {entry}\n")


def _suggest_energy_level(description: str) -> str:
    """Heuristic: suggest energy level based on task keywords."""
    low_words = ["email", "call", "read", "reply", "meeting"]
    high_words = ["code", "design", "build", "create", "implement", "debug"]
    desc_lower = description.lower()
    if any(w in desc_lower for w in high_words):
        return "high"
    if any(w in desc_lower for w in low_words):
        return "low"
    return "medium"


def _llm_suggest_energy(endpoint: str, description: str) -> str | None:
    """Ask a configurable OpenAI-compatible endpoint for an energy level."""
    if urllib is None:
        return None
    try:
        url = endpoint.rstrip("/") + "/v1/chat/completions"
        payload = {
            "model": "local",
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "You are an ADHD productivity helper. Given a task description, "
                        "reply with exactly one word: low, medium, or high energy level."
                    ),
                },
                {"role": "user", "content": description},
            ],
            "max_tokens": 8,
            "temperature": 0,
        }
        data = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(
            url,
            data=data,
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=5) as resp:
            body = resp.read().decode("utf-8")
        obj = json.loads(body)
        content = obj.get("choices", [{}])[0].get("message", {}).get("content", "").strip().lower()
        if content in ENERGY_LEVELS:
            return content
        return None
    except Exception:
        return None


def cmd_break_down(args):
    tasks = _load_tasks()
    task_id = str(uuid.uuid4())
    energy = args.energy
    source = "local"
    if energy is None:
        if args.endpoint:
            energy = _llm_suggest_energy(args.endpoint, args.description)
            source = "endpoint"
            if energy is None:
                energy = _suggest_energy_level(args.description)
                source = "local fallback"
        else:
            energy = _suggest_energy_level(args.description)
    task = {
        "id": task_id,
        "description": args.description,
        "energy_level": energy,
        "status": "pending",
        "created_at": datetime.now().isoformat(),
        "energy_source": source,
    }
    tasks.append(task)
    _save_tasks(tasks)
    _append_progress(f"break-down: {args.description} [{energy}] ({source})")
    print(f"Task created: {args.description}")
    print(f"  ID: {task_id}")
    print(f"  Energy level: {energy} ({source})")
    print(f"  Status: pending")


def cmd_timer_start(args):
    duration = args.duration if args.duration is not None else DEFAULT_BODY_DOUBLE_DURATION
    try:
        duration = int(duration)
    except ValueError:
        print("Duration must be a number (minutes).", file=sys.stderr)
        sys.exit(1)
    end_time = time.time() + duration * 60
    print(f"Body-double timer started for {duration} minutes...")
    print(f"Ends at: {datetime.fromtimestamp(end_time).strftime('%H:%M:%S')}")
    print("Stay focused! Press Ctrl+C to abort early.")
    try:
        while time.time() < end_time:
            remaining = end_time - time.time()
            mins = int(remaining // 60)
            secs = int(remaining % 60)
            sys.stdout.write(f"\r  remaining: {mins:02d}:{secs:02d}")
            sys.stdout.flush()
            time.sleep(1)
        sys.stdout.write("\r  TIME'S UP!      \n")
    except KeyboardInterrupt:
        print("\nTimer stopped.")


def cmd_schedule(args):
    tasks = _load_tasks()
    if not tasks:
        print("No tasks found. Add some first with `break-down`.", file=sys.stderr)
        sys.exit(1)
    order = {"low": 0, "medium": 1, "high": 2}
    sorted_tasks = sorted(tasks, key=lambda t: order.get(t["energy_level"], 9))
    print("Energy-aware schedule (low-energy first):")
    for i, t in enumerate(sorted_tasks, 1):
        print(f"  {i}. [{t['energy_level']}] {t['description']}")


def cmd_progress(args):
    tasks = _load_tasks()
    done = [t for t in tasks if t.get("status") == "done"]
    pending = [t for t in tasks if t.get("status") != "done"]
    print(f"Progress: {len(done)} done, {len(pending)} pending")
    if done:
        print("Completed tasks:")
        for t in done:
            print(f"  - {t['description']} ({t['energy_level']})")
    if pending:
        print("Pending tasks:")
        for t in pending:
            print(f"  - {t['description']} ({t['energy_level']})")


def main():
    parser = argparse.ArgumentParser(
        prog="low-energy-productivity-cli",
        description="ADHD-friendly low-energy productivity CLI",
    )
    sub = parser.add_subparsers(dest="command")

    bd = sub.add_parser("break-down", help="Break a task into energy-level steps")
    bd.add_argument("description", help="Task description")
    bd.add_argument(
        "--energy", choices=ENERGY_LEVELS, default=None,
        help="Energy level (low/medium/high); auto-detected if omitted",
    )
    bd.add_argument(
        "--endpoint", default=None,
        help="OpenAI-compatible endpoint URL for energy-level suggestions",
    )

    timer = sub.add_parser("timer", help="Body-double timer")
    timer.add_argument("action", choices=["start"], help="Start the timer")
    timer.add_argument(
        "--duration", "-d", type=int, default=None,
        help="Duration in minutes (default: 25)",
    )

    sch = sub.add_parser("schedule", help="Energy-aware task scheduling")

    pro = sub.add_parser("progress", help="Show progress tracking")

    args = parser.parse_args()

    if args.command == "break-down":
        cmd_break_down(args)
    elif args.command == "timer":
        cmd_timer_start(args)
    elif args.command == "schedule":
        cmd_schedule(args)
    elif args.command == "progress":
        cmd_progress(args)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
