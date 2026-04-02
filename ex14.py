nome = str(input('Qual é seu nome? '))
if nome == 'Gustavo':
    print('Que nome lindo você tem!')
else:    
    print('Seu nome é tão normal!')
print(f'Bom dia, {nome}!')

n1 = float(input('Digite a primeira nota: '))
n2 = float(input('Digite a segunda nota: '))
m = (n1 + n2) / 2
print(f'A sua média foi {m:.1f} ')
if m >= 6.0:
    print('Ótima nota garotinho!')
else:
    print('Péssima nota, estude mais!')
print('Bons estudos!')

# escreva um programa que faça o computador "pensar em um número"
# inteiro entre 0 e 5 e peça para o usuário tentar descobrir qual foi o
# o número escolhido pelo computador

import random

computador = random.randint(0, 5)
usuario = int(input('Tente adivinhar o número inteiro entre (0,5): '))

if usuario == computador:
    print('Parabéns você acertou')
else:
    print('Poxa, você errou')
    print(f'O número era {computador}')

# Escreva um programa que leia a velocidade de um carro. 
# se ele ultrapassar 80Km/h, mostre uma mensagem dizendo que ele foi multado
# A multa vai custar R$ 7,00 por cada Km do limite.

velocidade = float(input('Qual velocidade do carro em Km? '))
multa = (velocidade - 80) * 7.0

if velocidade > 80:
    print(f'Você tomou uma multa no valor de R$ {multa:.2f} por ter ultrapassado o limite máximo de 80Km/h')
else:
    print('Está dentro do limite de 80Km/h')
print('Tenha um bom dia e uma ótima viagem!')


# Crie um programa que leia um número inteiro se ele é par ou ímpar

num = int(input('Digite um número: '))
p = num % 2 == 0 
i = num % 2 != 0 
if p:
    print(f'{num} é par!')
else:
    print(f'{num} é ímpar!')


# Desenvolva um programa que pergunte a distância de uma viagem em km.
# calcule o preço da passagem, cobrando R$ 0,50 por Km para viagens de até 200km e R$ 0,45 para viagens mais longas.

distancia = float(input('Qual a distância da viagem?  '))
km = distancia * 0.50
km2 = distancia * 0.45

if distancia <= 200:
    print(f'O valor da viagem ficou no total de R$ {km} saindo a R$ 0,50 por Km')
else:
    print(f'O valor da viagem ficou no total de R$ {km2} saindo a R$ 0,45 por Km')


# Faça um programa que leia um ano qualquer e mostre se ele é bissexto

ano = int(input('Que ano quer analisar? '))
if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0:
    print(f'O {ano} é BISSEXTO')
else:
    print(f'O {ano} não é BISSEXTO') 

# Faça um programa que leia três números e mostre qual é o maior e qual é o menor
a = int(input('Primeiro valor: '))
b = int(input('Segundo valor: '))
c = int(input('Terceiro valor: '))
#verificando quem é menor
menor = a
if b < a and b < c:
    menor = b
if c <a  and c < b:
    menor = c
#verificando quem é maior
maior = a
if b > a and b > c:
    maior = b
if c > a and c > b:
    maior = c
print(f'O menor valor digitado foi: {menor}')
print(f'O maior valor digitado foi: {maior}')
# Escreva um programa que pergunte o salário e de um funcionário e calcule o valor de seu aumento
# Para salários superiores a R$ 1.250,00, calcule um aumento de 10%
# Para os inferiores ou iguais, o aumento é de 15%
s = float(input('Qual é o salário do funcionário? '))
sup = s + (10/100) * s
inf = s + (15/100) * s
if s >= 1250.00:
    print(f'Quem ganhava R$ {s:.2f} passa a ganhar R$ {sup:.2f} agora')
else:
    print(f'Quem ganhava R$ {s:.2f} passa a ganhar R$ {inf:.2f} agora')
# Desenvolva um programa que leia o comprimento de três retas e diga ao usuário
# se elas podem ou não formar um triângulo
r1 = float(input('Primeiro segmento: '))
r2 = float(input('Segundo segmento: '))
r3 = float(input('Terceiro segmento: '))
if r1 < r2 + r3 and r2 < r1 + r3 and r3 < r1 + r2:
    print('Os segmentos acima podem formar triângulo!')
else:
    print('Os segmentos acima não podem formar triângulo!')

