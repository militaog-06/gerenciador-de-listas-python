'''
Faça uma lista de compras com listas
O usuário deve ter a possibilidade de
inserir, apagar e listar valores da sua lista
Não permita que o programa quebre com
erros de índices inexistentes na lista.
'''
import os 

lista = []


while True:

    opcao = input(
        'Selecione uma opção abaixo: \n'
        '[i]nserir\n'
        '[a]pagar\n'
        '[l]istar\n'
        '[s]air\n'
        'Sua opção: '
    ).lower()

    if opcao == 'i':
        os.system('cls')
        item = input('O que voce deseja inserir ?: ').lower()
        lista.append(item)
        print('Item adicionado! ')

    elif opcao == 'a':
        excluir = input('O que voce deseja excluir ?: ').lower()

        if excluir in lista:
            lista.remove(excluir)
            print('Voce excluiu esse item da lista.')
        else:
            print('Esse item nao possui na lista.')
                
    elif opcao == 'l':
        os.system('cls')
        print('\nSeus itens listados:')

        if len(lista) == 0:
            print('Voce nao possui nada para listar!')

        for item in lista:
            print(f'-{item}')

    elif opcao == 's':
        print('Programa encerrado!')
        break

    else:
        print('Seleciona uma opção valida!')

