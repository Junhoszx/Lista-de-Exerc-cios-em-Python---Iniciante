help(print)
print(input.__doc__)

def contador(i, f, p):
    """_summary_

    Definições:
        i (início): onde começa o contador
        f (fim): onde termina o contador
        p (passo): de quantos em quantos números vão ser pulado, ex: 2 em 2, 1 em 1 ...
        retorno: sem retorno ainda
    """
    c = i
    while c <= f:
        print(f'{c}', end='..')
        c+= p
    print('FIM!')
contador (2, 10, 2)

help(contador)

#Parâmetros opcionais (primeiro ex sem ele, com erro)
def somar(a, b, c):
    s = a + b + c
    print(f'A soma vale {s}')

somar(2, 5, 10)
somar(8, 4)

#Parâmetros opcionais (com ele, sem erro)
def somar(a, b, c = 0):
    s = a + b + c
    print(f'A soma vale {s}')

somar(4, 9 ,2)
somar(3, 5)

#Parâmetros opcionais #2 (com ele, sem erro)
def somar(a = 0, b = 0, c = 0):
    """
    Args:
        a (int, opcional): sem problema em receber 0 como opção, ocasionalmente não irá ter erros
        b (int, opcional): sem problema em receber 0 como opção, ocasionalmente não irá ter erros
        c (int, opcional): sem problema em receber 0 como opção, ocasionalmente não irá ter erros
    """
    s = a + b + c
    print(f'A soma vale {s}')
   
somar(2, 3, 5)
somar(8, 7)
somar()