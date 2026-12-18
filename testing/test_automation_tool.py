"""Tests for the task CLI and API log workflow."""

import json
from datetime import datetime

import pytest
import requests

from automation_tool import AutomationCLI, TaskManager
from lib import generate_log as generate_log_module


def test_add_and_complete_task_persist_with_feedback(tmp_path, capsys):
    storage = tmp_path / "tasks.json"
    cli = AutomationCLI(storage)

    assert cli.run(["add-task", "Prepare release"]) == 0
    assert "Added task #1" in capsys.readouterr().out
    assert cli.run(["complete-task", "1"]) == 0
    assert "Completed task #1" in capsys.readouterr().out

    saved_tasks = json.loads(storage.read_text(encoding="utf-8"))
    assert saved_tasks == [{"id": 1, "title": "Prepare release", "completed": True}]


def test_complete_unknown_task_returns_failure(tmp_path, capsys):
    cli = AutomationCLI(tmp_path / "tasks.json")

    assert cli.run(["complete-task", "404"]) == 1
    assert "not found" in capsys.readouterr().out


def test_add_task_rejects_empty_title(tmp_path):
    manager = TaskManager(tmp_path / "tasks.json")

    with pytest.raises(ValueError, match="cannot be empty"):
        manager.add_task("  ")


def test_fetch_data_returns_json_object(monkeypatch):
    class FakeResponse:
        status_code = 200

        @staticmethod
        def json():
            return {"id": 1, "title": "A post"}

    monkeypatch.setattr(
        generate_log_module.requests,
        "get",
        lambda *args, **kwargs: FakeResponse(),
    )

    assert generate_log_module.fetch_data("https://example.test") == {
        "id": 1,
        "title": "A post",
    }


def test_fetch_data_raises_for_non_success_status(monkeypatch):
    class FakeResponse:
        status_code = 503

        @staticmethod
        def raise_for_status():
            raise requests.HTTPError("503 Server Error")

    monkeypatch.setattr(
        generate_log_module.requests,
        "get",
        lambda *args, **kwargs: FakeResponse(),
    )

    with pytest.raises(requests.HTTPError, match="503"):
        generate_log_module.fetch_data("https://example.test")


def test_run_automation_writes_dated_api_output(monkeypatch, tmp_path):
    monkeypatch.setattr(
        generate_log_module,
        "fetch_data",
        lambda url: {"id": 1, "title": "Test title", "body": "Test body"},
    )

    result = generate_log_module.run_automation(output_dir=tmp_path)

    expected_name = f"log_{datetime.now().strftime('%Y%m%d')}.txt"
    assert result == str(tmp_path / expected_name)
    content = (tmp_path / expected_name).read_text(encoding="utf-8")
    assert "HTTP status: 200" in content
    assert "Test title" in content