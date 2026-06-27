from core.task_service import TaskService
from storage.local_db import LocalPlaintextDatabase
from storage.models import Task


def get_int_input(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Entrada invalida. Digite um numero inteiro.")


def get_text_input(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("O campo nao pode ficar vazio.")


def show_header() -> None:
    print("=" * 55)
    print("        GERENCIADOR DE TAREFAS E PRODUTIVIDADE")
    print("=" * 55)


def show_menu() -> None:
    print("\n--- Menu Principal ---")
    print("1. Adicionar tarefa")
    print("2. Listar todas as tarefas")
    print("3. Listar tarefas pendentes")
    print("4. Listar tarefas concluidas")
    print("5. Buscar tarefa por titulo")
    print("6. Concluir tarefa")
    print("7. Remover tarefa")
    print("0. Sair")


def show_tasks(tasks: list[Task]) -> None:
    if not tasks:
        print("\nNenhuma tarefa encontrada.")
        return

    print("\nID | Titulo | Prioridade | Status | Data Limite")
    print("-" * 70)

    for task in tasks:
        print(
            "{} | {} | {} | {} | {}".format(
                task.task_id,
                task.title,
                task.priority,
                task.status,
                task.due_date,
            )
        )


def add_task_flow(service: TaskService) -> None:
    print("\n--- Nova Tarefa ---")
    title = get_text_input("Titulo: ")
    priority = get_text_input("Prioridade (Maxima, Alta, Media, Baixa): ")
    due_date = get_text_input("Data limite (AAAA-MM-DD): ")

    try:
        task = service.add_task(title, priority, due_date)
        print("\nTarefa cadastrada com sucesso! ID: {}".format(task.task_id))
    except ValueError as error:
        print("\n[Erro]: {}".format(error))


def search_task_flow(service: TaskService) -> None:
    term = get_text_input("\nDigite o termo de busca: ")
    tasks = service.search_tasks(term)
    show_tasks(tasks)


def complete_task_flow(service: TaskService) -> None:
    task_id = get_int_input("\nDigite o ID da tarefa que deseja concluir: ")

    try:
        task = service.complete_task(task_id)
        print("\nTarefa concluida: {}".format(task.title))
    except ValueError as error:
        print("\n[Erro]: {}".format(error))


def remove_task_flow(service: TaskService) -> None:
    task_id = get_int_input("\nDigite o ID da tarefa que deseja remover: ")

    try:
        task = service.remove_task(task_id)
        print("\nTarefa removida: {}".format(task.title))
    except ValueError as error:
        print("\n[Erro]: {}".format(error))


def main() -> None:
    database = LocalPlaintextDatabase("tasks.txt")
    service = TaskService(database)

    show_header()

    while True:
        show_menu()
        option = input("\nEscolha uma opcao: ").strip()

        if option == "1":
            add_task_flow(service)
        elif option == "2":
            show_tasks(service.list_tasks())
        elif option == "3":
            show_tasks(service.list_pending_tasks())
        elif option == "4":
            show_tasks(service.list_completed_tasks())
        elif option == "5":
            search_task_flow(service)
        elif option == "6":
            complete_task_flow(service)
        elif option == "7":
            remove_task_flow(service)
        elif option == "0":
            print("\nEncerrando o gerenciador. Ate mais!")
            break
        else:
            print("\nOpcao invalida. Tente novamente.")


if __name__ == "__main__":
    main()
