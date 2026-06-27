from datetime import datetime
from typing import List

from storage.local_db import LocalPlaintextDatabase
from storage.models import Task


PRIORITY_WEIGHTS = {
    "Maxima": 1,
    "Alta": 2,
    "Media": 3,
    "Baixa": 4,
}


class TaskService:
    """
    Camada de regras de negocio para cadastro, busca, filtros e conclusoes.
    """

    def __init__(self, database: LocalPlaintextDatabase):
        self.database = database

    def add_task(self, title: str, priority: str, due_date: str) -> Task:
        tasks = self.database.load_tasks()
        next_id = self._get_next_id(tasks)

        task = Task(
            task_id=next_id,
            title=title,
            priority=priority,
            status="Pendente",
            due_date=due_date,
        )

        tasks.append(task)
        self.database.save_tasks(tasks)
        return task

    def list_tasks(self) -> List[Task]:
        return self._sort_by_priority_and_date(self.database.load_tasks())

    def list_pending_tasks(self) -> List[Task]:
        tasks = [task for task in self.database.load_tasks() if task.status == "Pendente"]
        return self._sort_by_priority_and_date(tasks)

    def list_completed_tasks(self) -> List[Task]:
        tasks = [task for task in self.database.load_tasks() if task.status == "Concluida"]
        return self._sort_by_priority_and_date(tasks)

    def complete_task(self, task_id: int) -> Task:
        tasks = self.database.load_tasks()

        for task in tasks:
            if task.task_id == task_id:
                task.status = "Concluida"
                self.database.save_tasks(tasks)
                return task

        raise ValueError("Nenhuma tarefa encontrada com esse ID.")

    def search_tasks(self, term: str) -> List[Task]:
        clean_term = term.strip().lower()
        tasks = self.database.load_tasks()

        results = [task for task in tasks if clean_term in task.title.lower()]
        return self._sort_by_priority_and_date(results)

    def remove_task(self, task_id: int) -> Task:
        tasks = self.database.load_tasks()

        for task in tasks:
            if task.task_id == task_id:
                tasks.remove(task)
                self.database.save_tasks(tasks)
                return task

        raise ValueError("Nenhuma tarefa encontrada com esse ID.")

    def _sort_by_priority_and_date(self, tasks: List[Task]) -> List[Task]:
        return sorted(
            tasks,
            key=lambda task: (
                PRIORITY_WEIGHTS[task.priority],
                datetime.strptime(task.due_date, "%Y-%m-%d"),
                task.task_id,
            ),
        )

    def _get_next_id(self, tasks: List[Task]) -> int:
        if not tasks:
            return 1

        return max(task.task_id for task in tasks) + 1
