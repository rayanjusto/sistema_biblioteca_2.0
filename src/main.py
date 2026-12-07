
import tkinter as tk

from banco_dados import BancoDados
from biblioteca import Biblioteca
from interface import InterfaceBiblioteca


def main():

    banco = BancoDados()

    biblioteca = Biblioteca(banco)

    janela = tk.Tk()

    InterfaceBiblioteca(janela, biblioteca)

    janela.mainloop()

    banco.fechar_conexao()


if __name__ == "__main__":
    main()
