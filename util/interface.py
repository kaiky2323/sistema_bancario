def linha(tam):
    '''cria linhas ao redor de um titulo'''
    print(f'\033[31m-\033[m'*42)
    print(tam.center(42))
    print(f'\033[31m-\033[m'*42)

def cabecalho(titulo):
    '''cabecalho é usado para a criação de um titulo
    :param titulo'''
    linha(titulo)


def menu():
    '''menu: mostra um menu com as opções do banco
    '''
    print('Escolha uma operação para ser realizada\n'
          '1- Consultar saldo\n'
          '2- Realizar depósito\n'
          '3- Realizar saque\n'
          '4- Encerrar/sair\n')


