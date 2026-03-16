def main ():
    lista_notas = [9, 10, 8.5, 7.5, 2, 6.3, 4.7, 4.2, 2.2, 9.9]

    def media(lista_notas):
        total = 0
        for nota in lista_notas:
            total += nota
        return total / len(lista_notas)

    def maior_nota(lista_notas):
        maior = lista_notas[0]
        for nota in lista_notas:
            if nota > maior:
                maior = nota
        return maior

    def menor_nota(lista_notas):
        menor = lista_notas[0]
        for nota in lista_notas:
            if nota < menor:
                menor = nota
        return menor

    print(media(lista_notas))
    print(maior_nota(lista_notas))
    print(menor_nota(lista_notas))

main()