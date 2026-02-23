#crie uma lista com 5 números e calcule a média

#Nomes numerados

def lista_nomes():
    nomes = ['Tales', 'José', 'Elber', 'Maria', 'João']

    for contador, nome in enumerate(nomes, start = 1):
        print(contador, nome, end = ' ')


lista_nomes()
