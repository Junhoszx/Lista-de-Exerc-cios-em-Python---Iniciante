#Desafio01 - Crie um programa que tenha uma tupla totalmente preenchida com uma contagem por extenso, de zero até vinte. Seu programa deverá ler um número pelo teclado(ente 0 e 20) e mostá-lo por extenso.
from num2words import num2words
numeros = range(0, 21)
while True:
    num = int(input('Digite um número entre 0 e 20: '))
    if num in numeros:
        print(num2words(num, lang='pt_BR'))
    else:
        print('Número inválido!')
    resp = ' '
    while resp not in 'SN':
        resp = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
    if resp == 'N':
        break
print('FIM DO PROGRAMA')
#Desafio02 - Crie uma tupla preenchida com os 20 colocados da Tabela do Campeonato Brasileiro de Futebol, na ordem de colocação. Depois mostre: A) Apenas os 5 primeiros colocados B) Os últimos 4 colocados da tabela. C) Uma lista com os times em ordem alfabética. D) Em que posição na tabela está o time do Corinthians.
tabela = ('Corinthians' 'Bahia' 'Fluminense' 'Juventude' 'Corinthians' 'Athletico' 'Bragantino' 'Chapecoense' 'Mirassol' 'Coritiba' 'Flamengo' 'Botafogo' 'Grêmio' 'Vitória' 'Internacional' 'Cruzeiro' 'Atlético' 'Fortaleza' 'São Paulo' 'Palmeiras')
print(f'Os 5 primeiros colocados são {(tabela[0:5])}')
print(f'Os 4 últimos colocados são {(tabela[-4:])}')
print(f'Os times em ordem alfabética são {(sorted(tabela))}')
print(f'O time do Corinthians está na posição {(tabela.index('Corinthians'))}')
#Desaafio03 - Crie um programa que vai gerar cinco números aleatórios e colocar em uma tupla. Depois mostre os valores sorteados e a posição do maior e do menor valor.
import random
numeros = (random.randint(0, 100), random.randint(0, 100), random.randint(0, 100), random.randint(0, 100), random.randint(0, 100))
print(f'Os números sorteados foram {numeros}')
print(f'O maior número é {max(numeros)}')
print(f'O menor número é {min(numeros)}')
print(f'O maior número está na posição {numeros.index(max(numeros))}')
print(f'O menor número está na posição {numeros.index(min(numeros))}')
#Desafio04 - Desenvolva um programa que leia quatros valores pelo teclado e coloque-os em uma tupla. Depois mostre: A) Quantas vezes apareceu o valor 9. B) Em que posição foi digitado o primeiro valo 3. C) Quais foram os números pares.
valores = (int(input('Digite um número: ')), int(input('Digite um número: ')), int(input('Digite um número: ')), int(input('Digite um número: ')))
print(f'Você digitou os valores {valores}')
print(f'O valor 9 apareceu {valores.count(9)} vezes')
if 3 not in valores:
    print('O valor 3 não foi digitado em nenhuma posição')
else:
    print(f'O primeiro valor 3 apareceu na posição {valores.index(3)}')
print('Os valores pares digitados foram: ', end='')
for num in valores:
    if num % 2 == 0:
        print(num, end=' ')
#Desafio05 - Crie um pograma que tenha uma tupla única com nomes de produtos e seus respectivos preços, na ordem. Depois mostre uma listagem de preços na forma tabular.
produtos = ('Lápis', 1, 'Borracha', 2, 'Caneta', 3, 'Apontador', 4, 'Régua', 5, 'Caderno', 6, 'Mochila', 7, 'Estojo', 8, 'Lancheira', 9, 'Garrafa', 10)
for i in range(0, len(produtos)):
    print(f'{produtos[i]:<10} R${produtos[i+1]:>10.2f}')
#Desafio06 - Crie um programa que tenha uma tupla com várias palavras (não usar acentos). Depois disso, você deve mostrar: A) Apenas as vogais. B) As consoantes.
palavras = ('APRENDER', 'PROGRAMAR', 'PYTHON', 'CURSO', 'GRATIS', 'ESTUDAR', 'PRATICAR', 'TREINAR', 'MELHORAR', 'EVOLUIR')
for palavra in palavras:
    print(f'\nNa palavra {palavra} temos: ', end='')
    for letra in palavra:
        if letra.upper() in 'AEIOU':
            print(letra, end=' ')

