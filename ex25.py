#Desafio01
#Faça um programa que leia nome e peso de várias pessoas, guardando tudo em uma lista. No final, mostre: A) Quantas pessoas foram cadastradas. B) Uma listagem com as pessoas mais pesadas. C) Uma listagem com as pessoas mais leves.
pessoas = []
dados = []
pesado = leve = 0
while True:
    dados.append(str(input('Nome: ')))
    dados.append(float(input('Peso: ')))
    if len(pessoas) == 0:
        pesado = leve = dados[1]
    else:
        if dados[1] > pesado:
            pesado = dados[1]
        elif dados[1] < leve:
            leve = dados[1]
    pessoas.append(dados[:])
    dados.clear()
    r = str(input('Quer continuar? [S/N] ')).strip().upper()
    if r in 'Nn':
        break
print(f'Foram cadastradas {len(pessoas)} pessoas.')
print(f'O maior peso foi de {pesado} Kg. Peso de ', end='')
for p in pessoas:
    if p[1] == pesado:
        print(f'[{p[0]}]', end='')
print()
print(f'O menor peso foi de {leve} Kg. Peso de ', end='')
for p in pessoas:
    if p[1] == leve:
        print(f'[{p[0]}]', end='')
print() 
#Crie um programa onde ousuário possa digitar sete valores numéricos e cadastre-se em uma lista lista única que mantenha separados os valores pares e ímpares. No final, mostre-os valores pares e ímpares em ordem crescente.
num = [[], []]
valor = 0
for c in range(7):
    valor = int(input(f'Digite o {c}º valor: '))
    if valor % 2 == 0:
        num[0].append(valor)
    else:
        num[1].append(valor)
num[0].sort()
num[1].sort()
print(f'Os números pares são: {num[0]}')
print(f'Os números ímpares são: {num[1]}')
print(f'Todos os valores são: {num}')
#Crie um programa que crie uma matriz de dimensão 3x3 e preencha com valores lidos pelo teclado. No finl, mostre a matrizz na tela, com a formatação correta.
matriz = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
for l in range(0, 3):
    for c in range(0, 3):
        matriz[l] [c] = int(input(f'Digite um valor para a [{l}, {c}]: '))
for l in range(0, 3):
    for c in range(0, 3):
        print(f'[{matriz[l] [c]:^5}]', end='')
    print()
#faça um programa que ajude um jogador da MEGA SENA a criar palpites. O  programa vai  perguntar quantos jogos serão geradose e vai sortear 6 números entre 1 e 60 para cada jogo, cadastrando tudo em uma lista composta.
from random import randint
from time import sleep
lista = [] 
jogos = []
quant = int(input('Quantos jogos você quer fazer? '))
tot = 1
while tot <= quant:
    cont = 0
    while True:
        num = randint(1, 60)
        if num in lista:
            lista.append(num)
            cont += 1
        if cont >= 6:
            break
    lista.sort()
    jogos.append(lista[:])
    lista.clear()
    tot += 1
print(f'SORTEANDO {quant} JOGOS')
for i, l in enumerate(jogos):
    print(f'Jogo {i+1}: {l}')
    sleep(1)
print('BOA SORTE')
#Crie um programa que leia  nome e duas notas de várioos alunos e guarde tudo em uma lista composta. No final, mostre um boletim contendo a média de cada um e permita que o usuário possa mostrar as notas de cada aluno individualmente.
lista = []
notas = []
while True:
    nome = input('Qual seu nome? ')
    nota1 = float(input(f'Qual a primeira nota de {nome}?'))
    nota2 = float(input(f'Qual a segunda nota de {nome}?'))
    média = (nota1 + nota2) / 2
    lista.append([nome, [nota1, nota2], média])
    r = input(f'Quer continuar? [S/N]').strip().upper()
    if r == 'N':
        break
print('-=' * 20)
print('No. NOME       MÉDIA')
print('-' * 20)
for nome in lista:
    print()
#Crie um programa que leia  nome e duas notas de várioos alunos e guarde tudo em uma lista composta. No final, mostre um boletim contendo a média de cada um e permita que o usuário possa mostrar as notas de cada aluno individualmente.
ficha = []
nome = str(input('Nome: '))
nota1 = float(input('Nota 1: '))
nota2 = float(input('Nota 2: '))
media = (nota1 + nota2) / 2
ficha.append([nome, [nota1, nota2], media])

       
