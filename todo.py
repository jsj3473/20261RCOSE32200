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

    done = sum(1 for t in tasks if t.done)
    print(f"\n{done}/{len(tasks)} completed")


def cmd_done(args):
    tasks = storage.load_tasks()
    for task in tasks:
        if task.id == args.id:
            task.done = True
            storage.save_tasks(tasks)
            print(f"Completed task #{task.id}: {task.title}")
            return
    print(f"No task with id #{args.id}", file=sys.stderr)


def cmd_delete(args):
    tasks = storage.load_tasks()
    remaining = [t for t in tasks if t.id != args.id]
    if len(remaining) == len(tasks):
        print(f"No task with id #{args.id}", file=sys.stderr)
        return
    storage.save_tasks(remaining)
    print(f"Deleted task #{args.id}")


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

    p_done = sub.add_parser("done", help="mark a task as completed")
    p_done.add_argument("id", type=int, help="task id")
    p_done.set_defaults(func=cmd_done)

    p_delete = sub.add_parser("delete", help="delete a task")
    p_delete.add_argument("id", type=int, help="task id")
    p_delete.set_defaults(func=cmd_delete)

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
