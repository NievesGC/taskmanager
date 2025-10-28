import unittest
from unittest.mock import patch, mock_open
from task_manager import TaskManager, Task

class TestTaskManagerListTasks(unittest.TestCase):
    def setUp(self):
        patcher = patch("builtins.open", mock_open(read_data="[]"))
        self.mock_open = patcher.start()
        self.addCleanup(patcher.stop)
        self.tm = TaskManager()
        self.tm._tasks = []

    @patch("builtins.print")
    def test_list_tasks_no_tasks(self, mock_print):
        self.tm.list_tasks()
        mock_print.assert_called_once_with("No hay tareas pendientes")

    @patch("builtins.print")
    def test_list_tasks_with_tasks(self, mock_print):
        self.tm._tasks = [
            Task(1, "Test task 1", False),
            Task(2, "Test task 2", True)
        ]
        self.tm.list_tasks()
        expected_calls = [
            unittest.mock.call(str(self.tm._tasks[0])),
            unittest.mock.call(str(self.tm._tasks[1]))
        ]
        mock_print.assert_has_calls(expected_calls, any_order=False)
        self.assertEqual(mock_print.call_count, 2)

if __name__ == "__main__":
    unittest.main()
