#funções
def mostraLinha():
    print('----------------------')

#outro exemplo...
def mensagem(msg):
    print('------------------')
    print(msg)
    print('------------------')

mensagem('SISTEMA DE ALUNOS')

#outro ex dnv
def título(txt):
    print('-' * 30)
    print(txt)
    print('-' * 30)

#programa principal
título(' Curso em Vídeo ')

#outro ex
def soma(a, b):
    s = a + b
    print(s)

#programa principal
soma(4, 5)
soma(8, 9)
soma(2, 1)

#ex outro
def soma(a, b):
    print(f'A = {a} e B = {b}')
    s = a + b
    print(f'A soma A + B é = {s}')

#programa principal
soma(a=4, b=5)

#ooutro ex
def dobra(lst):
    pos = 0
    while pos < len(lst):
        lst[pos] *= 2
        pos += 1

valores = [ 4, 5 ,9, 2, 5, 1]
dobra(valores)
print(valores)
