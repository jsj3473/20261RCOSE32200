"""Unit tests for the To-Do list manager."""

import os
import unittest

import storage
from task import Task

TEST_PATH = "test_tasks.json"


class TaskTest(unittest.TestCase):
    def test_roundtrip(self):
        task = Task(1, "write tests")
        restored = Task.from_dict(task.to_dict())
        self.assertEqual(restored.id, 1)
        self.assertEqual(restored.title, "write tests")
        self.assertFalse(restored.done)

    def test_repr_marks_done(self):
        self.assertIn("[x]", repr(Task(2, "done item", done=True)))
        self.assertIn("[ ]", repr(Task(3, "open item")))


class StorageTest(unittest.TestCase):
    def tearDown(self):
        if os.path.exists(TEST_PATH):
            os.remove(TEST_PATH)

    def test_save_and_load(self):
        tasks = [Task(1, "a"), Task(2, "b", done=True)]
        storage.save_tasks(tasks, TEST_PATH)
        loaded = storage.load_tasks(TEST_PATH)
        self.assertEqual(len(loaded), 2)
        self.assertTrue(loaded[1].done)

    def test_load_missing_file(self):
        self.assertEqual(storage.load_tasks("does_not_exist.json"), [])

    def test_next_id(self):
        self.assertEqual(storage.next_id([]), 1)
        self.assertEqual(storage.next_id([Task(4, "x")]), 5)


if __name__ == "__main__":
    unittest.main()
