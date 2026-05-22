# 20261RCOSE32200

Repository for course **20261RCOSE32200**.

This repository contains a small, self-contained command-line **To-Do list
manager** written in Python. It is a generic practice project and does **not**
include the source code for Project #1 or Project #2.

## Features

- Add, list, complete, and delete tasks
- Tasks persist to a local `tasks.json` file
- Filter the list to show only pending tasks
- No third-party dependencies (standard library only)

## Requirements

- Python 3.7 or newer

## Usage

```bash
# Add a task
python3 todo.py add "buy milk"

# List all tasks
python3 todo.py list

# List only unfinished tasks
python3 todo.py list --pending

# Mark task #1 as completed
python3 todo.py done 1

# Delete task #2
python3 todo.py delete 2
```

## Project layout

| File           | Description                                  |
| -------------- | -------------------------------------------- |
| `todo.py`      | CLI entry point and command handlers         |
| `task.py`      | `Task` model with JSON serialization         |
| `storage.py`   | Load/save tasks to a JSON file               |
| `test_todo.py` | Unit tests for the model and storage layer   |

## Running the tests

```bash
python3 -m unittest test_todo -v
```

## License

Released under the MIT License. See [LICENSE](LICENSE) for details.
