
import tkinter as tk
from tkinter import ttk, messagebox


class InterfaceBiblioteca:

    def __init__(self, janela, biblioteca):

        self.biblioteca = biblioteca

        janela.title("Sistema de Gerenciamento de Biblioteca")
        janela.geometry("950x700")

        titulo = tk.Label(
            janela,
            text="SISTEMA DE GERENCIAMENTO DE BIBLIOTECA",
            font=("Arial", 16, "bold")
        )
        titulo.pack(pady=15)

        abas = ttk.Notebook(janela)
        abas.pack(expand=True, fill="both", padx=10, pady=10)

        self.aba_livros = ttk.Frame(abas)
        self.aba_usuarios = ttk.Frame(abas)
        self.aba_emprestimos = ttk.Frame(abas)

        abas.add(self.aba_livros, text="Livros")
        abas.add(self.aba_usuarios, text="Usuários")
        abas.add(self.aba_emprestimos, text="Empréstimos")

        self.criar_aba_livros()
        self.criar_aba_usuarios()
        self.criar_aba_emprestimos()

        self.atualizar_livros()
        self.atualizar_usuarios()
        self.atualizar_emprestimos()

    # =================================
    # ABA DE LIVROS
    # =================================

    def criar_aba_livros(self):

        tk.Label(self.aba_livros, text="Código do livro").pack()
        self.codigo_livro_edicao = tk.Entry(self.aba_livros)
        self.codigo_livro_edicao.pack()

        tk.Label(self.aba_livros, text="Título").pack()
        self.titulo = tk.Entry(self.aba_livros)
        self.titulo.pack()

        tk.Label(self.aba_livros, text="Autor").pack()
        self.autor = tk.Entry(self.aba_livros)
        self.autor.pack()

        tk.Label(self.aba_livros, text="Ano").pack()
        self.ano = tk.Entry(self.aba_livros)
        self.ano.pack()

        tk.Label(self.aba_livros, text="Quantidade").pack()
        self.quantidade = tk.Entry(self.aba_livros)
        self.quantidade.pack()

        tk.Button(
            self.aba_livros,
            text="Cadastrar Livro",
            command=self.cadastrar_livro
        ).pack(pady=5)

        tk.Button(
            self.aba_livros,
            text="Editar Livro",
            command=self.editar_livro
        ).pack(pady=5)

        tk.Button(
            self.aba_livros,
            text="Excluir Livro",
            command=self.excluir_livro
        ).pack(pady=5)

        self.lista_livros = tk.Listbox(self.aba_livros)
        self.lista_livros.pack(fill="both", expand=True, padx=10, pady=10)

        tk.Button(
            self.aba_livros,
            text="Atualizar Lista",
            command=self.atualizar_livros
        ).pack(pady=5)

    def cadastrar_livro(self):

        try:
            self.biblioteca.cadastrar_livro(
                self.titulo.get(),
                self.autor.get(),
                int(self.ano.get()),
                int(self.quantidade.get())
            )

            messagebox.showinfo("Sucesso", "Livro cadastrado!")

            self.limpar_campos_livros()
            self.atualizar_livros()

        except Exception as erro:
            messagebox.showerror("Erro", str(erro))

    def editar_livro(self):

        try:
            codigo = int(self.codigo_livro_edicao.get())

            self.biblioteca.editar_livro(
                codigo,
                self.titulo.get(),
                self.autor.get(),
                int(self.ano.get()),
                int(self.quantidade.get())
            )

            messagebox.showinfo("Sucesso", "Livro atualizado!")

            self.limpar_campos_livros()
            self.atualizar_livros()

        except Exception as erro:
            messagebox.showerror("Erro", str(erro))

    def excluir_livro(self):

        try:
            codigo = int(self.codigo_livro_edicao.get())

            confirmar = messagebox.askyesno(
                "Confirmação",
                "Deseja realmente excluir este livro?"
            )

            if confirmar:
                self.biblioteca.excluir_livro(codigo)

                messagebox.showinfo(
                    "Sucesso",
                    "Livro excluído!"
                )

                self.limpar_campos_livros()
                self.atualizar_livros()

        except Exception as erro:
            messagebox.showerror("Erro", str(erro))

    def atualizar_livros(self):

        self.lista_livros.delete(0, tk.END)

        for livro in self.biblioteca.listar_livros():
            self.lista_livros.insert(
                tk.END,
                f"{livro[0]} - {livro[1]} | "
                f"{livro[2]} | Ano: {livro[3]} | "
                f"Quantidade: {livro[4]}"
            )

    def limpar_campos_livros(self):

        self.codigo_livro_edicao.delete(0, tk.END)
        self.titulo.delete(0, tk.END)
        self.autor.delete(0, tk.END)
        self.ano.delete(0, tk.END)
        self.quantidade.delete(0, tk.END)

    # =================================
    # ABA DE USUÁRIOS
    # =================================

    def criar_aba_usuarios(self):

        tk.Label(
            self.aba_usuarios,
            text="Código do usuário"
        ).pack()

        self.codigo_usuario_edicao = tk.Entry(self.aba_usuarios)
        self.codigo_usuario_edicao.pack()

        tk.Label(self.aba_usuarios, text="Nome").pack()
        self.nome_usuario = tk.Entry(self.aba_usuarios)
        self.nome_usuario.pack()

        tk.Label(self.aba_usuarios, text="E-mail").pack()
        self.email_usuario = tk.Entry(self.aba_usuarios)
        self.email_usuario.pack()

        tk.Label(self.aba_usuarios, text="Telefone").pack()
        self.telefone_usuario = tk.Entry(self.aba_usuarios)
        self.telefone_usuario.pack()

        tk.Button(
            self.aba_usuarios,
            text="Cadastrar Usuário",
            command=self.cadastrar_usuario
        ).pack(pady=5)

        tk.Button(
            self.aba_usuarios,
            text="Editar Usuário",
            command=self.editar_usuario
        ).pack(pady=5)

        tk.Button(
            self.aba_usuarios,
            text="Excluir Usuário",
            command=self.excluir_usuario
        ).pack(pady=5)

        self.lista_usuarios = tk.Listbox(self.aba_usuarios)
        self.lista_usuarios.pack(fill="both", expand=True, padx=10, pady=10)

        tk.Button(
            self.aba_usuarios,
            text="Atualizar Lista",
            command=self.atualizar_usuarios
        ).pack(pady=5)

    def cadastrar_usuario(self):

        try:
            self.biblioteca.cadastrar_usuario(
                self.nome_usuario.get(),
                self.email_usuario.get(),
                self.telefone_usuario.get()
            )

            messagebox.showinfo("Sucesso", "Usuário cadastrado!")

            self.limpar_campos_usuarios()
            self.atualizar_usuarios()

        except Exception as erro:
            messagebox.showerror("Erro", str(erro))

    def editar_usuario(self):

        try:
            codigo = int(self.codigo_usuario_edicao.get())

            self.biblioteca.editar_usuario(
                codigo,
                self.nome_usuario.get(),
                self.email_usuario.get(),
                self.telefone_usuario.get()
            )

            messagebox.showinfo("Sucesso", "Usuário atualizado!")

            self.limpar_campos_usuarios()
            self.atualizar_usuarios()

        except Exception as erro:
            messagebox.showerror("Erro", str(erro))

    def excluir_usuario(self):

        try:
            codigo = int(self.codigo_usuario_edicao.get())

            confirmar = messagebox.askyesno(
                "Confirmação",
                "Deseja realmente excluir este usuário?"
            )

            if confirmar:
                self.biblioteca.excluir_usuario(codigo)

                messagebox.showinfo(
                    "Sucesso",
                    "Usuário excluído!"
                )

                self.limpar_campos_usuarios()
                self.atualizar_usuarios()

        except Exception as erro:
            messagebox.showerror("Erro", str(erro))

    def atualizar_usuarios(self):

        self.lista_usuarios.delete(0, tk.END)

        for usuario in self.biblioteca.listar_usuarios():
            self.lista_usuarios.insert(
                tk.END,
                f"{usuario[0]} - {usuario[1]} | "
                f"{usuario[2]} | {usuario[3]}"
            )

    def limpar_campos_usuarios(self):

        self.codigo_usuario_edicao.delete(0, tk.END)
        self.nome_usuario.delete(0, tk.END)
        self.email_usuario.delete(0, tk.END)
        self.telefone_usuario.delete(0, tk.END)

    # =================================
    # ABA DE EMPRÉSTIMOS
    # =================================

    def criar_aba_emprestimos(self):

        tk.Label(
            self.aba_emprestimos,
            text="Controle de empréstimos",
            font=("Arial", 12, "bold")
        ).pack(pady=10)

        tk.Label(
            self.aba_emprestimos,
            text="Código do livro"
        ).pack()

        self.codigo_livro = tk.Entry(self.aba_emprestimos)
        self.codigo_livro.pack()

        tk.Label(
            self.aba_emprestimos,
            text="Código do usuário"
        ).pack()

        self.codigo_usuario = tk.Entry(self.aba_emprestimos)
        self.codigo_usuario.pack()

        tk.Button(
            self.aba_emprestimos,
            text="Realizar Empréstimo",
            command=self.realizar_emprestimo
        ).pack(pady=10)

        tk.Label(
            self.aba_emprestimos,
            text="Histórico de empréstimos",
            font=("Arial", 11, "bold")
        ).pack(pady=5)

        self.lista_emprestimos = tk.Listbox(
            self.aba_emprestimos,
            height=12
        )

        self.lista_emprestimos.pack(
            fill="both",
            expand=True,
            padx=10
        )

        tk.Button(
            self.aba_emprestimos,
            text="Atualizar Empréstimos",
            command=self.atualizar_emprestimos
        ).pack(pady=5)

        tk.Button(
            self.aba_emprestimos,
            text="Devolver Livro Selecionado",
            command=self.devolver_livro
        ).pack(pady=5)

    def realizar_emprestimo(self):

        try:
            self.biblioteca.emprestar_livro(
                int(self.codigo_livro.get()),
                int(self.codigo_usuario.get())
            )

            messagebox.showinfo(
                "Sucesso",
                "Empréstimo realizado!"
            )

            self.atualizar_livros()
            self.atualizar_emprestimos()

        except Exception as erro:
            messagebox.showerror("Erro", str(erro))

    def atualizar_emprestimos(self):

        self.lista_emprestimos.delete(0, tk.END)

        self.emprestimos_exibidos = (
            self.biblioteca.listar_emprestimos()
        )

        for emprestimo in self.emprestimos_exibidos:

            self.lista_emprestimos.insert(
                tk.END,
                f"Empréstimo {emprestimo[0]} | "
                f"Livro: {emprestimo[1]} | "
                f"Usuário: {emprestimo[2]} | "
                f"Data: {emprestimo[3]} | "
                f"Status: {emprestimo[5]}"
            )

    def devolver_livro(self):

        try:
            selecao = self.lista_emprestimos.curselection()

            if not selecao:
                messagebox.showwarning(
                    "Atenção",
                    "Selecione um empréstimo na lista."
                )
                return

            indice = selecao[0]
            emprestimo = self.emprestimos_exibidos[indice]

            codigo_emprestimo = emprestimo[0]

            self.biblioteca.devolver_livro(codigo_emprestimo)

            messagebox.showinfo(
                "Sucesso",
                "Livro devolvido com sucesso!"
            )

            self.atualizar_emprestimos()
            self.atualizar_livros()

        except Exception as erro:
            messagebox.showerror("Erro", str(erro))


