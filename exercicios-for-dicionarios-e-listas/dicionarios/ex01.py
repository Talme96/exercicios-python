#Crie um dicionário com os dados de um produto (nome, preço, quantidade) e
#imprima cada informação com for

def ler_produtos():
    produtos = {'Nome': 'Peito de frango',
                'preco': 20,
                'quantidade': 12
               }

    for chave, valor in produtos.items():
        print(f'{chave} : {valor}')


ler_produtos()
