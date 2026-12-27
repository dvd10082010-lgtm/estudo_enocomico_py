# Estudo Econômico em Python

Projeto independente desenvolvido em Python para praticar programação orientada a objetos, modularização, validação de entradas, manipulação de arquivos e persistência de dados em JSON.

A aplicação permite cadastrar movimentações financeiras, consultar os registros da sessão atual e armazenar os dados em um arquivo JSON. Cada movimentação recebe um identificador único (UUID), utilizado para diferenciá-la e auxiliar no controle de duplicações durante a gravação.

> **Status:** Em desenvolvimento. O projeto já possui estrutura para cadastro, exibição e persistência incremental de registros. O cálculo do saldo e alguns mecanismos de controle do menu ainda precisam de ajustes.

## 1. Visão geral do funcionamento

A aplicação funciona por meio de um menu interativo no terminal. O usuário pode cadastrar movimentações, consultar os registros da sessão, salvar os dados e solicitar o cálculo do saldo.

```mermaid
flowchart TD
    A([Início]) --> B[Exibir menu]
    B --> C{Opção escolhida}

    C -->|1 - Registrar| D[saveasdict]
    D --> E[Criar instância de registros]
    E --> F[Coletar e validar informações]
    F --> G[Gerar dicionário do registro]
    G --> H[Adicionar à lista em memória]
    H --> B

    C -->|2 - Salvar| I[load_json]
    I --> J[saveasjson]
    J --> K[Verificar IDs existentes]
    K --> L[Gravar JSON atualizado]
    L --> B

    C -->|3 - Histórico| M[show_dta]
    M --> N[Exibir registros da sessão]
    N --> B

    C -->|4 - Saldo| O[calcular_saldo]
    O --> P[Retornar resultado]
    P --> B

    C -->|5 - Sair| Q([Encerrar])
```

## 2. Organização dos arquivos

```text
estudo_enocomico_py/
└── src/
    ├── main_class.py
    ├── functions.py
    ├── menu.py
    └── file.json
```

- **main_class.py:** contém a classe responsável pela representação e coleta das informações de cada movimentação.
- **functions.py:** reúne funções de cadastro, exibição, cálculo de saldo e manipulação do arquivo JSON.
- **menu.py:** controla a interação com o usuário por meio do terminal.
- **file.json:** armazena os registros persistidos em formato JSON. É utilizado pelas funções de leitura e escrita.

## 3. Modelagem dos registros — `main_class.py`

O projeto utiliza a classe `registros` para representar cada movimentação financeira.

### Atributos

| Atributo | Finalidade |
|---|---|
| `id` | Identificador único gerado com UUID |
| `name` | Nome ou identificação da movimentação |
| `value` | Valor financeiro |
| `type_mov` | Tipo de transação |
| `inadout` | Classificação como entrada ou saída |

### Identificadores únicos

Cada instância recebe um identificador por meio de:

```python
self.id = str(uuid.uuid4())
```

O UUID permite diferenciar movimentações mesmo quando possuem os mesmos nomes, valores e tipos.

Esse identificador também é utilizado na persistência JSON para verificar se um registro já foi salvo.

### Métodos

- `insert_name()`: solicita o nome da movimentação e verifica se contém apenas letras e espaços.
- `insert_value()`: solicita o valor financeiro e realiza sua conversão para `float`.
- `insert_typemv()`: solicita o tipo de transação, considerando as opções PIX, boleto, crédito, TED e débito.
- `insert_inadouts()`: classifica a movimentação como entrada ou saída.
- `record()`: coordena a coleta das informações e retorna os atributos da instância em formato de dicionário.

## 4. Operações com registros — `functions.py`

O módulo reúne funções que manipulam os registros recebidos e realizam operações de leitura e escrita.

### Cadastro — `saveasdict(arr)`

Cria instâncias da classe `registros`, solicita o preenchimento das informações e adiciona os dados retornados à lista recebida.

Os registros permanecem armazenados em memória durante a execução do programa.

### Exibição — `show_dta(arr)`

Percorre a lista recebida e apresenta os registros no terminal, exibindo seus campos e valores.

### Cálculo de saldo — `calcular_saldo(arr)`

Percorre os registros recebidos e calcula o saldo considerando entradas e saídas.

**Observação:** a comparação entre os valores de `inadout` e as classificações utilizadas pela classe ainda precisa ser alinhada. Por isso, o resultado atual pode não representar corretamente o saldo das movimentações cadastradas.

### Leitura JSON — `load_json()`

