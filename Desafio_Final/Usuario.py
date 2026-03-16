class Usuario:
    def __init__(self, nome, cpf):
        self.nome = nome
        self.cpf = cpf
        self.lista_livros_emprestados = []

    def setNome(self, nome):
        self.nome = nome

    def setCPF(self, cpf):
        self.cpf = cpf

    def setListaLivrosEmprestados(self, lista_livros_emprestados):
        self.lista_livros_emprestados = lista_livros_emprestados
        
    def getNome(self):
        return self.nome
    
    def getCPF(self):
        return self.cpf
    
    def getListaLivrosEmprestados(self):
        return self.lista_livros_emprestados

    def to_dict(self):
        return {
            "nome": self.nome,
            "cpf": self.cpf,
            "emprestados": [livro.titulo for livro in self.lista_livros_emprestados]
        }