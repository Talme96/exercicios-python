#Crie uma lista com 5 produtos, cada um com nome, preco e quantidade.
#Imprima o produto mais caro.


def lista_produtos():
    produtos = [{'nome': 'Macarrão',
                'preco': 2.50,
                'quantidade': 15},

                {'nome': 'Maçã',
                'preco': 1,
                'quantidade': 15},

                {'nome': 'Frango',
                'preco': 20,
                'quantidade': 6},

                {'nome': 'Patinho moído',
                'preco': 28,
                'quantidade': 2},

                {'nome': 'Biscoito recheado',
                'preco': 2.50,
                'quantidade': 35}]

    return produtos


def maior_preco(produtos):

    maior = 0
    for produto in produtos:

        if maior < produto['preco']:
            maior = produto['preco']

    print(f'O produto mais caro da lista custa R${maior:.2f}')


produtos = lista_produtos()
maior_preco(produtos)
