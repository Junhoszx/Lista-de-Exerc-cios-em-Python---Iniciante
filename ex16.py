#MUNDO 2
from time import sleep


nome = str(input('Qual é seu nome? '))
if nome == 'Junho':
    print('Que nome maravilhoso!')
elif nome == 'Jeff':
    print('Que nome bonito gordinho')
else:
    print('Seu nome é bem normal')
print(f'Tenha um bom dia {nome}!')

#Desafio 1
#Escreva um programa para aprovar o empréstimo bancário para a compra de uma casa. 
#O programa vai perguntar o valor da casa, o salário
#do comprador e em quantos anos ele vai pagar
#calcule o valor da prestação mensal, sabendo que ela nao pode exceder
#30% do salário ou entao o emprestimo sera negado
casa = float(input('Qual o valor do imóvel? '))
s = float(input('Qual o valor do seu salário? '))
a = int(input('Em quantos anos você quer parcelar para realizar o pagamento? '))
vm = casa / a
l = 30/100 * s
prestações = casa / (a * 12)
if vm > l:
    print('Infelizmente com seu salário você não pode financiar essa casa ')
    print(f'Para pagar uma casa de R$ {casa:.2f} em {a} anos a prestação será de R$ {prestações:.2f} ')
elif vm == l:
    print('Parabéns, você conseguiu aprovar o financiamento!')
    print(f'Para pagar uma casa de R$ {casa:.2f} em {a} anos a prestação será de R$ {prestações:.2f} ')
else:
    print('Parabéns você conseguiu aprovar o financimento!')
    print(f'Para pagar uma casa de R$ {casa:.2f} em {a} anos a prestação será de R$ {prestações:.2f} ')

#Desafio 2
#Escreva um programa que leia um número inteiro qualquer 
# e peça para o usuário escolher qual será a base de conversão:
# 1 para binário
# 2 para octal
# 3 para hexadecimal
num = int(input('Escreva um número: '))
print('PROCESSANDO...')
sleep(2)
print('Você quer ele na forma binária, octal ou hexadecimal? ')
print(' 1 para binário, 2 para octal e 3 para hexadecimal')

opcao = int(input('Digite sua escolha, (1, 2 ou 3): '))

if opcao == 1:
    print(f'Seu número na forma binária é: {bin(num)[2:]}')
elif opcao == 2:
    print(f'Seu número na forma octal é {oct(num)[2:]}')
else:
    print(f'Seu número na forma hexadecimal é {hex(num)[2:]}')

#Desafio 3
#Escreva um programa que leia dois números inteiros e compare-os mostrando na tela uma mensagem:
# o primeiro valor é maior
# o segundo valor é maior
# não existe valor maior, os dois são iguais
v1 = int(input('Escreva o primeiro número: '))
v2 = int(input('Escreva o segundo número: '))
if v1 > v2:
    print(f'O número {v1} é maior que o número {v2}')
elif v1 < v2:
    print(f'O número {v2} é maior que o número {v1}')
else:
    print(f'Não existe número maior, ambos são iguais')

#Desafio 4
# Faça um programa que leia o no de nascimento de um jovem e informe, de acordo com sua idade:
# Se ele ainda vai se alistar ao serviço militar
# Se é a hora de se alistar
# Se já passou do tempo do alistamento.
# Meu programa também deverá mostrar o tempo que falta ou que passou do prazo
from datetime import date
atual = date.today().year
nasc = int(input('Qual seu ano de nascimento? '))
idade = atual - nasc
print(f'Quem nasceu em {nasc} tem {idade} anos em {atual}')
if idade == 18:
    print('Você tem que se alistar IMEDIATAMENTE!')
elif idade < 18:
    saldo = 18 - idade 
    print(f'Ainda faltam {saldo} anos para o alistamento.')
    ano = atual + saldo
    print(f'Seu alistamento será em {ano}')
elif idade > 18:
    saldo = idade - 18
    print(f'Você já deveria ter se alistado ha {saldo} anos.')
    ano = atual - saldo
    print(f'Seu alistamento foi em {ano}')




# Crie um programa que leia duas notas de um aluno e calcule sua média, mostrando uma mensagem no final
# de acrodo com a média atingida:
m1 = float(input('Qual sua primeira média? '))
m2 = float(input('Qual sua segunda média? '))
mf = (m1 + m2) / 2
if mf < 5:
    print('REPROVADO!')
elif 5.0 <= mf < 7.0:
    print('RECUPERAÇÃO!')
else:
    print('APROVADO!')

