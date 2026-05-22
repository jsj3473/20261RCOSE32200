"""Command-line To-Do list manager."""

import argparse
import sys

import storage


def cmd_add(args):
    tasks = storage.load_tasks()
    task_id = storage.next_id(tasks)
    from task import Task

    tasks.append(Task(task_id, args.title))
    storage.save_tasks(tasks)
    print(f"Added task #{task_id}: {args.title}")


def cmd_list(args):
    tasks = storage.load_tasks()
    if not tasks:
        print("No tasks yet. Add one with: todo.py add \"...\"")
        return
    for task in tasks:
        if args.pending and task.done:
            continue
        print(task)


def build_parser():
    parser = argparse.ArgumentParser(description="A small To-Do list manager.")
    sub = parser.add_subparsers(dest="command")

    p_add = sub.add_parser("add", help="add a new task")
    p_add.add_argument("title", help="task description")
    p_add.set_defaults(func=cmd_add)

    p_list = sub.add_parser("list", help="list tasks")
    p_list.add_argument(
        "--pending", action="store_true", help="show only unfinished tasks"
    )
    p_list.set_defaults(func=cmd_list)

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if not getattr(args, "command", None):
        parser.print_help()
        return 1
    args.func(args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
