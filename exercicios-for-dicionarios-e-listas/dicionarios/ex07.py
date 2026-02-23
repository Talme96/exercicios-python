#Agora o exercício 3, o mais desafiador:
#lista com 4 funcionários com nome e salario, imprima apenas os que ganham acima da média.

def lista_funcionarios():

    funcionarios = [{'nome': 'Tales',
                     'salario': 1500},

                    {'nome': 'João Farias',
                     'salario': 5500},

                    {'nome': 'Maria',
                     'salario': 2200},

                    {'nome': 'Alice',
                     'salario': 750.50}]

    return funcionarios


def media(funcionarios):

    salario_total = 0

    for funcionario in funcionarios:
        salario_total += funcionario['salario']

    print(f'A soma dos salários de todos os {len(funcionarios)} funcionários da lista é: R${salario_total:.2f}!')

    salario_medio = salario_total /len(funcionarios)

    print(f'Já a média salarial é de R${salario_medio:.2f}!')

    return funcionarios, salario_medio


def acima_media(funcionarios, salario_medio):

    for funcionario in funcionarios:

        if funcionario['salario'] >= salario_medio:
            print(f'{funcionario['nome']} ganha R${funcionario['salario']:.2f}, recebendo acima da média!')


funcionarios = lista_funcionarios()
funcionarios, salario_medio = media(funcionarios)
acima_media(funcionarios, salario_medio)
