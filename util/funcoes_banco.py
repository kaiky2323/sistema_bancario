from util.interface import cabecalho

banco = 0

def verificarsaldo(saldo):
    '''veirificasaldo faz uma consulta ao saldo do cliente
    '''
    cabecalho('Verificar saldo')
    print(f'Seu saldo atual é R${banco:.2f}'.replace('.', ','))


def realizardep(deposito):
    '''recebe um valor de um deposito e transfere  para a conta do usuario
    :param deposito'''

    cabecalho('Realizar deposito')
    while True:
        valor = str(input(deposito))
        if type(valor) == int or float:
            print(f'Deposito de R${valor}')
            global banco
            banco += float(valor)
            break
        else:
            print('Valor invalido')
            continue


def realizarsaque(saque):
    '''Realiza o saque verificando se o usuario
    tem o valor desejado para saque no saldo
    :param saque: valor que deseja sacar'''

    cabecalho('Realizar saque')
    global banco
    while True:
        valor = str(input(saque))
        if type(valor) == int or float:
            if banco < float(valor) or float(valor) > banco:
                print('Valor invalido')
                continue
            else:
                pass

            print(f'Saque de R${valor} ')
            banco -= float(valor)
            break
        else:
            print('Valor invalido')
            continue

