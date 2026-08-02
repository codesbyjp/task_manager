# Gerenciador de Tarefas em Python

Aplicação de linha de comando para cadastrar, organizar, buscar, concluir e
remover tarefas.

O projeto utiliza persistência local em texto puro e separa a interface, as
regras de negócio, os modelos e o acesso aos dados.

## Funcionalidades

- Cadastro de tarefas.
- Prioridades Máxima, Alta, Média e Baixa.
- Validação da data limite.
- Listagem de tarefas pendentes ou concluídas.
- Busca por parte do título.
- Conclusão e remoção por ID.
- Ordenação por prioridade, data e identificador.
- Persistência automática no arquivo `tasks.txt`.
- Testes automatizados com `unittest`.

## Destaques técnicos

- Organização em camadas.
- Modelo de dados construído com `dataclass`.
- Normalização de textos com e sem acentos.
- Validação do formato de data `AAAA-MM-DD`.
- Banco local isolado da camada de interface.
- Testes usando diretório temporário, sem alterar os dados reais.

## Estrutura

| Caminho | Responsabilidade |
|---|---|
| `app.py` | Menu e interação pelo terminal |
| `core/task_service.py` | Regras de negócio |
| `storage/models.py` | Modelo e validação das tarefas |
| `storage/local_db.py` | Leitura e gravação do arquivo |
| `tests/test_task_service.py` | Testes automatizados |
| `tasks.txt` | Banco de dados local |
| `.gitignore` | Arquivos ignorados pelo Git |

## Formato dos dados

Cada tarefa ocupa uma linha de `tasks.txt`:

```text
1|Estudar Estrutura de Dados|Alta|Pendente|2026-08-10
```

| Campo | Exemplo |
|---|---|
| ID | `1` |
| Título | `Estudar Estrutura de Dados` |
| Prioridade | `Alta` |
| Status | `Pendente` |
| Data limite | `2026-08-10` |

O caractere `|` digitado no título é substituído por `/` para preservar o
formato do arquivo.

## Como executar

Requer Python 3.9 ou superior e não possui dependências externas.

```bash
cd task_manager
python app.py
```

No Windows, também pode ser executado por:

```powershell
py app.py
```

## Como executar os testes

```bash
python -m unittest discover -s tests
```

Resultado verificado na versão atual:

```text
Ran 4 tests
OK
```

Os testes cobrem cadastro, persistência, ordenação, conclusão e busca.

## Arquitetura

- `Task` representa e valida uma tarefa.
- `LocalPlaintextDatabase` carrega e salva os registros.
- `TaskService` concentra as operações e regras de negócio.
- `app.py` apresenta o menu e encaminha as ações.

Essa separação permite substituir futuramente o arquivo de texto por SQLite sem
reescrever toda a interface.

## Limitações e próximos passos

- O armazenamento em texto não é adequado para múltiplos usuários simultâneos.
- Não há interface gráfica ou web.
- As tarefas não possuem categorias ou descrições.
- Próximas evoluções podem incluir SQLite, edição de tarefas, categorias,
  relatórios e cobertura adicional de testes.

## Autor

**João Paulo Benati Motta** — estudante de Engenharia Física na UFRGS, com
interesse em Python, arquitetura de software e produtividade.
