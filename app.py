import os

restaurantes = [{'nome':'piticos', 'categoria':'acaiteria', 'ativo':True},
                {'nome':'santaplata', 'categoria':'restaurante', 'ativo': False}, 
                {'nome':'dujuca', 'categoria':'padaria', 'ativo':True}]

def exibir_nome_do_programa():
    print('🅂🄰🄱🄾🅁 🄴🅇🄿🅁🄴🅂🅂')

def exibir_menu():
    os.system("clear")
    print('1. cadastrar restaurantes')
    print('2. listar restaurantes')
    print('3. Ativar restaurantes:')
    print('4. Sair:\n')

def finalizar_app():
    exibir_subtitulo("Finalizando o app")

def voltar_ao_menu_principal():
    input('\ndigite uma tecla para voltar ao menu principal\n')
    main()

def opcao_invalida():
    print('opção invalida!\n')
    voltar_ao_menu_principal()

def exibir_subtitulo(texto):
    os.system('clear')
    print(texto)
    print()

def cadastrar_restaurante():
    exibir_subtitulo('Cadastro de novos restaurantes')
    nome_do_restaurante = input('Digite o nome do restaurante que deseja cadastrar: ')
    categoria_do_restaurante = input(f'Digite a categoria do restaurante {nome_do_restaurante}: ')
    dados_do_restaurante = {'nome':nome_do_restaurante, 'categoria':categoria_do_restaurante, 'ativo':False}
    restaurantes.append(dados_do_restaurante)
    print(f'\nnome do restaurante {nome_do_restaurante} foi cadastrado com sucesso!\n')
    voltar_ao_menu_principal()

def listar_restaurantes():
    exibir_subtitulo('Listando restaurantes')

    for restaurante in restaurantes:
        nome_restaurante = restaurante['nome']
        categoria = restaurante['categoria']
        ativo = restaurante['ativo']
        print(f'- {nome_restaurante} | {categoria} | {ativo}')

    voltar_ao_menu_principal()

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