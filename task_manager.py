import json
import unittest
from unittest.mock import patch, mock_open

class Task:

    def __init__(self, id, description, completed=False):
        self.id = id
        self.description = description
        self.completed = completed

    def __str__(self):
        status = "✓" if self.completed else " "
        return f"[{status}] #{self.id}: {self.description}"
    
class TaskManager:

    FILENAME = "tasks.json"

    def __init__(self):
        self._tasks = []
        self._next_id = 1
        self.load_tasks()

    def add_task(self, description):
        task = Task(self._next_id, description)
        self._tasks.append(task)
        self._next_id +=1
        print(f"Tarea añadida: {description}")
        self.save_tasks()

    def list_tasks(self):
        if not self._tasks:
              print("No hay tareas pendientes")
        else:
              for task in self._tasks:
                 print(str(task))

    def complete_task(self, id):
        for task in self._tasks:
            if task.id == id:
                task.completed = True
                print(f"Tarea completada: {task}")
                return
        print(f"Tarea no encontrada id: #{id}")

    def delete_task(self, id):
        for task in self._tasks:
            if task.id == id:
                self._tasks.remove(task)
                print(f"Tarea eliminada: {task}")
                self.save_tasks()
                return
        print(f"Tarea no encontrada id: #{id}")

    def load_tasks(self):
        try:
            with open(self.FILENAME, "r") as file:
                data = json.load(file)
                self._tasks = [Task(item["id"], item["description"], item["completed"]) for item in data]
                if self._tasks:
                    self._next_id = self._tasks[-1].id + 1
                else:
                    self._next_id = 1
        except FileNotFoundError:
            self._tasks = []

    def save_tasks(self):
        with open(self.FILENAME, "w") as file:
            json.dump([{"id": task.id, "description": task.description, "completed": task.completed} for task in self._tasks], file, indent=4)

class TestTaskManagerListTasks(unittest.TestCase):

    def setUp(self):
        # Patch open to avoid file I/O during tests
        patcher = patch("builtins.open", mock_open(read_data="[]"))
        self.mock_open = patcher.start()
        self.addCleanup(patcher.stop)
        self.tm = TaskManager()
        self.tm._tasks = []  # Ensure no tasks at start

    @patch("builtins.print")
    def test_list_tasks_no_tasks(self, mock_print):
        self.tm.list_tasks()
        mock_print.assert_called_once_with("No hay tareas pendientes")

    @patch("builtins.print")
    def test_list_tasks_with_tasks(self, mock_print):
        # Add two tasks manually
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