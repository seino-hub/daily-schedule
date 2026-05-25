"""Tests for Daily Schedule Manager."""

import pytest
from schedule import DailySchedule


def test_add_task():
    s = DailySchedule()
    s.add_task("09:00", "Standup")
    assert len(s.tasks) == 1
    assert s.tasks[0]["title"] == "Standup"
    assert s.tasks[0]["done"] is False


def test_tasks_sorted_by_time():
    s = DailySchedule()
    s.add_task("14:00", "Afternoon task")
    s.add_task("09:00", "Morning task")
    assert s.tasks[0]["time"] == "09:00"
    assert s.tasks[1]["time"] == "14:00"


def test_complete_task():
    s = DailySchedule()
    s.add_task("09:00", "Standup")
    s.complete_task(0)
    assert s.tasks[0]["done"] is True


def test_complete_task_invalid_index():
    s = DailySchedule()
    s.add_task("09:00", "Standup")
    # Should not raise an error
    s.complete_task(99)
    assert s.tasks[0]["done"] is False
