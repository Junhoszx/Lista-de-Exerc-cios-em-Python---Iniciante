# for c in range(1,10):
#     n = int(input('Digite um valor:'))
# print('FIM')

c = 1
while c < 10:
    print(c)
    c += 1
print('FIM')

n = 1
while n != 0:
    n = int(input('Digite um valor: '))
print('Fim')

n = 1
par = impar = 0
while n != 0:
    n = int(input('Digite um valor:'))
    if n == 0:
        if n % 2 == 0:
            par += 1
        else:
            impar += 1
print(f'Foram digitados {par} números pares e {impar} números ímpares')

#Desafio 01
#Faça um programa que leia o sexo de uma pessoa, mas só aceite os valores 'M' ou 'F'
#Caso esteja errado, peça digitação novamente até ter um valor válido.
sexo = str(input('Digite o sexo [M/F]: ')).strip().upper()
while sexo not in 'MF':
    sexo = str(input('Dados inválidos. Digite novamente [M/F]: ')).strip().upper()
print(f'Sexo {sexo} registrado com sucesso')

#Desafio 02
#Melhore o jogo do Desafio 028, onde o computador vai "pensar" em um número entre 0 e 10.
#O jogador vai tentar adivinhar até acertar. No final, mostre quantos palpites foram necessários.
from random import randint
computador = randint(0, 10)
print('Um número entre 0 e 10. Tente adivinhar...')
palpite = 0
tentativas = 0
while palpite != computador:
    palpite = int(input('Qual é o seu palpite? '))
    tentativas += 1
    if palpite < computador:
        print('Mais... Tente novamente')
    else:
        print('Menos... Tente novamente')
print(f'Acertou com {tentativas} tentativas')

#Desafio 03
#Crie um programa que leia dois valores e mostre um menu na tela:
v1 = int(input('Digite o primeiro valor: '))
v2 = int(input('Digite o segundo valor: '))
print('Selecione a opção')
print('''[1] somar
         [2] multiplicar
         [3] maior
         [4] novos números
         [5] sair do programa''')
opcao = int(input('Digite a opção'))
while opcao != 5:
    if opcao == 1:
        print(f'A soma entre {v1} e {v2} é {v1 + v2}')
    elif opcao == 2:
        print(f'A multiplicação entre {v1} e {v2} é {v1 * v2}')
    elif opcao == 3:
        if v1 > v2:
            print(f'O maior valor é {v1}')
        else:
            print(f'O maior valor é {v2}')
    elif opcao == 4:
        v1 = float(input('Digite o primeiro valor: '))
        v2 = float(input('Digite o segundo valor: '))
    else:
        print('Opção inválida')
    opcao = int(input('Digite a opção'))
print('Fim')

#Desafio 04
#Faça um programa que leia um número qualquer e mostre o seu fatorial. use o while
#Ex: 5! = 5 x 4 x 3 x 2 x 1 = 120
n = int(input('Digite um número: '))
fatorial = 1
while n > 0:
    fatorial *= n
    n -= 1
print(f'O fatorial de {n} é {fatorial}')



