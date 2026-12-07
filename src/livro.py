class Livro:

    def __init__(self, codigo, titulo, autor, ano, quantidade):
        self.codigo = codigo
        self.titulo = titulo
        self.autor = autor
        self.ano = ano
        self.quantidade = quantidade

    def exibir_dados(self):
        return f"""
        Código: {self.codigo}
        Título: {self.titulo}
        Autor: {self.autor}
        Ano: {self.ano}
        Quantidade: {self.quantidade}
        """
