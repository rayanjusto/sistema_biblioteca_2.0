
import sqlite3


class BancoDados:

    def __init__(self):
        self.conexao = sqlite3.connect("biblioteca.db")
        self.cursor = self.conexao.cursor()
        self.criar_tabelas()

    def criar_tabelas(self):

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS livros (
                codigo INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL,
                autor TEXT NOT NULL,
                ano INTEGER NOT NULL,
                quantidade INTEGER NOT NULL
            )
        """)

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                codigo INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                email TEXT,
                telefone TEXT
            )
        """)

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS emprestimos (
                codigo INTEGER PRIMARY KEY AUTOINCREMENT,
                livro_codigo INTEGER NOT NULL,
                usuario_codigo INTEGER NOT NULL,
                data_emprestimo TEXT NOT NULL,
                data_devolucao TEXT,
                status TEXT NOT NULL,
                FOREIGN KEY (livro_codigo) REFERENCES livros(codigo),
                FOREIGN KEY (usuario_codigo) REFERENCES usuarios(codigo)
            )
        """)

        self.conexao.commit()

    def fechar_conexao(self):
        self.conexao.close()
