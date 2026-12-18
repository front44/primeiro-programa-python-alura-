import os

restaurantes = [{'nome':'piticos', 'categoria':'acaiteria', 'ativo':True},
                {'nome':'santaplata', 'categoria':'restaurante', 'ativo': False}, 
                {'nome':'dujuca', 'categoria':'padaria', 'ativo':True}]

def exibir_nome_do_programa():
    '''função responsavel por exibir o titulo do programa'''
    os.system("clear")
    print('𝓟𝓡𝓞𝓙𝓔𝓣𝓞 𝓢𝓐𝓑𝓞𝓡\n')

def exibir_menu():
    '''função responsavl por mostrar o menu ao usuario'''
    exibir_nome_do_programa()
    print('1. cadastrar restaurantes')
    print('2. listar restaurantes')
    print('3. Ativar/destivar restaurantes:')
    print('4. Sair:\n')

def finalizar_app():
    '''frunção que finaliza o app'''
    exibir_subtitulo("Finalizando o app")

def voltar_ao_menu_principal():
    '''funçao para retornar ao menu principal'''
    input('\ndigite uma tecla para voltar ao menu principal\n')
    main()

def opcao_invalida():
    '''funçao para informar que nao existe a opção digitada pelo usuario e retorna-lo ao menu inicial'''
    print('opção invalida!\n')
    voltar_ao_menu_principal()

def exibir_subtitulo(texto):
    '''função para exibir os subtitulos das opções selecionadas no menu pelo usuario'''
    os.system('clear')
    linha = '*' * len(texto) 
    print(linha)
    print(texto)
    print(linha)
    print()

def cadastrar_restaurante():
    '''função para cadastrar novos restaurantes no sistema'''
    exibir_subtitulo('Cadastro de novos restaurantes')
    nome_do_restaurante = input('Digite o nome do restaurante que deseja cadastrar: ')
    categoria_do_restaurante = input(f'Digite a categoria do restaurante {nome_do_restaurante}: ')
    dados_do_restaurante = {'nome':nome_do_restaurante, 'categoria':categoria_do_restaurante, 'ativo':False}
    restaurantes.append(dados_do_restaurante)
    print(f'\nnome do restaurante {nome_do_restaurante} foi cadastrado com sucesso!\n')
    voltar_ao_menu_principal()

def listar_restaurantes():
    '''função para listar os restaurantes'''
    exibir_subtitulo('Listando restaurantes')
    print( '_' * 60)
    print(f'{'Nome do restaurante'.ljust(22)} | {'Categoria'.ljust(20)} | {'status'}')   
    print( '_' * 60)
    
    for restaurante in restaurantes:
        nome_restaurante = restaurante['nome']
        categoria = restaurante['categoria']
        ativo = 'ativado' if restaurante['ativo'] else 'desativado'
        print(f'- {nome_restaurante.ljust(20)} | {categoria.ljust(20)} | {ativo}')

    voltar_ao_menu_principal()

def alternar_estado_restaurante():
    '''função para ativar e desativar restaurantes do sistema'''
    exibir_subtitulo('Alterando estado do restaurante')
    nome_restaurante = input('Digite o nome do restaurante que deseja alterar o estado: ')
    restaurante_existente = False
    
    for restaurante in restaurantes:
        if nome_restaurante == restaurante['nome']:
            restaurante_existente = True
            restaurante['ativo'] = not restaurante['ativo']
            texto = f'O restaurante {nome_restaurante} foi ativado!\n' if restaurante['ativo'] else f'o restaurante {nome_restaurante}, foi desativado!\n'
            print(texto)
    if not restaurante_existente :
        print('\nrestaurante nao encontrado')

    voltar_ao_menu_principal()
    
def escolher_opcao():
    '''função para informar as opçoes do sistema e direcionar o usuario para a opção escolhida'''
    try:
        opcao_escolhida = int(input('Escolha uma opção: '))
        print(f'Voce escolheu a opção {opcao_escolhida}')
        if opcao_escolhida == 1 :
           cadastrar_restaurante()
        elif opcao_escolhida == 2:
            listar_restaurantes()
        elif opcao_escolhida == 3:
            alternar_estado_restaurante()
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