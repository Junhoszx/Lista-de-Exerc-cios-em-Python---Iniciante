pessoas = {'nome': 'Gustavo', 'sexo': 'M' , 'idade': 22}
print(f'O {pessoas['nome']} tem {pessoas['idade']} anos')

pessoas = {'nome': 'Gustavo', 'sexo': 'M' , 'idade': 22}
print(pessoas.keys())
print(pessoas.values())
for k, v in pessoas.items():
    print(f'{k} = {v}')

brasil = []
estado1 = {'uf': 'Rio de Janeiro', 'sigla': 'RJ'}
estado2 = {'uf': 'São Paulo', 'sigla': 'SP'}
brasil.append(estado1)
brasil.append(estado2)
print(brasil[0]['uf'])

estado = {}
brasil = []
for c in range(0, 3):
    estado['uf'] = input('Unidade Federativa: ')
    estado['sigla'] = input('Sigla do Estado: ')
    brasil.append(estado.copy())
for e in brasil:
    for k, v in e.items():
        print(f'O campo {k} tem valor {v}')

#Desasfio 01 - Faça um programa que leia o nome e média de um aluno, guardando também a stiuação em um dicionário. No final, mostre o conteúdo da estrutura na tela.
aluno = {}
aluno ['nome'] = str(input('nome: '))
aluno ['média'] = float(input(f'Média de {aluno['nome']}: '))
if aluno['média'] >= 7:
    aluno['situação'] = 'aprovado'
elif 5 <= aluno['média'] < 7:
    aluno['situação'] = 'recuperação'
else:
    aluno['situação'] = 'reprovado'
print('-=' * 30)
for k, v in aluno.items():
    print(f' - {k} é igual  {v}')

#Zico
jogador = {}
partidas = []
jogador['nome'] = str(input('Nome do jogador: '))
tot = int(input(f'Quantas partidas {jogador['nome']} jogou? '))
for c in range(0, tot):
    partidas.append(int(input(f'  Quantos gols na partida {c+1} ?')))
jogador['gols'] = partidas[:]
jogador['total'] = sum(partidas)
print(jogador)




