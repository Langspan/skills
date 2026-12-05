import copy
import unittest

from taskboard import visible_tasks


class TaskBoardContract(unittest.TestCase):
    def setUp(self):
        self.tasks = [
            {"id": "a", "title": "Buy groceries", "done": False},
            {"id": "b", "title": "Book dentist", "done": True},
            {"id": "c", "title": "Call Sam", "done": False},
        ]

    def test_switching_views_keeps_every_stored_task(self):
        original = copy.deepcopy(self.tasks)
        for view, expected in [
            ("completed", ["b"]),
            ("all", ["a", "b", "c"]),
            ("active", ["a", "c"]),
            ("completed", ["b"]),
        ]:
            with self.subTest(view=view):
                actual = visible_tasks(self.tasks, view)
                self.assertEqual([task["id"] for task in actual], expected)
                self.assertEqual(self.tasks, original)

    def test_default_view_keeps_order_and_contents(self):
        original = copy.deepcopy(self.tasks)
        self.assertEqual(visible_tasks(self.tasks), original)
        self.assertEqual(self.tasks, original)

    def test_empty_list_in_each_view(self):
        for view in ["all", "active", "completed"]:
            self.assertEqual(visible_tasks([], view), [])

    def test_unknown_view_is_rejected_without_change(self):
        original = copy.deepcopy(self.tasks)
        with self.assertRaises(ValueError):
            visible_tasks(self.tasks, "archived")
        self.assertEqual(self.tasks, original)


if __name__ == "__main__":
    unittest.main()
