# Estudo Econômico em Python — Arquitetura e Fluxo

Este projeto de estudo em Python explora programação orientada a objetos, modularização, validação de dados de entrada, cálculo de saldo e persistência local em JSON. Ao longo da evolução do código, a aplicação passou a registrar movimentações em memória durante a sessão, consolidar o histórico em disco sem duplicidades e operar com identificadores únicos e caminhos de arquivo independentes do diretório atual de execução.

> **Status:** projeto em desenvolvimento. O fluxo de cadastro, exibição do histórico, cálculo de saldo e persistência incremental em JSON com prevenção de duplicatas já está estruturado; o refinamento de validações, testes automatizados e separação de camadas continua em andamento.

## Visão do fluxo e arquitetura

O diagrama abaixo resume como o menu coordena o cadastro de registros, a consulta ao histórico, o cálculo de saldo e o salvamento em JSON:

```mermaid
flowchart TD
    A([Início]) --> B[Exibir menu]
    B --> C{Opção escolhida}
    C -->|1 - Registrar| D[saveasdict]
    D --> E[Criar instância de registros com id UUID]
    E --> F[Solicitar e validar dados]
    F --> G[Retornar dados do registro]
    G --> H[Adicionar à lista]
    H --> B
    C -->|3 - Histórico| I[show_dta]
    I --> J[Exibir registros]
    J --> B
    C -->|2 - Salvar| K[load_json e saveasjson em file.json]
    K --> B
    C -->|4 - Saldo| L[calcular_saldo]
    L --> B
    C -->|5 - Sair| M([Encerrar])
```

### Organização dos arquivos

```text
estudo_enocomico_py/
└── src/
    ├── main_class.py   # Modelagem da movimentação e geração de UUID
    ├── functions.py    # Cadastro, exibição, cálculo de saldo e I/O JSON com pathlib
    ├── menu.py         # Menu interativo no terminal e disparo das rotinas
    └── file.json       # Armazenamento persistente das movimentações salvas
```

## Conceitos incorporados: `uuid` e `pathlib`

### Identidade única de registros com `uuid`

Cada instância de `registros` em `src/main_class.py` recebe um identificador único no `__init__` por meio de `uuid.uuid4()` convertido para string (`self.id = str(uuid.uuid4())`).

- **Evita colisões e ambiguidade:** mesmo que duas movimentações tenham nome, valor, tipo ou direção iguais, cada ocorrência possui sua própria identidade única.
- **Base para gravação idempotente:** em `src/functions.py`, `saveasjson(arr)` lê os registros já salvos com `load_json()`, reúne os `id` existentes em um conjunto (`ids_existentes`) e só acrescenta itens cujo `id` ainda não esteja presente, evitando duplicatas ao salvar novamente.

### Caminhos e manipulação de arquivos com `pathlib`

Em `src/functions.py`, o acesso a `file.json` utiliza `pathlib.Path` em vez de depender apenas do diretório de trabalho atual (`cwd`) de onde o comando `python` foi invocado:

- **Resolução relativa ao módulo:** `Path(__file__).resolve().parent / "file.json"` encontra o diretório real onde `functions.py` está localizado e compõe o caminho de `file.json` de forma limpa e portável entre sistemas operacionais.
- **Verificação e leitura segura:** `load_json()` checa `FILE_JSON.exists()`; se o arquivo existir, abre com `FILE_JSON.open(mode="r", encoding="utf-8")` e carrega o JSON; caso contrário, retorna `[]`.
- **Escrita formatada em UTF-8:** `saveasjson(arr)` grava a lista consolidada usando `FILE_JSON.open(mode="w", encoding="utf-8")` e `json.dump(..., indent=4, ensure_ascii=False)`, preservando acentuação e legibilidade.

## Detalhamento dos módulos

### Modelagem e validação (`src/main_class.py`)

A classe `registros` concentra os dados e as rotinas de entrada de uma movimentação financeira:

- **Atributos da instância:** `id` (gerado automaticamente via `uuid.uuid4()`), `name` (nome ou identificação), `value` (valor financeiro), `type_mov` (tipo como PIX, boleto, crédito, TED ou débito) e `inadout` (entrada ou saída).
- **Métodos de coleta e validação:** `insert_name()` valida caracteres alfabéticos e espaços; `insert_value()` converte o valor para `float`; `insert_typemv()` confere os tipos aceitos; `insert_inadouts()` define entrada ou saída; `record()` coordena o preenchimento e retorna os dados.
- **Cópia dos atributos (`__dict__`):** `self` aponta para a instância atual e `self.__dict__` expõe seus atributos; retornar `self.__dict__.copy()` entrega uma cópia superficial para evitar alterações acidentais no dicionário interno da instância.

### Operações, cálculo e persistência (`src/functions.py`)

O módulo reúne as funções que operam sobre a lista temporária em memória e sobre o arquivo JSON:

- `saveasdict(arr)`: instancia `registros`, executa o preenchimento dos campos e anexa os registros à lista recebida.
- `show_dta(arr)`: percorre as movimentações e exibe os dados registrados.
- `calcular_saldo(arr)`: calcula o saldo considerando entradas e saídas.
- `load_json()` e `saveasjson(arr)`: leem o histórico persistido via `pathlib` e mesclam apenas novos `id`s em `src/file.json`.

### Controle pelo terminal (`src/menu.py`)

O módulo apresenta as opções no terminal e encaminha cada escolha do usuário:

| Opção | Ação |
|---|---|
| 1 | Registrar uma movimentação |
| 2 | Salvar os dados (`load_json()` e `saveasjson(lsrecord)`) |
| 3 | Exibir o histórico |
| 4 | Calcular o saldo |
| 5 | Sair |

## Guia rápido de execução

**Requisito:** Python 3.10 ou superior (devido ao uso de `match/case`).

```bash
git clone https://github.com/dvd10082010-lgtm/estudo_enocomico_py.git
cd estudo_enocomico_py
python -c "from src.menu import menu; menu()"
```

Caso adicione um bloco principal ao final de `src/menu.py` (`if __name__ == "__main__": menu()`), também é possível executar diretamente:

```bash
python src/menu.py
```

## Mapa de aprendizado e próximos passos

### O que já está sendo praticado

- **POO e encapsulamento de instância:** classe `registros`, atributos, métodos de validação e uso de `self.__dict__.copy()`.
- **Identificadores únicos:** `uuid.uuid4()` para diferenciar registros e controlar duplicidades na persistência.
- **Caminhos e arquivos modernos:** `pathlib.Path` (`__file__`, `.resolve()`, `.parent`, `.exists()`, `.open()`) integrado a `json`.
- **Estruturas e controle de fluxo:** listas para histórico temporário, dicionários para campos, laços de repetição, condicionais e `match/case`.

### Evoluções planejadas

- Aprimorar o tratamento de entradas inválidas e exceções.
- Criar testes automatizados para validação, cálculo de saldo e persistência em JSON.
- Avançar na separação entre lógica de negócio e interface de terminal.

**Tecnologia:** Python · **Categoria:** Projeto acadêmico / estudo independente · **Status:** Em desenvolvimento