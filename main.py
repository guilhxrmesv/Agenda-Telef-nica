from interface import interface, cabecalho, linha
from time import sleep
from func import *

loop = False
while not loop:
    resposta = interface()
    if resposta == 1: 
        cabecalho('LISTA COMPLETA')
        mostrarlista()
    else:
        if resposta == 2:
            cabecalho ('ADICIONAR CONTATO')
            nome = input('Nome do contato: ').strip().lower()
            numero = input('Número [(00) 91111-1111]: ').strip()
            adicionar(nome, numero)
        else:
            if resposta == 3:
                cabecalho ('RETIRAR CONTATO')
                nome = input('Nome do contato que deseja deletar: ').strip().lower()
                deletar(nome)
            else: 
                if resposta == 4:
                    cabecalho ('PROCURAR NUMERO')
                    nome = input('Nome do contato que deseja o número: ').strip().lower()
                    procurarnumero(nome)
                else: 
                    if resposta == 5:
                        cabecalho ('TODOS OS NOMES DOS CONTATOS')
                        nomescontatos()
                    else: 
                        if resposta == 6:
                            cabecalho ('ATUALIZAR UM CONTATO')
                            nomeantigo = input('Nome antigo do contato: ').strip().lower()
                            nomenovo = input('Nome novo para o contato: ').strip().lower()
                            numeronovo = input('Número novo para o contato novo: ').strip()
                            atualizarcontato(nomeantigo, nomenovo, numeronovo)
                        else:
                            linha()
                            print('Finalizando o sistema', end = '', flush = True)
                            sleep(1)
                            for n in range(3):
                                print('.', end = '', flush = True)
                                sleep(1)
                            print('\nAté logo!')
                            loop = True