Utiliza `pathlib.Path` para localizar o arquivo `file.json`.

- Verifica se o arquivo existe por meio de `exists()`.
- Abre o arquivo em modo de leitura (`r`).
- Utiliza `json.load()` para converter o conteúdo JSON em estruturas Python.
- Retorna uma lista vazia caso o arquivo ainda não exista.

### Gravação JSON — `saveasjson(arr)`

Responsável por consolidar os registros recebidos com os dados que já estão armazenados no arquivo.

O procedimento atual consiste em:

1. Carregar os registros existentes utilizando `load_json()`.
2. Criar um conjunto (`set`) contendo os identificadores já armazenados.
3. Percorrer os novos registros recebidos.
4. Verificar se cada identificador já existe.
5. Adicionar somente os registros cujos IDs ainda não foram encontrados.
6. Gravar a lista atualizada utilizando `json.dump()`.

Essa estratégia evita adicionar novamente um registro que já possua o mesmo identificador.

**Importante:** os registros que já existem no arquivo precisam possuir o campo `id` para que essa verificação funcione corretamente.

## 5. Controle da aplicação — `menu.py`

O módulo `menu.py` apresenta as opções de interação e direciona a execução para as funções correspondentes.

| Opção | Operação |
|---|---|
| 1 | Registrar uma movimentação |
| 2 | Salvar os dados em JSON |
| 3 | Exibir o histórico da sessão |
| 4 | Calcular o saldo dos registros da sessão |
| 5 | Encerrar a aplicação |

O menu utiliza estruturas condicionais, repetição e `match/case` para controlar o fluxo da aplicação.

**Limitação atual:** o controle da opção de gravação utiliza uma variável `cont` que precisa ser revisada. Além disso, o histórico exibido e o cálculo do saldo trabalham com a lista em memória, não com todos os registros recuperados do JSON.

## 6. Manipulação de arquivos e tecnologias utilizadas

| Tecnologia ou recurso | Aplicação |
|---|---|
| Python | Linguagem principal |
| POO | Representação das movimentações por meio de classes e instâncias |
| `uuid` | Geração de identificadores únicos |
| `pathlib` | Construção e resolução de caminhos de arquivos |
| `json` | Serialização e desserialização dos registros |
| Listas | Armazenamento temporário das movimentações |
| Dicionários | Representação dos atributos de cada registro |
| `set` | Verificação de identificadores existentes |
| `match/case` | Controle das opções do menu |

### Resolução de caminhos com `pathlib`

O arquivo JSON é localizado com base no caminho do próprio módulo, utilizando `Path(__file__).resolve()`.

Isso evita depender exclusivamente do diretório de trabalho atual (`cwd`) para localizar o arquivo de dados.

## 7. Como executar

**Requisito:** Python 3.10 ou superior, devido à utilização de `match/case`.

Clone o repositório:

```bash
git clone https://github.com/dvd10082010-lgtm/estudo_enocomico_py.git
```

Entre na pasta:

```bash
cd estudo_enocomico_py
```

Execute:

```bash
python src/menu.py
```

O projeto utiliza módulos da biblioteca padrão do Python, sem dependências externas adicionais.

## 8. Conceitos praticados e próximos passos

### Conceitos trabalhados

- Programação orientada a objetos.
- Criação e manipulação de instâncias.
- Atributos e métodos.
- Modularização de código.
- Validação de dados fornecidos pelo usuário.
- Manipulação de listas e dicionários.
- Leitura e escrita de arquivos.
- Serialização e desserialização JSON.
- Identificação de registros com UUID.
- Utilização de conjuntos (`set`) para verificar elementos existentes.
- Construção de caminhos com `pathlib`.

### Melhorias planejadas

- Corrigir a comparação entre entradas e saídas no cálculo do saldo.
- Revisar o controle de gravação no menu.
- Integrar a leitura dos dados persistidos às operações de consulta e cálculo.
- Melhorar o tratamento de exceções durante a entrada de dados e a manipulação de arquivos.
- Implementar testes automatizados para as funções principais.
- Aprimorar a separação entre interface, lógica de negócio e persistência.

## 9. Sobre o projeto

Este repositório faz parte dos meus estudos independentes em programação e desenvolvimento de software.

O projeto utiliza o controle de movimentações financeiras como contexto prático para aplicar conceitos de Python e desenvolver conhecimentos sobre organização de código, estruturas de dados e persistência de informações.

**Tecnologia:** Python  
**Categoria:** Projeto de estudo independente  
**Status:** Em desenvolvimento