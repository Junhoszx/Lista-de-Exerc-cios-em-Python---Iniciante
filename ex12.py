# Crie um programa que leia o nome completo de uma pessoa e mostre:
# o nome com todas as letras maiúsculas
# o nome com todas as letras minúsculas
# quantas letras ao todo (sem considerar espaços)
# quantas letras tem o primeiro nome

nome = str(input('Digite seu nome: ')).strip()
frase = nome
frase1 = frase.upper()
frase2 = frase.lower()
frase3 = len(nome) - nome.count(' ')
frase4 = frase.replace(' ','')
print(frase1)
print(frase2)
print(frase3)
print(frase4)

# Faça um programa que leia um número de 0 a 9999 e mostre
# na tela cada um dos dígitos separados

# metodo com string
numeros = input('Digite um número: ')
if numeros.isdigit() and len(numeros) <= 4:
    numeros = numeros.zfill(4)
    print(f'Unidade: {numeros[3]}')
    print(f'Dezena: {numeros[2]}')
    print(f'Centena: {numeros[1]}')
    print(f'Milhar: {numeros[0]}')
else:
    print('Permitido apenas números com no máximo 4 dígitos')

# metodo com matématica
# “Eu removo os dígitos da direita até chegar no que eu quero,
# depois pego o resto por 10."
num = int(input('Digite um número: '))
if 0 <= num <= 9999:
    unidade = num % 10
    dezena = (num//10) % 10
    centena = (num//100) % 10
    milhar = (num//1000) % 10
    print(f'Unidade: {unidade}')
    print(f'Dezena: {dezena}')
    print(f'Centena: {centena}')
    print(f'Milhar: {milhar}')
else:
    print('Permitido apenas números com no máximo 4 dígitos')

# crie um programa que leia o nome de uma cidade e diga se ela começa ou não com o nome 'Santo'.

# metodo 1
cidade = input('Digite o nome de sua cidade: ').strip()
if cidade[:5].capitalize() == 'Santo':
    print('Começa com Santo')
else:
    print('Não começa com Santo')   

# metodo2
cid = str(input('Digite qual cidade nasceu: ')).strip()
print(cid[:5].upper()== 'SANTO')


# crie um programa que leia o nome de uma pessoa e diga se ela tem silva no nome 

nome = str(input('Digite seu nome: ')).strip().title()
if 'Silva' in nome:
    print('Tem Silva em seu nome')
else:
    print('Não tem Silva em seu nome')


# crie um programa que leia uma frase pelo teclado e mostre:

frase = str(input('Digite uma frase: ')).upper().strip()
print(f'A letra A aparece {frase.count('A')} vezes na frase. ')
print(f'A primeira letra A apareceu na posição {frase.find('A')+1}')
print(f'A última letra A apareceu na posição {frase.rfind('A')+1}')

# crie um programa que leia o primeiro e nome de uma pessoa

n = str(input('Digite seu nome completo: ')).strip()
nome = n.split()
print(f'Seu primeiro nome é {nome[0]}')
print(f'Seu último nome é {nome[-1]}')
