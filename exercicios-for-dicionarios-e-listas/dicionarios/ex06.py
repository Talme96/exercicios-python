#No mesmo estoque, calcule o valor total do estoque de cada produto
#(preco x quantidade) e imprima o total geral.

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

    print(f'O produto mais caro da lista é {maior_preco['nome']}, que custa R${maior_preco['preco']:.2f}!\n')


def soma_produtos(produtos):
    valor_total = 0

    for produto in produtos:
        valor_produto = produto['preco'] * produto['quantidade']
        valor_total += valor_produto

        print(f'Produdo: {produto['nome']} | Valor unitário: R${produto['preco']:.2f} | Quantidade em estoque: {produto['quantidade']} unidade(s) | Valor total do estoque: R${produto['preco'] * produto['quantidade']:.2f}')

    print(f'\nO valor total do seu estoque é R${valor_total:.2f}!')


produtos = lista_produtos()
mais_caro(produtos)
soma_produtos(produtos)
