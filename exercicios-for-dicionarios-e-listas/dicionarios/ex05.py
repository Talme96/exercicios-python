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


def mais_caro(produtos):

    maior_preco = produtos[0]

    for produto in produtos:
        if maior_preco['preco'] < produto['preco']:
            maior_preco = produto

    print(f'O produto mais caro é o {maior_preco['nome']}, que custa R${maior_preco['preco']:.2f}!')

produtos = lista_produtos()
mais_caro(produtos)
