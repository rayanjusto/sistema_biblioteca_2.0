class Usuario:

    def __init__(self, codigo, nome, email, telefone):
        self.codigo = codigo
        self.nome = nome
        self.email = email
        self.telefone = telefone

    def exibir_dados(self):
        return f"""
        Código: {self.codigo}
        Nome: {self.nome}
        E-mail: {self.email}
        Telefone: {self.telefone}
        """
