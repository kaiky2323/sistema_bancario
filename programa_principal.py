from time import sleep
from util.interface import cabecalho, menu
from util.funcoes_banco import verificarsaldo, realizardep, banco, realizarsaque


while True:
    cabecalho('BEM VINDO A RUBRA')
    menu()
    escolha = int(input('Sua escolha: '))
    if 1 <= escolha <= 4:

        match escolha:

            case 1:
                verificarsaldo(banco)
                print('Retornando ao menu...')
                sleep(2)

            case 2:
                realizardep('Valor que deseja depositar: R$')
                print('Retornando ao menu...')
                sleep(1)

            case 3:
                realizarsaque('Valor que deseja sacar: R$')
                print('Retornando ao menu...')
                sleep(1)

            case 4:
                print('Saindo... Ate logo')
                break
    else:
        print('Opção invalida')
        sleep(2)
        continue