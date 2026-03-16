class Veiculo:
    def __init__(self, marca, cor):
        self.platea = marca
        self.cor = cor

    def tipo_habilitacao(self):
        pass

class Carro(Veiculo):
    def __init__(self, marca, cor):
        super().__init__(marca, cor)
        self.marca = marca
        self.cor = cor

    def tipo_habilitacao(self):
        return "B"

class Moto(Veiculo):
    def __init__(self, marca, cor):
        super().__init__(marca, cor)
        self.marca = marca
        self.cor = cor

    def tipo_habilitacao(self):
        return "A"

def main ():
    Fazer = Moto("Yamaha", "Preta")
    Ka = Carro("Ford", "Preto")

    print(Ka.tipo_habilitacao())
    print(Fazer.tipo_habilitacao())

main()