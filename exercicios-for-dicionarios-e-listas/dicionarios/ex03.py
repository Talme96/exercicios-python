#No mesmo exercício 2, calcule e imprima a média geral da turma.


def dados():
    nomes_notas = [{'nome': 'Tales',
                    'nota': 9},
                   {'nome': 'Maria',
                    'nota': 5},
                   {'nome': 'João',
                    'nota': 6.7}]

    return nomes_notas


def ler_notas(nomes_notas):

    nota_total = 0

    for aluno in nomes_notas:

        if aluno['nota'] >= 6:
            print(f'{aluno['nome']} passou com nota {aluno['nota']}!')
        else:
            print(f'{aluno['nome']} foi reprovado, pois tirou nota {aluno['nota']}.')

        nota_total += aluno['nota']

    media = nota_total / len(nomes_notas)

    print(f'A nota dos {len(nomes_notas)} alunos somadas foi {nota_total}.')
    print(f'A média da nota dos {len(nomes_notas)} foi {media:.2f}!')


nomes_notas = dados()
ler_notas(nomes_notas)
