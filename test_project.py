
import pytest

from project import (
    add_task,
    complete_task,
    delete_task,
    show_statistics
)


def test_add_task():
    tasks = []

    task = add_task(tasks, "Math", "Solve sheet 1", "2027-01-15")

    assert len(tasks) == 1
    assert task["subject"] == "Math"
    assert task["title"] == "Solve sheet 1"
    assert task["completed"] is False


def test_add_task_invalid():
    tasks = []

    with pytest.raises(ValueError):
        add_task(tasks, "", "Solve sheet 1", "2027-01-15")

    with pytest.raises(ValueError):
        add_task(tasks, "Math", "Solve sheet 1", "wrong-date")


def test_complete_task():
    tasks = []

    add_task(tasks, "Physics", "Study chapter 1", "2027-01-20")
    complete_task(tasks, 1)

    assert tasks[0]["completed"] is True


def test_complete_task_invalid():
    tasks = []

    with pytest.raises(ValueError):
        complete_task(tasks, 1)


def test_delete_task():
    tasks = []

    add_task(tasks, "Math", "Solve exercises", "2027-01-15")
    deleted = delete_task(tasks, 1)

    assert deleted["title"] == "Solve exercises"
    assert len(tasks) == 0


def test_statistics():
    tasks = []

    add_task(tasks, "Math", "Task 1", "2027-01-15")
    add_task(tasks, "Physics", "Task 2", "2027-01-20")
    complete_task(tasks, 1)

    stats = show_statistics(tasks)

    assert stats["total"] == 2
    assert stats["completed"] == 1
    assert stats["pending"] == 1
