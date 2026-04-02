#Crie um programa que leia vários números inteiros pelo teclado. O programa só vai parar quando o usuário digitar o valor 999, que é a condição de parada. No final, mostre quantos números foram digitados e qual foi a soma entre eles (desconsidere o flag).
n = cont = s = 0
while True:
    n = int(input('Digite um número (999 para parar.): '))
    if n == 999:
        break
    cont += 1
    s += n
print(f'A soma dos {cont} valores foi {s}! ')
#Faça um programa que mostre a tabuada de vários números, um de cada vez, para cada valor digitado pelo usuário. O programa será interrompido quando o número solicitado for negativo.
while True:
    n = int(input('Quer ver a tabuada de qual valor? '))
    if n < 0:
        break
    for c in range (1,11):
        print(f'{n} x {c:2} = {n*c}')
print('PROGRAMA TABUADA ENCERRADO. Volte sempre!')
#Faça um programa que jogue par ou  ímpar com o computador, O jogo só será interrompido quando o jogador PERDER, mostrando o total de vitórias consecutivas que ele conquistou no final do jogo.
from random import randint
while True:
    jogador = int(input('Digite um valor: '))
    computador = randint(0, 10)
    total = jogador + computador
    tipo = ' '
    while tipo not in 'PI':
        tipo = str(input('Par ou ímpar? [P/I] ')).strip().upper()[0]
    print(f'Você jogou {jogador} e o computador {computador}. Total de {total}', end = '')
    print('DEU PAR' if total %2 == 0 else 'DEU ÍMPAR')
    if tipo == 'P':
        if total %2 == 0:
            print('Você VENCEU!!')
            v += 1
        else:
            print('Você PERDEU!!')
            break
    elif tipo == 'I':
        if total %2 != 0:
            print('Você VENCEU!!')
            v += 1
        else:
            print('Você PERDEU!!')
    print('Vamos jogar novamente...')
print(f'GAMER OVER! Você venceu {v} vezes!')
#Crie um programa que leia o nome e o preço de vários produtos. O programa deverá perguntar-se o usuário vai continuar. No final, mostre: 
#a) O total gasto na compra
#b) Quantos produtos custam mais de R$ 1000,00
#c) O nome do produto mais barato
total = totmil = barato = cont = 0
nomebarato = ' '
while True:
    nome = str(input('Digite o nome do produto: '))
    preço = float(input('Preço: R$ '))
    cont += 1
    total += preço
    if preço > 1000:
        totmil += 1
    if cont == 1 or preço < barato:
        barato = preço
        nomebarato = nome
    resp = ' '
    while resp not in 'SN':
        resp = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
    if resp == 'N':
        break
print('FIM DA COMPRA')
print(f'O total gasto na compra foi de R$ {total:.2f}')
print(f'Temos {totmil} produtos custando mais de R$ 1000,00')
print(f'O produto mais barato custa R$ {barato:.2f} e é o {nomebarato}')
#Crie um programa que simula o funcionamento de um caixa eletrônico. No início, pergunte ao usuário qual será o valor a ser sacada(número inteiro) e o programa vai informar quantas cédulas de cada valor serão entregues OBS: Considere que o caixa possui cédulas de R$ 50, R$20, R$10 e R$1.
print('=' * 30)
print(f'{'BANCO CEV':^30}')
print('=' * 30)
valor = int(input('Que valor você quer sacar? R$ '))
total = valor
ced = 50
totced = 0
while True:
    if total >= ced:
        total -= ced
        totced += 1
    else:
        if totced > 0:
            print(f'Total de {totced} cédulas de R$ {ced}')
        if ced == 50:
            ced = 20
        elif ced == 20:
            ced = 10
        elif ced == 10:
            ced = 1
        totced = 0
        if total == 0:
            break
print('Volte sempre ao BANCO CEV! Tenha um ótimo dia!')
        



    