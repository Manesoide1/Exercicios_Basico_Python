def main ():
    dicionario_contatos = {
        'Hugo': '(42)98833-5775',
        'Enzo': '(11)99304-0439',
        'Ariadne': '(11)97663-2194'
    }

    while True:
        nome = input("Digite o nome do contato ou 'n' se quiser sair\n")
        if 'n' == nome:
            break
        print(f'{dicionario_contatos[nome]}\n\n')
main()