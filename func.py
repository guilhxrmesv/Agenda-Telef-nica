from time import sleep
contatos = {}

def mostrarlista():
    for nome, numero in contatos.items():
        print(f'{nome} | {numero}')
    input('\nPressione ENTER para voltar ao menu.')    

def adicionar(nome, numero):
    if nome in contatos:
        print('Esse nome já está cadastrado na sua agenda.')
        sleep(2)
    else: 
        if numero in contatos.values():
            print('Esse número já está cadastrado na sua agenda.')
            sleep(2)
        else:
            print('Contato adicionado!')
            sleep(3)
            contatos[nome] = numero

def deletar(nome):
    if nome in contatos:
        print('Contato deletado!')
        sleep(3)
        del contatos[nome]
    else: 
        print('Nome não encontado.')
        sleep(2)

def procurarnumero(nome):
    if nome in contatos: 
        print(f'{nome} | {contatos[nome]}')
        input('\nPressione ENTER para voltar ao menu.')
    else: 
        print('Nome não encontrada.')
        sleep(2)

def nomescontatos():
    for pessoas in contatos.keys():
        print(pessoas)
    input('\nPressione ENTER para voltar ao menu.')

def atualizarcontato(nomeantigo, nomenovo, numeronovo):
    if nomeantigo in contatos:
        if nomenovo in contatos: 
            print('Esse nome já existe.')
            sleep(2)
        else: 
            del contatos[nomeantigo]
            contatos[nomenovo] = numeronovo
            print('Contato atualizado com sucesso!')
            sleep(3)
    else: 
        print('Contato não encontrado.')
        sleep(2)