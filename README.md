
# Sistema de Gerenciamento de Biblioteca

## Descrição
Sistema desktop desenvolvido em Python para gerenciar livros, usuários, empréstimos e devoluções. Possui interface gráfica e armazenamento de dados utilizando SQLite.

## Funcionalidades

### Livros
- Cadastrar livros.
- Listar livros cadastrados.
- Editar informações dos livros.
- Excluir livros.

### Usuários
- Cadastrar usuários.
- Listar usuários cadastrados.
- Editar informações dos usuários.
- Excluir usuários.

### Empréstimos e devoluções
- Registrar empréstimos de livros.
- Consultar empréstimos realizados.
- Verificar a disponibilidade dos livros.
- Registrar devoluções.
- Atualizar automaticamente a quantidade disponível após a devolução.

## Tecnologias utilizadas
- Python
- SQLite
- Tkinter
- Visual Studio Code
- Git e GitHub

## Bibliotecas utilizadas
- `sqlite3` – conexão e manipulação do banco de dados.
- `tkinter` – desenvolvimento da interface gráfica.
- `tkinter.ttk` – componentes da interface.
- `datetime` – manipulação de datas.

## Estrutura do projeto

```text
sistema_biblioteca_2.0/
│
├── main.py
├── interface.py
├── biblioteca.py
├── banco_dados.py
├── livro.py
├── usuario.py
└── README.md
```

## Como executar o projeto

1. Instale o Python 3.
2. Baixe ou clone este repositório.
3. Abra a pasta do projeto no Visual Studio Code.
4. Execute o seguinte comando no terminal:

```bash
python main.py
```

No Windows, também pode ser necessário utilizar:

```bash
py main.py
```

## Banco de dados

O sistema utiliza SQLite para armazenar os dados em três tabelas principais:

- `livros`: informações dos livros.
- `usuarios`: informações dos usuários.
- `emprestimos`: registros de empréstimos e devoluções.

## Autor

**Rayan Raj Muttiah Justo**

Projeto desenvolvido individualmente.

## Repositório

https://github.com/rayanjusto/sistema_biblioteca_2.0
