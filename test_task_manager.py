import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import task_manager
from task import Task


class TaskManagerPersistenceTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.tasks_file = Path(self.temp_dir.name) / "tasks.json"
        self.tasks_patch = patch.object(task_manager, "TASKS_FILE", self.tasks_file)
        self.list_patch = patch.object(task_manager, "list_of_tasks", [])
        self.tasks_patch.start()
        self.list_patch.start()

    def tearDown(self):
        self.list_patch.stop()
        self.tasks_patch.stop()
        self.temp_dir.cleanup()

    def test_add_edit_and_delete_persist_tasks(self):
        first_task = Task("first", "First", "First description", "pending", "2026-12-20")
        second_task = Task("second", "Second", "Second description", "pending", "2026-12-21")

        task_manager.add_task(first_task)
        task_manager.add_task(second_task)

        edited_task = Task("first", "Updated", "Updated description", "done", "2026-12-22")
        task_manager.edit_task(0, edited_task)
        task_manager.delete_task(1)

        saved_data = json.loads(self.tasks_file.read_text(encoding="utf-8"))
        self.assertEqual(
            saved_data,
            [
                {
                    "task_id": "first",
                    "title": "Updated",
                    "description": "Updated description",
                    "due_date": "2026-12-22",
                    "status": "done",
                }
            ],
        )
        loaded_task = task_manager.load_tasks()[0]
        self.assertEqual(loaded_task.status, "done")
        self.assertEqual(loaded_task.due_date, "2026-12-22")
        self.assertEqual([task.task_id for task in task_manager.list_of_tasks], ["first"])

    def test_missing_file_loads_as_empty_list(self):
        self.assertEqual(task_manager.load_tasks(), [])

    def test_invalid_json_is_reported_without_replacing_file(self):
        self.tasks_file.write_text('[{"task_id":', encoding="utf-8")

        with self.assertRaisesRegex(ValueError, "contains invalid JSON"):
            task_manager.load_tasks()

        self.assertEqual(self.tasks_file.read_text(encoding="utf-8"), '[{"task_id":')


if __name__ == "__main__":
    unittest.main()
