from pathlib import Path
from typing import List

from storage.models import Task


class LocalPlaintextDatabase:
    """
    Motor de dados responsavel por gravar e carregar tarefas em arquivo .txt.
    """

    def __init__(self, file_path: str = "tasks.txt"):
        self.file_path = Path(file_path)

    def load_tasks(self) -> List[Task]:
        if not self.file_path.exists():
            self.file_path.write_text("", encoding="utf-8")
            return []

        tasks = []
        lines = self.file_path.read_text(encoding="utf-8").splitlines()

        for line in lines:
            if not line.strip():
                continue
            tasks.append(Task.from_record(line))

        return tasks

    def save_tasks(self, tasks: List[Task]) -> None:
        content = "\n".join(task.to_record() for task in tasks)
        if content:
            content += "\n"

        self.file_path.write_text(content, encoding="utf-8")
