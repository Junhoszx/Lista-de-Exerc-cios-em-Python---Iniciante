from math import trunc
num = float(input('Digite um número: '))
parte_inteira = trunc(num)
print(f'A parte inteira deste número é {parte_inteira}')

import math
co = float(input('Digite o valor do cateto oposto: '))
ca = float(input('Digite o valor do cateto adjacente: '))
h = math.sqrt(co**2 + ca**2) 
print(f'O valor da hipotenusa é {h}')
# poderia ser também h = (co**2 + ca**2) ** (1/2)

import math
angulo = float(input('Digite o valor do ângulo: '))
rad = math.radians(angulo)
seno = math.sin(rad)
cos = math.cos(rad)
print(f'Seno: {seno:.2f}')
print(f'Cosseno: {cos:.2f}')

import random
a1 = input('Digite o nome do aluno 1: ')
a2 = input('Digite o nome do aluno 2: ')
a3 = input('Digite o nome do aluno 3: ')
a4 = input('Digite o nome do aluno 4: ')

alunos = [a1, a2, a3, a4]
escolhido = random.choice(alunos)

print(f'O aluno escolhido foi {escolhido}')

import random
a1 = input('Digite o nome do aluno 1: ')
a2 = input('Digite o nome do aluno 2: ')
a3 = input('Digite o nome do aluno 3: ')
a4 = input('Digite o nome do aluno 4: ')
lista = [a1, a2, a3, a4]
random.shuffle(lista)
print(f'A ordem de apresentação será {lista}')

import pygame
pygame.init()
pygame.mixer.music.load('ex10.mp3')
pygame.mixer.music.play()
pygame.event.wait()
