def leiaint (msg):
    loop = False
    while not loop:
        try:
            n = int(input(msg))
        except(TypeError, ValueError): 
            print('Digite um número inteiro válido.')
        except(KeyboardInterrupt):
            print('Usuário preferiu não digitar o número. ')
            return 0
        else: 
            return n

def linha():
    print('='*40)

def cabecalho(txt):
    linha()
    print(txt.center(40))
    linha()

def interface():
    loop = False
    linha()
    opcoes = {
        1: "| Mostrar lista telefonica",
        2: "| Acrescentar entrada (nome, numero)",
        3: "| Retirar entrada (nome)",
        4: "| Procurar numero",
        5: "| Mostrar todos os nomes dos contatos", 
        6: "| Atualizar contato",
        7: "| Encerrar programa"
    }
    for key, desc in opcoes.items():
        print(key, desc)
    linha()

    while not loop:
        opc = leiaint('Sua opção: ')
        if 1 <= opc <= 7:
            return opc
        print('Digite um número inteiro entre 1 e 7.')
