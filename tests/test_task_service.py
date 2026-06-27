import tempfile
import unittest
from pathlib import Path

from core.task_service import TaskService
from storage.local_db import LocalPlaintextDatabase


class TaskServiceTest(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.temp_dir.name) / "tasks.txt"
        self.database = LocalPlaintextDatabase(str(self.db_path))
        self.service = TaskService(self.database)

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_add_task_saves_plaintext_record(self) -> None:
        task = self.service.add_task("Estudar Estrutura de Dados", "Alta", "2026-06-30")

        self.assertEqual(task.task_id, 1)
        self.assertEqual(
            self.db_path.read_text(encoding="utf-8"),
            "1|Estudar Estrutura de Dados|Alta|Pendente|2026-06-30\n",
        )

    def test_list_pending_tasks_orders_by_priority_and_date(self) -> None:
        self.service.add_task("Tarefa baixa", "Baixa", "2026-06-27")
        self.service.add_task("Tarefa maxima tarde", "Maxima", "2026-06-30")
        self.service.add_task("Tarefa maxima cedo", "Maxima", "2026-06-28")

        tasks = self.service.list_pending_tasks()

        self.assertEqual([task.title for task in tasks], [
            "Tarefa maxima cedo",
            "Tarefa maxima tarde",
            "Tarefa baixa",
        ])

    def test_complete_task_changes_status(self) -> None:
        task = self.service.add_task("Enviar relatorio", "Media", "2026-06-27")

        completed_task = self.service.complete_task(task.task_id)

        self.assertEqual(completed_task.status, "Concluida")
        self.assertEqual(self.service.list_completed_tasks()[0].title, "Enviar relatorio")

    def test_search_tasks_by_title(self) -> None:
        self.service.add_task("Estudar Python", "Alta", "2026-06-27")
        self.service.add_task("Enviar e-mail", "Media", "2026-06-28")

        results = self.service.search_tasks("python")

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].title, "Estudar Python")


if __name__ == "__main__":
    unittest.main()
