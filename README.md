# Daily Schedule Manager

A simple CLI tool to manage your daily tasks and schedule.

## Features

- Add tasks with a time and title
- Tasks are automatically sorted by time
- Mark tasks as completed
- Friendly greeting based on time of day

## Usage

```bash
python schedule.py
```

## Running Tests

```bash
pip install pytest
pytest test_schedule.py
```

## Example Output

```
Good morning! It is 09:15 now.

=== Today's Schedule ===
  [✓] 09:00  Morning standup
  [○] 12:00  Lunch break
  [○] 14:00  Code review
  [○] 17:00  Daily wrap-up
```
