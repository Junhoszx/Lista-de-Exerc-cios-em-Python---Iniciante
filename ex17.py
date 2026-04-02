for c in range(0, 6):
    print('oi')
print('FIM')

i = int(input('Início: '))
f = int(input('Fim: '))
p = int(input('Passo: '))
for c in range(i, f+1, p):
    print(c)
print('FIM')

s = 0
for c in range(0,3):
    n = int(input('Digite um valor: '))
    s += n
print(f'O somatório de todos os valores foi {s}')

#Desafio 01
#Faça um programa que mostre na tela uma contagem regressiva para o estouro de fogo de artifício, indo de 10 até 0, com uma pausa de 1 segundo entre eles.
from time import sleep
print('FOGOS DE ARTIFÍCIO ESTOURANDO EM...')
for f in range(10, -1, -1):
    print(f)
    sleep(1)
print('KABUMMMMMMMMMM💥💥')

#Desafio02
#Crie um programa que mostre na tela todos os números pares que estão no intervalo entre 1 e 50
for i in range(2, 51, 2):
    print(i)

#Desafio03
#Faça um programa que calcule a soma entre todos os números ímpares que são múltiplos de três e que se encontram no intervalo de 1 até 500
total = sum(range(3, 501, 6))
print(f"A soma dos ímpares múltiplos de 3 entre 1 e 500 é {total}")

#Desafio04
#Refaça o DESAFIO 009, mostrando a tabuada de um número que o usuário escolher, só que agora utilizando um laço for
n = int(input('Digite um número para ver a tabuada: '))
for i in range(1, 11):
    print(f'{n} x {i:2} = {n * i}')


n = int(input('Digite um número: '))
for c in range(0,7):
    print(c, end=' ')
print('FIM')



