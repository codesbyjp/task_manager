from dataclasses import dataclass
from datetime import datetime


VALID_PRIORITIES = ("Maxima", "Alta", "Media", "Baixa")
VALID_STATUSES = ("Pendente", "Concluida")


@dataclass
class Task:
    """
    Representa uma tarefa salva no banco plaintext.
    O formato final da linha e: id|titulo|prioridade|status|data_limite
    """

    task_id: int
    title: str
    priority: str
    status: str
    due_date: str

    def __post_init__(self) -> None:
        self.title = self.title.strip()
        self.priority = normalize_priority(self.priority)
        self.status = normalize_status(self.status)
        validate_due_date(self.due_date)

        if self.task_id < 1:
            raise ValueError("O ID da tarefa deve ser maior que zero.")
        if not self.title:
            raise ValueError("O titulo da tarefa nao pode ficar vazio.")

    def to_record(self) -> str:
        return "|".join(
            [
                str(self.task_id),
                self.title.replace("|", "/"),
                self.priority,
                self.status,
                self.due_date,
            ]
        )

    @classmethod
    def from_record(cls, record: str) -> "Task":
        parts = record.strip().split("|")
        if len(parts) != 5:
            raise ValueError(f"Linha invalida no banco de dados: {record}")

        return cls(
            task_id=int(parts[0]),
            title=parts[1],
            priority=parts[2],
            status=parts[3],
            due_date=parts[4],
        )


def normalize_priority(priority: str) -> str:
    clean_priority = remove_accents(priority.strip().capitalize())

    if clean_priority == "Maxima":
        return "Maxima"
    if clean_priority == "Media":
        return "Media"
    if clean_priority in VALID_PRIORITIES:
        return clean_priority

    raise ValueError("Prioridade invalida. Use: Maxima, Alta, Media ou Baixa.")


def normalize_status(status: str) -> str:
    clean_status = remove_accents(status.strip().capitalize())

    if clean_status == "Concluida":
        return "Concluida"
    if clean_status in VALID_STATUSES:
        return clean_status

    raise ValueError("Status invalido. Use: Pendente ou Concluida.")


def validate_due_date(due_date: str) -> None:
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError as error:
        raise ValueError("A data limite deve estar no formato AAAA-MM-DD.") from error


def remove_accents(text: str) -> str:
    return (
        text.replace("á", "a")
        .replace("à", "a")
        .replace("ã", "a")
        .replace("â", "a")
        .replace("Á", "A")
        .replace("À", "A")
        .replace("Ã", "A")
        .replace("Â", "A")
        .replace("é", "e")
        .replace("ê", "e")
        .replace("É", "E")
        .replace("Ê", "E")
        .replace("í", "i")
        .replace("Í", "I")
        .replace("ó", "o")
        .replace("ô", "o")
        .replace("õ", "o")
        .replace("Ó", "O")
        .replace("Ô", "O")
        .replace("Õ", "O")
        .replace("ú", "u")
        .replace("Ú", "U")
        .replace("ç", "c")
        .replace("Ç", "C")
    )