# A confederação Nacional de Natação precisa de um programa que leia o ano de nascimento
# de um atleta e mostre sua categoria, de acordo com a idade
from datetime import date
ano = int(input('Qual sua data de nascimento? '))
atual = date.today().year 
idade = atual - ano
print(f'Você tem {idade} anos!')
if idade <= 9:
    print('Você faz parte da categoria MIRIM!')
elif 9 < idade <= 14:
    print('Você faz parte da categoria INFANTIL!')
elif 14 < idade <= 19:
    print('Você faz parte da categoria JÚNIOR!')
elif 19 < idade <= 25:
    print('Você faz parte da categoria SÈNIOR!')
else:
    print('Você faz parte da categoria MASTER!')

# Refaça o DESAFIO 35 dos triângulos, acrescentando o reurso de mostrar que
# tipo de triângulo será formado:
#Equilátero : todos os lados iguais
#Isósceles: dois lados iguais
#Escaleno: todos os lados diferentes
r1 = float(input('Digite o primeiro segmento: '))
r2 = float(input('Digite o segundo segmento: '))
r3 = float(input('Digite o terceiro segmento: '))

if r1 < r2 + r3 and r2 < r1 + r3 and r3 < r1 + r2:
    print('Os segmentos acima PODEM formar triângulos!')
    if r1 == r2 == r3:
       print('Este triângulo é equilátero, todos os lados são iguais!')
    elif r1 == r2 or r1 == r3 or r2 == r3:
       print('Este triângulo é isósceles, só possui dois lados iguais')
    else:
       print('Este triângulo é escaleno, todos os lados são diferentes!')
else:
    print('Os segmentos acima NÃO podem formar triângulos!')

# Desenvolva uma lógica que leia o peso e a altura de uma pessoa, calcule seu IMC
# e mostre seus status, de acordo com a tabela abaixo:
#Abaixo de 18.5: Abaixo do peso
#Entre 18.5 e 25: Peso ideal
#25 até 30: Sobrepeso
#30 até 40: Obesidade
#Acima de 40: Obesidade mórbida
p = float(input('Digite seu peso: '))
a = float(input('Digite sua altura: '))
imc = p / (a * a)
print(f'O seu IMC é de {imc:.1f}')
if imc < 18.5:
    print('Abaixo do peso')
elif 18.5 <= imc <= 25:
    print('Peso ideal')
elif 25 <= imc <= 30:
    print('Sobrepeso')
elif 30 <= imc <= 40:
    print('Obesidade')
else: 
    print('Obesidade mórbida')

# Elabora um programa que calcule o valor a ser pago pro um produto,
# considerando o seu preço normal e condição de pagamento:
# à vista dinheiro / cheque: 10% de desconto
# à vista no cartão: 5% de desconto
# em até 2x no cartão: preço normal
# 3x ou mais no cartão: 20% de juros
from time import sleep
vp = float(input('Digite o valor do produto: '))
print('''Qual seria a forma de pagamento: 
[1] à vista dinheiro/cheque 
[2] à vista no cartão 
[3] 2x no cartão
[4] 3x ou mais no cartão''')
print('PROCESANDO...')
sleep(2)
opção = int(input('Qual é a opção? '))
if opção == 1:
    total = vp - (vp * 10/100)
elif opção == 2:
    total = vp - (vp * 5/100)
elif opção == 3:
    total = vp
    parcela = total / 2
    print(f'Sua compra será parcelada em 2x de R$ {parcela:.2f} SEM JUROS!')
elif opção == 4:
    total = vp + (vp * 20/100)
    totparc = int(input('Quantas parcelas? '))
    parcela = total / totparc
    print(f'Sua compra será parcelada em {totparc} de R$ {parcela:.2f} COM JUROS! ')
else:
    total = 0
    print('OPÇÃO INVÁLIDA de pagamento. Tente novamente!')
print(f'Sua compra de R$ {vp:.2f} vai custar R$ {total:.2f} no final')


# Crie um programa que faça o computador jogar Jokenpô com você
from random import randint
print("Escolha: 1 = Pedra | 2 = Papel | 3 = Tesoura")

opcoes = ["Pedra", "Papel", "Tesoura"]

jogador = int(input("Sua escolha (1, 2 ou 3): "))

if jogador not in [1, 2, 3]:
    print("Escolha inválida!")
else:
    computador = randint(1, 3)
    
    print(f"Você escolheu: {opcoes[jogador-1]}")
    print(f"Computador escolheu: {opcoes[computador-1]}")
    
    if jogador == computador:
        print("Empate!")
    elif (jogador == 1 and computador == 3) or \
         (jogador == 2 and computador == 1) or \
         (jogador == 3 and computador == 2):
        print("Você venceu!")
    else:
        print("Computador venceu!")
