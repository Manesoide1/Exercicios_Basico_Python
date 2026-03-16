import Livro
import Usuario
from datetime import datetime, timedelta

class Biblioteca:
    def __init__(self, *lista_livros):
        self.lista_livros = list(lista_livros)

    def setListaLivros(self, lista_livros):
        self.lista_livros = list(lista_livros)

    def getListaLivros(self):
        return self.lista_livros

    def busca_por_titulo(self, titulo):
        for livro in self.lista_livros:
            if livro.titulo.lower() == titulo.lower():
                return livro
        return None

    def busca_por_autor(self, autor):
        lista_autor = [livro.titulo for livro in self.lista_livros if livro.autor.lower() == autor.lower()]
        if lista_autor:
            return lista_autor
        return None

    def busca_por_isbn(self, isbn):
        for livro in self.lista_livros:
            if isbn == livro.isbn:
                return livro.titulo
        return None

    def busca_por_disponibilidade(self):
        lista_autor = [livro.titulo for livro in self.lista_livros if livro.disponibilidade]
        if lista_autor:
            return lista_autor
        return print('Não há livros disponíveis.')

    def emprestar_livro(self, titulo, usuario):
        for livro in self.lista_livros:
            if titulo.lower() == livro.titulo.lower() and livro.disponibilidade:
                prazo = datetime.now() + timedelta(days=7)
                livro.setDisponibilidade(False)
                usuario.lista_livros_emprestados.append(livro)
                return prazo.strftime("%d/%m/%Y")  # Retorna a data formatada
        return None

    def devolver_livro(self, titulo, usuario):
        for livro in usuario.lista_livros_emprestados:
            if titulo.lower() == livro.titulo.lower():
                usuario.lista_livros_emprestados.remove(livro)
                livro.setDisponibilidade(True)
                return True
        return False