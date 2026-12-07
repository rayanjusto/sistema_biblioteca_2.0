
from datetime import date


class Biblioteca:

    def __init__(self, banco):
        self.banco = banco

    # =========================
    # CADASTRO
    # =========================

    def cadastrar_livro(self, titulo, autor, ano, quantidade):

        if not titulo.strip() or not autor.strip():
            raise ValueError("Título e autor são obrigatórios.")

        if ano <= 0:
            raise ValueError("Ano inválido.")

        if quantidade < 0:
            raise ValueError("A quantidade não pode ser negativa.")

        self.banco.cursor.execute("""
            INSERT INTO livros (titulo, autor, ano, quantidade)
            VALUES (?, ?, ?, ?)
        """, (titulo.strip(), autor.strip(), ano, quantidade))

        self.banco.conexao.commit()

    def cadastrar_usuario(self, nome, email, telefone):

        if not nome.strip() or not email.strip():
            raise ValueError("Nome e e-mail são obrigatórios.")

        self.banco.cursor.execute("""
            INSERT INTO usuarios (nome, email, telefone)
            VALUES (?, ?, ?)
        """, (nome.strip(), email.strip(), telefone.strip()))

        self.banco.conexao.commit()

    # =========================
    # LISTAGEM
    # =========================

    def listar_livros(self):

        self.banco.cursor.execute("SELECT * FROM livros")

        return self.banco.cursor.fetchall()

    def listar_usuarios(self):

        self.banco.cursor.execute("SELECT * FROM usuarios")

        return self.banco.cursor.fetchall()

    def listar_emprestimos(self):

        self.banco.cursor.execute("""
            SELECT
                emprestimos.codigo,
                livros.titulo,
                usuarios.nome,
                emprestimos.data_emprestimo,
                emprestimos.data_devolucao,
                emprestimos.status
            FROM emprestimos
            INNER JOIN livros
                ON emprestimos.livro_codigo = livros.codigo
            INNER JOIN usuarios
                ON emprestimos.usuario_codigo = usuarios.codigo
            ORDER BY emprestimos.codigo DESC
        """)

        return self.banco.cursor.fetchall()

    # =========================
    # EDIÇÃO DE LIVROS
    # =========================

    def editar_livro(self, codigo, titulo, autor, ano, quantidade):

        if not titulo.strip() or not autor.strip():
            raise ValueError("Título e autor são obrigatórios.")

        if ano <= 0 or quantidade < 0:
            raise ValueError("Ano ou quantidade inválidos.")

        self.banco.cursor.execute("""
            UPDATE livros
            SET titulo = ?,
                autor = ?,
                ano = ?,
                quantidade = ?
            WHERE codigo = ?
        """, (titulo.strip(), autor.strip(), ano, quantidade, codigo))

        if self.banco.cursor.rowcount == 0:
            raise ValueError("Livro não encontrado.")

        self.banco.conexao.commit()

    # =========================
    # EXCLUSÃO DE LIVROS
    # =========================

    def excluir_livro(self, codigo):

        self.banco.cursor.execute("""
            SELECT codigo FROM livros
            WHERE codigo = ?
        """, (codigo,))

        if self.banco.cursor.fetchone() is None:
            raise ValueError("Livro não encontrado.")

        self.banco.cursor.execute("""
            SELECT COUNT(*) FROM emprestimos
            WHERE livro_codigo = ?
        """, (codigo,))

        quantidade_emprestimos = self.banco.cursor.fetchone()[0]

        if quantidade_emprestimos > 0:
            raise ValueError(
                "Não é possível excluir um livro que possui histórico de empréstimos."
            )

        self.banco.cursor.execute("""
            DELETE FROM livros
            WHERE codigo = ?
        """, (codigo,))

        self.banco.conexao.commit()

    # =========================
    # EDIÇÃO DE USUÁRIOS
    # =========================

    def editar_usuario(self, codigo, nome, email, telefone):

        if not nome.strip() or not email.strip():
            raise ValueError("Nome e e-mail são obrigatórios.")

        self.banco.cursor.execute("""
            UPDATE usuarios
            SET nome = ?,
                email = ?,
                telefone = ?
            WHERE codigo = ?
        """, (nome.strip(), email.strip(), telefone.strip(), codigo))

        if self.banco.cursor.rowcount == 0:
            raise ValueError("Usuário não encontrado.")

        self.banco.conexao.commit()

    # =========================
    # EXCLUSÃO DE USUÁRIOS
    # =========================

    def excluir_usuario(self, codigo):

        self.banco.cursor.execute("""
            SELECT codigo FROM usuarios
            WHERE codigo = ?
        """, (codigo,))

        if self.banco.cursor.fetchone() is None:
            raise ValueError("Usuário não encontrado.")

        self.banco.cursor.execute("""
            SELECT COUNT(*) FROM emprestimos
            WHERE usuario_codigo = ?
        """, (codigo,))

        quantidade_emprestimos = self.banco.cursor.fetchone()[0]

        if quantidade_emprestimos > 0:
            raise ValueError(
                "Não é possível excluir um usuário que possui histórico de empréstimos."
            )

        self.banco.cursor.execute("""
            DELETE FROM usuarios
            WHERE codigo = ?
        """, (codigo,))

        self.banco.conexao.commit()

    # =========================
    # EMPRÉSTIMOS
    # =========================

    def emprestar_livro(self, codigo_livro, codigo_usuario):

        self.banco.cursor.execute("""
            SELECT quantidade FROM livros
            WHERE codigo = ?
        """, (codigo_livro,))

        resultado = self.banco.cursor.fetchone()

        if resultado is None:
            raise ValueError("Livro não encontrado.")

        if resultado[0] <= 0:
            raise ValueError("Livro indisponível.")

        self.banco.cursor.execute("""
            SELECT codigo FROM usuarios
            WHERE codigo = ?
        """, (codigo_usuario,))

        if self.banco.cursor.fetchone() is None:
            raise ValueError("Usuário não encontrado.")

        self.banco.cursor.execute("""
            INSERT INTO emprestimos
            (livro_codigo, usuario_codigo, data_emprestimo, status)
            VALUES (?, ?, ?, ?)
        """, (
            codigo_livro,
            codigo_usuario,
            date.today().isoformat(),
            "ABERTO"
        ))

        self.banco.cursor.execute("""
            UPDATE livros
            SET quantidade = quantidade - 1
            WHERE codigo = ?
        """, (codigo_livro,))

        self.banco.conexao.commit()

    def devolver_livro(self, codigo_emprestimo):

        self.banco.cursor.execute("""
            SELECT livro_codigo, status
            FROM emprestimos
            WHERE codigo = ?
        """, (codigo_emprestimo,))

        emprestimo = self.banco.cursor.fetchone()

        if emprestimo is None:
            raise ValueError("Empréstimo não encontrado.")

        livro_codigo, status = emprestimo

        if status != "ABERTO":
            raise ValueError("Este livro já foi devolvido.")

        self.banco.cursor.execute("""
            UPDATE emprestimos
            SET data_devolucao = CURRENT_TIMESTAMP,
                status = 'DEVOLVIDO'
            WHERE codigo = ?
        """, (codigo_emprestimo,))

        self.banco.cursor.execute("""
            UPDATE livros
            SET quantidade = quantidade + 1
            WHERE codigo = ?
        """, (livro_codigo,))

        self.banco.conexao.commit()


