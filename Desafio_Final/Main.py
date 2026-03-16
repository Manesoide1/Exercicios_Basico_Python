import Livro
import Biblioteca
import Usuario
from time import sleep
import json
import os

def salvar_estado(banco_usuarios, biblioteca):
    dados = {
        "usuarios": [u.to_dict() for u in banco_usuarios],
        "livros": [l.to_dict() for l in biblioteca.lista_livros]
    }
    with open("banco_dados.json", "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)

def carregar_estado():
    if not os.path.exists("banco_dados.json"):
        return None
    with open("banco_dados.json", "r", encoding="utf-8") as f:
        return json.load(f)

def menu_principal():
    print("="*40)
    print(f"{'SISTEMA DE BIBLIOTECA':^40}")
    print("="*40)
    print("1 - Buscar por título     5 - Emprestar")
    print("2 - Buscar por autor      6 - Devolver")
    print("3 - Buscar por ISBN       7 - Sair")
    print("4 - Disponíveis")
    print("-"*40)

class Main:
    def __init__(self):
        pass


dados_salvos = carregar_estado()

if dados_salvos:
    lista_livros_objetos = [
        Livro.Livro(l['titulo'], l['autor'], l['isbn'], l['disponibilidade'])
        for l in dados_salvos['livros']
    ]
    biblioteca = Biblioteca.Biblioteca(*lista_livros_objetos)

    banco_de_usuarios = []
    for u in dados_salvos['usuarios']:
        novo_usuario = Usuario.Usuario(u['nome'], u['cpf'])

        for titulo_emprestado in u.get('emprestados', []):
            livro_obj = biblioteca.busca_por_titulo(titulo_emprestado)
            if livro_obj:
                novo_usuario.lista_livros_emprestados.append(livro_obj)
        banco_de_usuarios.append(novo_usuario)
    print("Dados carregados com sucesso!")
else:

    usuario1 = Usuario.Usuario('Hugo', 0)
    usuario2 = Usuario.Usuario('Maria', 1)
    usuario3 = Usuario.Usuario('Rafa', 2)
    banco_de_usuarios = [usuario1, usuario2, usuario3]

    livro1 = Livro.Livro('Café com Deus Pai', 'Pedro', 111, True)
    livro2 = Livro.Livro('Armadilhas da Mente', 'Augusto Cury', 112, True)
    livro3 = Livro.Livro('Como eu era antes de voce', 'Jojo Myes', 113, True)
    biblioteca = Biblioteca.Biblioteca(livro1, livro2, livro3)

print("Por favor, insira seus dados, para que possamos dar inicio ao seu atendimento.\n")
while True:
    nome = input("Por favor, insira seu nome: ")
    cpf = int(input("Por favor, insira seu CPF: "))

    usuario = None
    erro_encontrado = False

    for cpff in banco_de_usuarios:
        if cpff.cpf == cpf:
            if cpff.nome != nome:
                print("Esse CPF já foi cadastrado com outro nome. Tente novamente.\n")
                erro_encontrado = True
                sleep(2.5)
            else:
                usuario = cpff
            break

    if erro_encontrado:
        continue

    if usuario is None:
        usuario = Usuario.Usuario(nome, cpf)
        banco_de_usuarios.append(usuario)

    break

print("\nMuito obrigado pela paciência, agora daremos início ao seu atendimento.")
sleep(2)

while True:
    menu_principal()
    resposta = input(
        'Resposta: '
    )
    
    if resposta == '1':
        print('Temos este livro no nosso acervo!'
            if biblioteca.busca_por_titulo(
                input(
                    "Qual título?\n"
                    "Resposta: "
                )
            )else 'Infelizmente não temos este livro no nosso acervo!'
        )
        
    elif resposta == '2':
        aux = biblioteca.busca_por_autor(
            input(
                "Qual autor?\n"
                "Resposta: "
            )
        )
        if aux:
            print(f'Temos esses livros deste autor no nosso acervo: {aux}')
        else:
            print('Infelizmente não temos livros deste autor.')
        
    elif resposta == '3':
        aux = biblioteca.busca_por_isbn(
            int(
                input(
                    "Qual isbn?\n"
                    "Resposta: "
                )
            )
        )
        if aux:
            print(f'Temos este livro no nosso acervo: {aux}')
        else:
            print('Infelizmente não temos este livro no nosso acervo.')

    elif resposta == '4':
        aux = biblioteca.busca_por_disponibilidade()
        if aux:
            print(f'Estes livros estão disponíveis: {aux}')
        else:
            print('Infelizmente não temos livros disponíveis no momento.')

    elif resposta == '5':
        aux = biblioteca.emprestar_livro(
            input(
                "Qual o título?\n"
                "Resposta: "
            ),
            usuario
        )
        if aux:
            print(f'Livro emprestado com sucesso! Devolva até: {aux}')
        else:
            print('Infelizmente este livro não está disponível.')
        
    elif resposta == '6':
        if biblioteca.devolver_livro(
            input(
                "Qual o título?\n"
                "Resposta: "
            ),
            usuario
        ):
            print('Livro devolvido com sucesso!')
        else:
            print('Infelizmente houve algum erro na devolução do livro.')

    elif resposta == '7':
        salvar_estado(banco_de_usuarios, biblioteca)
        print("Dados salvos com sucesso. Encerrando atendimento...")
        sleep(2.5)
        break

    sleep(2.5)
    print('\n'*25)
        