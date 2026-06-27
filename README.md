# Gerenciador de Tarefas e Produtividade CLI

Um gerenciador de tarefas via linha de comando feito em Python, com banco de dados
plaintext proprio usando o arquivo `tasks.txt`.

O projeto foi construido seguindo a mesma ideia de arquitetura do simulador RLC:
separacao clara entre interface, regras de negocio, persistencia e modelos.

## Estrutura

```text
task_manager/
|
├── storage/
│   ├── __init__.py
│   ├── local_db.py
│   └── models.py
|
├── core/
│   ├── __init__.py
│   └── task_service.py
|
├── tests/
│   └── test_task_service.py
|
├── app.py
├── tasks.txt
└── README.md
```

## Como funciona

Cada tarefa e armazenada em uma linha do arquivo `tasks.txt`, usando o caractere
`|` como delimitador:

```text
1|Estudar Estrutura de Dados|Alta|Pendente|2026-06-30
2|Enviar e-mail para o professor|Maxima|Concluida|2026-06-27
```

Campos:

1. ID
2. Titulo
3. Prioridade
4. Status
5. Data limite

## Funcionalidades

- Adicionar tarefas
- Listar todas as tarefas
- Listar apenas pendentes
- Listar apenas concluidas
- Buscar tarefas pelo titulo
- Concluir tarefas
- Remover tarefas
- Ordenar por prioridade e data limite
- Persistir tudo em arquivo plaintext

## Prioridades aceitas

- `Maxima`
- `Alta`
- `Media`
- `Baixa`

Tambem e aceito digitar com acento, como `Máxima` ou `Média`.

## Como executar

No terminal, dentro da pasta do projeto:

```bash
python app.py
```

## Como rodar os testes

```bash
python -m unittest discover -s tests
```

## Arquitetura

### `storage/models.py`

Define a classe `Task`, responsavel por representar uma tarefa na memoria e
converter a tarefa para uma linha plaintext no arquivo.

### `storage/local_db.py`

Motor de dados local. Ele abre o arquivo `tasks.txt`, le as linhas, reconstrui
objetos `Task` e tambem salva a lista de tarefas de volta em texto puro.

### `core/task_service.py`

Camada de regras de negocio. Contem a logica para adicionar, buscar, ordenar,
concluir, remover e filtrar tarefas.

### `app.py`

Interface CLI. Mostra menus, coleta entradas do usuario e chama o service.

## Exemplo de uso

```text
=======================================================
        GERENCIADOR DE TAREFAS E PRODUTIVIDADE
=======================================================

--- Menu Principal ---
1. Adicionar tarefa
2. Listar todas as tarefas
3. Listar tarefas pendentes
4. Listar tarefas concluidas
5. Buscar tarefa por titulo
6. Concluir tarefa
7. Remover tarefa
0. Sair
```
