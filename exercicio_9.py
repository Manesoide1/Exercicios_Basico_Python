from time import sleep

class Produto:
    def __init__(self, nome, valor, estoque):
        self.valor = valor
        self.nome = nome
        self.estoque = estoque

    def getNome(self):
        return self.nome

    def getValor(self):
        return self.valor

    def getEstoque(self):
        return self.estoque

    def setNome(self, nome):
        self.nome = nome

    def setValor(self, valor):
        self.valor = valor

    def setEstoque(self, estoque):
        self.estoque = estoque

    def vender(self, saldo):
        if self.getEstoque() == 0:
            print('Estamos sem estoque no momento.')
        else:
            self.setEstoque(self.getEstoque() - 1)
            saldo = saldo - self.getValor()
            print("Produto encontrado e comprado com sucesso!\n")
        sleep(2)
        return saldo

    def repor(self):
        qtd = int(input('Quantas unidades deseja repor?\n'))
        self.setEstoque(self.getEstoque() + qtd)
        print('Produto reposto com sucesso!\n')
        sleep(2)

    def info(self):
        print(
            f'Produto encontrado com sucesso!\n'
            f'Preço: R${self.getValor()} e Estoque: {self.getEstoque()}Un.\n'
        )

def main ():
    global preco
    produto1 = Produto("Iphone", 100, 10)
    produto2 = Produto("Android", 20, 50)

    lista_produtos = [produto1, produto2]

    saldo = 1000

    print('Estes são os produtos que temos em estoque no momento:')
    for i in lista_produtos:
        print(f'{i.getNome()}, {i.getEstoque()}Un. -> R${i.getValor()}')

    while True:
        resposta = input(
            'O que deseja fazer?\n'
            '1 - Comprar produto\n'
            '2 - Repor estoque\n'
            '3 - Exibir info do produto\n'
            '4 - Sair\n'
            f'Seu saldo é: R${saldo}\n'
        )

        if resposta == '1':
            resposta = input('Qual produto?\n')
            achou = False
            for i in lista_produtos:
                if resposta == i.getNome():
                    achou = True
                    saldo = i.vender(saldo)
            if not achou:
                print('Produto não existe!\n')
                sleep(2)

        elif resposta == '2':
            resposta = input('De qual produto?\n')
            achou = False
            for i in lista_produtos:
                if resposta == i.getNome():
                    achou = True
                    i.repor()
            if not achou:
                print('Produto não existe!\n')
                sleep(2)

        elif resposta == '3':
            resposta = input('De qual produto?\n')
            achou = False
            for i in lista_produtos:
                if resposta == i.getNome():
                    achou = True
                    i.info()
                    sleep(2)
            if not achou:
                print('Produto não existe!\n')
                sleep(2)

        elif resposta == '4':
            break

        else:
            print('Resposta invalida!')
            sleep(2)

main()