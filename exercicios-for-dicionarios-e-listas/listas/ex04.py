#crie uma lista com 5 números e calcule a média

def media_lista():
    numeros = [15, 21, 6, 3, 2.5]
    total = 0

    for numero in numeros:
        total += numero

    media = total / len(numeros)

    print(f'A soma dos números da lista é {total}')
    print(f'A média dos números da lista é {media}.')


media_lista()
