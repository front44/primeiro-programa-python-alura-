import os

restaurantes = ['pizza', 'sushi']

def exibir_nome_do_programa():
    print('🅂🄰🄱🄾🅁 🄴🅇🄿🅁🄴🅂🅂')

def exibir_menu():
    print('1. cadastrar restaurantes')
    print('2. listar restaurantes')
    print('3. Ativar restaurantes:')
    print('4. Sair:\n')

def finalizar_app():
    os.system("clear")
    print("Finalizando o app\n")

def opcao_invalida():
    print('opção invalida!\n')
    input('digite uma tecla para voltar ao menu principal\n')
    main()

def cadastrar_restaurante():
    os.system('clear')
    print('Cadastro de novos restaurantes\n')
    nome_do_restaurante = input('Digite o nome do restaurante que deseja cadastrar: ')
    restaurantes.append(nome_do_restaurante)
    print(f'\nnome do restaurante {nome_do_restaurante} foi cadastrado com sucesso!\n')
    input('digite uma tecla para voltar ao menu principal\n')
    os.system('clear')
    main()

def listar_restaurantes():
    os.system('clear')
    print('Listando restaurantes\n')
    for restaurante in restaurantes:
        print(f'-{restaurante}')
    input('\ndigite uma tecla para voltar ao menu principal\n')
    os.system('clear')
    main()

def escolher_opcao():
    try:
        opcao_escolhida = int(input('Escolha uma opção: '))
        print(f'Voce escolheu a opção {opcao_escolhida}')

        if opcao_escolhida == 1 :
            cadastrar_restaurante()
        elif opcao_escolhida == 2:
            listar_restaurantes()
        elif opcao_escolhida == 3:
            print('ativar restaurante')
        elif opcao_escolhida == 4:
            finalizar_app()
        else:
            opcao_invalida()
    except:
        opcao_invalida()



def main():
    exibir_nome_do_programa()
    exibir_menu()
    escolher_opcao()


if __name__ == '__main__':
    main()