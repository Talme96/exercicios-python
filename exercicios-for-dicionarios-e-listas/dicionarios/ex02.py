#Crie uma lista com 3 dicionários, cada um representando um aluno com nome e nota.
#Imprima o nome de cada aluno e se ele foi aprovado (nota >= 6) ou reprovado.

def ler_notas():

    notas = [{'nome': 'Tales',
             'nota': 6},

            {'nome': 'José',
             'nota': 4.5},

            {'nome': 'Maria',
             'nota': 9}
            ]


    for aluno in notas:
        if aluno['nota'] >=6:
            print(f'{aluno['nome']} foi aprovado com a nota {aluno['nota']}!')
        else:
            print(f'{aluno['nome']} foi reprovado com a nota {aluno['nota']}!')


ler_notas()
