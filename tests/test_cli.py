import json
import os
import tempfile
from pathlib import Path

import pytest

from low_energy_cli.cli import _append_progress, _load_tasks, _save_tasks, _suggest_energy_level


def test_suggest_energy_low():
    assert _suggest_energy_level("send an email") == "low"
    assert _suggest_energy_level("call doctor") == "low"


def test_suggest_energy_high():
    assert _suggest_energy_level("debug this code") == "high"
    assert _suggest_energy_level("design a system") == "high"


def test_suggest_energy_medium():
    assert _suggest_energy_level("write a chapter") == "medium"
    assert _suggest_energy_level("research something") == "medium"


def test_load_and_save_tasks(tmp_path):
    import low_energy_cli.cli as cli_mod
    cli_mod.DATA_FILE = tmp_path / "tasks.json"

    tasks = _load_tasks()
    assert tasks == []

    # Simulate save/load via the functions
    _save_tasks([{"id": "1", "description": "Test task", "energy_level": "low", "status": "pending"}])
    loaded = _load_tasks()
    assert len(loaded) == 1
    assert loaded[0]["description"] == "Test task"
    assert loaded[0]["energy_level"] == "low"


def test_append_progress(tmp_path):
    import low_energy_cli.cli as cli_mod
    cli_mod.DATA_DIR = tmp_path / "prod"

    _append_progress("test progress entry")
    progress_file = cli_mod.DATA_DIR / "progress.log"
    assert progress_file.exists()
    content = progress_file.read_text()
    assert "test progress entry" in content


def test_break_down_creates_task(tmp_path, monkeypatch):
    import low_energy_cli.cli as cli_mod
    cli_mod.DATA_FILE = tmp_path / "tasks.json"

    # Clear any existing tasks
    if cli_mod.DATA_FILE.exists():
        cli_mod.DATA_FILE.unlink()

    from low_energy_cli.cli import main as cli_main
    # Call with args simulating: low-energy-productivity-cli break-down "Write chapter 1"
    import sys
    monkeypatch.setattr(sys, "argv", ["cli", "break-down", "Write chapter 1"])
    cli_main()

    tasks = _load_tasks()
    assert len(tasks) == 1
    assert tasks[0]["description"] == "Write chapter 1"
    assert tasks[0]["energy_level"] in ["low", "medium", "high"]
    assert tasks[0]["status"] == "pending"


def test_break_down_with_energy_arg(tmp_path, monkeypatch):
    import low_energy_cli.cli as cli_mod
    cli_mod.DATA_FILE = tmp_path / "tasks.json"

    if cli_mod.DATA_FILE.exists():
        cli_mod.DATA_FILE.unlink()

    import sys
    monkeypatch.setattr(sys, "argv", ["cli", "break-down", "Write chapter 1", "--energy", "high"])
    from low_energy_cli.cli import main as cli_main
    cli_main()

    tasks = _load_tasks()
    assert tasks[0]["energy_level"] == "high"


def test_break_down_uses_local_heuristic_when_no_endpoint(tmp_path, monkeypatch):
    import low_energy_cli.cli as cli_mod
    cli_mod.DATA_FILE = tmp_path / "tasks.json"

    if cli_mod.DATA_FILE.exists():
        cli_mod.DATA_FILE.unlink()

    import sys
    monkeypatch.setattr(sys, "argv", ["cli", "break-down", "Write chapter 1"])
    from low_energy_cli.cli import main as cli_main
    cli_main()

    tasks = _load_tasks()
    assert tasks[0]["energy_source"] == "local"

