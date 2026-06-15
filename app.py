import os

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
    input('digite uma tecla para voltar ao menu principal')
    main()


def escolher_opcao():
    try:
        opcao_escolhida = int(input('Escolha uma opção: '))
        print(f'Voce escolheu a opção {opcao_escolhida}')

        if opcao_escolhida == 1 :
            print('cadastrar restaurantes')
        elif opcao_escolhida == 2:
            print('listar restaurantes')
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