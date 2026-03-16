class Livro:
    def __init__(self, titulo, autor, isbn, disponibilidade):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.disponibilidade = disponibilidade

    def setTitulo(self, titulo):
        self.titulo = titulo

    def setAutor(self, autor):
        self.autor = autor

    def setIsbn(self, isbn):
        self.isbn = isbn

    def setDisponibilidade(self, disponibilidade):
        self.disponibilidade = disponibilidade

    def getTitulo(self):
        return self.titulo

    def getAutor(self):
        return self.autor

    def getIbn(self):
        return self.isbn

    def getDisponibilidade(self):
        return self.disponibilidade

    def to_dict(self):
        return {
            "titulo": self.titulo,
            "autor": self.autor,
            "isbn": self.isbn,
            "disponibilidade": self.disponibilidade
        }