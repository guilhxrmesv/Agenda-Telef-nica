from interface import interface, cabecalho, linha
from time import sleep

loop = False
while not loop:
    resposta = interface()
    if resposta == 1: 
        cabecalho('LISTA COMPLETA')
    else:
        if resposta == 2:
            cabecalho ('ADICIONAR CONTATO')
        else:
            if resposta == 3:
                cabecalho ('RETIRAR CONTATO')
            else: 
                if resposta == 4:
                    cabecalho ('PROCURAR NUMERO')
                else: 
                    if resposta == 5:
                        cabecalho ('TODOS OS NOMES DOS CONTATOS')
                    else: 
                        if resposta == 6:
                            cabecalho ('ATUALIZAR UM CONTATO')
                        else:
                            linha()
                            print('Finalizando o sistema', end = '', flush = True)
                            sleep(1)
                            for n in range(3):
                                print('.', end = '', flush = True)
                                sleep(1)
                            print('\nAté logo!')
                            loop = True