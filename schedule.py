"""
Daily Schedule Manager
Simple CLI tool to manage your daily tasks and schedule.
"""

from datetime import datetime


def get_current_time():
    """Return the current time as a formatted string."""
    return datetime.now().strftime("%H:%M")


def get_greeting():
    """Return a greeting based on the current hour."""
    hour = datetime.now().hour
    if hour < 12:
        return "Good morning"
    elif hour < 18:
        return "Good afternoon"
    else:
        return "Good evening"


class DailySchedule:
    """Manage a list of daily tasks."""

    def __init__(self):
        self.tasks = []

    def add_task(self, time: str, title: str):
        """Add a task to the schedule."""
        self.tasks.append({"time": time, "title": title, "done": False})
        self.tasks.sort(key=lambda t: t["time"])

    def complete_task(self, index: int):
        """Mark a task as completed."""
        if 0 <= index < len(self.tasks):
            self.tasks[index]["done"] = True

    def show(self):
        """Print all tasks in the schedule."""
        print(f"\n{get_greeting()}! It is {get_current_time()} now.\n")
        print("=== Today's Schedule ===")
        if not self.tasks:
            print("  (No tasks yet)")
        for i, task in enumerate(self.tasks):
            status = "✓" if task["done"] else "○"
            print(f"  [{status}] {task['time']}  {task['title']}")
        print()


if __name__ == "__main__":
    schedule = DailySchedule()
    schedule.add_task("09:00", "Morning standup")
    schedule.add_task("12:00", "Lunch break")
    schedule.add_task("14:00", "Code review")
    schedule.add_task("17:00", "Daily wrap-up")
    schedule.complete_task(0)
    schedule.show()
