#Modularização: Módulos e Pacotes, ainda sem ele
def fatorial(n):
    f = 1
    for c in range(1, n+1):
        f *= c
    return f

def dobro(n):
    return n * 2

def triplo(n):
    return n * 3

num = int(input('Digite um valor: '))
fat = fatorial(num)
print(f'O fatorial de {num} é {fat}')

#Modularização, guardar todas as funções (def) em um módulo chamado uteis.py e deixar o programa principal sozinho, assim reduzindo o tamanho dele.
import uteis_ex33
num = int(input('Digite um valor: '))
fat = uteis_ex33.fatorial(num)
print(f'O fatorial de {num} é {fat}')  