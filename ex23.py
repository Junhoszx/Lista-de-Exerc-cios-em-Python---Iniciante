valores = []
valores.append(2)
valores.append(5)
valores.append(9)

for c, v in enumerate(valores):
    print(f'Na posição {c} encontrei o valor {v}')
print('Cheguei ao final da lista')

#Faça um programa que leia 5 valores numéricos e guarde-os em uma lista. No final, mostre qual foi o maior e o menor valor digitado e os suas respectivas posições na lista.
valores = []
for c in range(0, 5):
    valores.append(int(input(f'Digite um valor para a posição {c}: ')))
print(f'O maior valor é {max(valores)} nas posições {valores.index(max(valores))}')
print(f'O menor valor é {min(valores)} nas posições {valores.index(min(valores))}')
#Crie um programa onde o usuário possa digitar vários valores númericos e cadaste-os em umaa lista. Caso o número já exista lá dentro, ele não será adicionado. No final, mostre todos os valores únicos em ordem crescente.
valor = []
while True:
    v = int(input('Digite um valor: '))
    if v not in valor:
        valor.append(v)
        print('Valor adicionado com sucesso...')
    else:
        print('Valor duplicado, não adicionado')
    r = str(input('Quer continuar? [S/N]: ')).strip().upper()
    if r == 'Nn':
        break
print(f'Os valores digitados em ordem crescente são: {sorted(valor)}')
#Crie um programa onde o usuário possa digitar cinco valores numéricos e cadastre-os em uma lista, já na posição correta de inserção (sem usar o sort()). No final, mostre a lista ordenada.
valores = []
for c in range(0, 5):
    n = int(input('Digite um valor: ')) 
    if c == 0 or n > valores[-1]:
        valores.append(n)
        print('Adicionado ao final da lista')
    else:
        pos = 0
        while pos < len(valores):
            if n <= valores[pos]:
                valores.insert(pos, n)
                print(f'Adicionado na posição {pos}')
                break
            pos += 1
print(f'Os valores digitados em ordem crescente são: {valores}')
#Crie um programa que vai ler vários números e colocar em uma lista. Depois disso, mostre: A) Quantos números foram digitados. B) A lista de valores ordenada de forma decrescente. C) Se o valor 5 foi digitado e em que posição. Meu código
valores = []
while True:
    v = int(input('Digite um valor: '))
    r = str(input('Quer continuar? [S/N] ')).strip().upper()
    if r == 'Nn':
        break
    print(f'Foram digitados {len(valores)} números')
    print(f'Os valores em ordem decrescente são: {sort(valores, reverse:True)} ')
    if 5 in valores:
        print('O 5 já foi digitado!')
        print(f'A posição do 5 é {valores.index(5)}')
    else:
        print('O 5 não foi digitado!')
#Outro exemplo
valores = []
while True:
    valores.append(int(input('Digite um valor: '))) 
    r = str(input('Quer continuar? [S/N] ')).strip().upper()
    if r == 'Nn':
        break
    print(f'Foram digitados {len(valores)} números')
    valores.sort(reverse=True)
    print(f'Os valores em ordem decrescente são: {valores}')
    if 5 in valores:
        print('O 5 faz parte da lista!')
        print(f'A posição do 5 é {valores.index(5)}')
    else:
        print('O 5 não faz parte da lista!')
#Crie um programa que vai ler vários números e colocar em uma lista. Depois disso, crie duas listas extras que vão conter apenas os valores pares e os valores ímpares digitados, respectivamente. Ao final, mostre o conteúdo das três listas geradas.
valores = []
pares = []
ímpares = []
while True:
    n = int(input('Digite um valor: '))
    valores.append(n)
    if n % 2 == 0:
        pares.append(n)
    else:
        ímpares.append(n)
    r = str(input('Quer continuar? [S/N] ')).strip().upper()
    if r == 'Nn':
        break
print(f'Os valores pares digitados foram: {pares}')
print(f'Os valores ímpares digitados foram: {ímpares}')
print(f'Os valores digitados foram: {valores}')
#Cire um programa onde o usuário ddigite uma expressão qualquer que use parênteses. Seu programa vai analisar se a expressão está com os parênteses abertos e fechados na ordem correta.
expressão = str(input('Digite uma expressão: '))
pilha = []
for simbolo in expressão:
    if simbolo == '(':
        pilha.append(simbolo)
    elif simbolo == ')':
        if len(pilha) > 0:
            pilha.pop()
        else:
            pilha.append(simbolo)
if len(pilha) == 0:
    print('Sua expressão está válida!')
else:
    print('Sua expressão está inválida!')


