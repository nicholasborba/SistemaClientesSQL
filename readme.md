# 👥 Sistema de Clientes

> Sistema de gerenciamento de clientes desenvolvido em **Python** com **SQLite**, criado para praticar programação, SQL e organização de projetos.

---

## 📌 Sobre o projeto

Este projeto nasceu como uma evolução dos meus primeiros projetos em Python.

A proposta foi deixar de trabalhar apenas com armazenamento em arquivos e começar a utilizar um **banco de dados relacional**, integrando Python e SQL em uma aplicação funcional.

O sistema funciona pelo terminal e permite realizar as principais operações de gerenciamento de clientes.

---

## 🚀 Funcionalidades

* ✅ Cadastrar clientes
* 📋 Listar clientes
* 🔎 Buscar clientes por nome
* 🆔 Buscar cliente por ID
* ✏️ Atualizar informações
* 🗑️ Remover clientes
* ⚠️ Confirmar exclusões
* 🛡️ Validação básica das entradas
* 💾 Persistência dos dados utilizando SQLite

---

## 🛠️ Tecnologias

| Tecnologia     | Utilização                            |
| -------------- | ------------------------------------- |
| 🐍 **Python**  | Desenvolvimento da aplicação          |
| 🗄️ **SQLite** | Banco de dados                        |
| 🔤 **SQL**     | Consultas e manipulação dos dados     |
| 🔧 **Git**     | Controle de versão                    |
| 🌐 **GitHub**  | Versionamento e publicação do projeto |

---

## 📂 Estrutura

```text
SistemaClientes.SQL/
│
├── 🐍 main.py
├── 🗄️ banco.py
├── 👥 clientes.py
├── 📖 README.md
├── 🚫 .gitignore
└── 💾 clientes.db
```

### `main.py`

Responsável pelo menu e pela interação com o usuário.

### `clientes.py`

Concentra as operações relacionadas aos clientes:

* Cadastro
* Listagem
* Busca
* Atualização
* Remoção

### `banco.py`

Responsável pela conexão com o SQLite e pela criação da tabela.

### `clientes.db`

Banco de dados local utilizado durante a execução. O arquivo não é versionado no GitHub.

---

## 🗄️ Banco de dados

A aplicação utiliza uma tabela `clientes`:

| Campo      | Tipo    | Descrição           |
| ---------- | ------- | ------------------- |
| `id`       | INTEGER | Identificador único |
| `nome`     | TEXT    | Nome do cliente     |
| `email`    | TEXT    | E-mail              |
| `telefone` | TEXT    | Telefone            |

O `id` é gerado automaticamente pelo SQLite através de `AUTOINCREMENT`.

---

## 💻 Como executar

### 1. Clone o repositório

```bash
git clone URL_DO_REPOSITORIO
```

### 2. Entre na pasta

```bash
cd SistemaClientes.SQL
```

### 3. Execute o programa

```bash
python main.py
```

O banco de dados será criado automaticamente na primeira execução.

> Não é necessário instalar bibliotecas externas. O projeto utiliza o `sqlite3`, disponível na biblioteca padrão do Python.

---

## 🧠 O que pratiquei

Mais do que criar um menu no terminal, este projeto foi uma oportunidade para praticar conceitos que estou estudando na minha evolução como desenvolvedor.

Durante o desenvolvimento, trabalhei principalmente com:

* Python
* SQL
* SQLite
* CRUD
* Funções
* Módulos
* Conexão com banco de dados
* `INSERT`, `SELECT`, `UPDATE` e `DELETE`
* Consultas parametrizadas
* Tratamento de entradas
* Persistência de dados
* Organização de código

Um dos principais objetivos foi entender **como Python e SQL trabalham juntos em uma aplicação real**, mesmo em um projeto simples.

---

## 📈 Evolução do projeto

Este projeto faz parte da minha evolução prática nos estudos.

**Projeto Biblioteca**
`Python → JSON → Persistência`

⬇️

**Sistema de Clientes**
`Python → SQL → SQLite → CRUD`

A ideia é continuar evoluindo os projetos gradualmente, aumentando a complexidade conforme avanço nos estudos.

---

## 🔮 Próximos passos

Algumas possibilidades para futuras versões:

* [ ] Validação mais completa de e-mail e telefone
* [ ] Relatórios utilizando SQL
* [ ] Consultas mais avançadas
* [ ] Relacionamento entre tabelas
* [ ] Interface gráfica
* [ ] Transformar o sistema em uma aplicação web

---

## 👨‍💻 Autor

**Nicholas Borba Batista**

Estudante de **Análise e Desenvolvimento de Sistemas**, com foco em **Dados, Python e SQL**.

Este projeto faz parte da minha jornada prática de aprendizado e desenvolvimento.

---

⭐ Se este projeto foi útil ou interessante para você, fique à vontade para explorar o repositório.
