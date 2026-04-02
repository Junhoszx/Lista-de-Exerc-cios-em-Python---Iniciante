lanche = ('Hambúrguer', 'Suco', 'Pizza', 'Pudim')
print(lanche[-2])
#outroexemplo
lanche = ('Hambúrguer', 'Suco', 'Pizza', 'Pudim')
for comida in lanche:
    print(f'Eu vou comer {comida}')
print('Comi pra caramba!')
#exemplo para contar intem de forma mais efeciente
lanche = ('Hambúrguer', 'Suco', 'Pizza', 'Pudim')
for cont in range(0, len(lanche)):
    print(f'Eu vou comer {lanche[cont]} na posição {cont}')
#exeemplo4
for pos, comida in enumerate(lanche):
    print(f'Eu vou comer {comida} na posição {pos}')
#ordenando os lanches
lanche = ('Hambúrguer', 'Suco', 'Pizza', 'Pudim')
print(sorted(lanche))  #sorted organiza os itens em ordem alfabética

#outros exemplos com tuplas
a = (2, 5 , 4)
b = (5, 8, 1, 2)
c = a + b
print(c)
#outro
a = (2, 5 , 4)
b = (5, 8, 1, 2)
c = a + b
print(len(c))
#outro
a = (2, 5 , 4)
b = (5, 8, 1, 2)
c = a + b
print(c.count(5)) #conta quantas vezes o número 5 aparece na tupla
#outro
a = (2, 5 , 4)
b = (5, 8, 1, 2)
c = a + b
print(c.index(8)) #mostra a posição do número 8 na tupla
#exemplo com pessoa
pessoa = ('Júnior', 25, 'Masculino', 1.80)
del pessoa
print(pessoa)
#del apaga itens da tupla
