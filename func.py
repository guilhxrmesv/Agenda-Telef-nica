contatos = {}

def mostrarlista():
    for nome, numero in contatos.items():
        print(f'{nome} | {numero}')

def adicionar(nome, numero):
    if nome in contatos:
        print('Esse nome já está cadastrado na sua agenda.')
    else: 
        if numero in contatos.values():
            print('Esse número já está cadastrado na sua agenda.')
        else:
            contatos[nome] = numero

def deletar(nome):
    if nome in contatos:
        del contatos[nome]
    else: 
        print('Nome não encontado.')

def procurarnumero(nome):
    if nome in contatos: 
        print(f'{nome} | {contatos[nome]}')
    else: 
        print('Nome não encontrada.')

def nomescontatos():
    for pessoas in contatos.keys():
        print(pessoas)

def atualizarcontato(nomeantigo, nomenovo, numeronovo):
    if nomeantigo in contatos:
        if nomenovo in contatos: 
            print('Esse nome já existe.')
        else: 
            del contatos[nomeantigo]
            contatos[nomenovo] = numeronovo
            print('Contato atualizado com sucesso!')
    else: 
        print('Contato não encontrado.')