#Crie uma lista com 10 números quaisquer
#e imprima apenas os que forem maiores que 5


def lista_numeros():
    numeros = [1, 6, 3, 2, 1, 9, 18, 26, 35, 7]
    for numero in numeros:
        if numero > 5:
            print(numero)


lista_numeros()
