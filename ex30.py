#Desafio01 Faça um programa que tenha uma função chamada área(), que recebe as dimensões de um terreno retangular (largura e comprimento) e mostre a área do terreno.
def área(larg, comp):
    a = larg * comp
    print(f'A área de um terreno {larg}x{comp} é de {a}m².')

#Programa principal
print(' Controle de Terrenos')
print('-' *20)
larg = float(input('LARGURA (m): '))
comp = float(input('COMPRIMENTO (m): '))
área(larg, comp)
