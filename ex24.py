teste = []
teste.append('Junho')
teste.append(19)
print(teste)
#Jeito errado de cópia de lista
teste = []
teste.append('Junho')
teste.append(19)
galera = []
galera.append(teste)
teste[0] = 'Lua'
teste[1] = 16
galera.append(teste)
print(galera)
#Jeito certo de cópia de lista
teste = []
teste.append('Junho')
teste.append(19)
galera = []
galera.append(teste[:])
teste[0] = 'Lua'
teste[1] = 16
galera.append(teste[:])
print(galera)
#outro exercício
galera = []
dado = []
for c in range(0, 3):
    dado.append(str(input('Nome: ')))
    dado.append(int(input('Idade: ')))
    galera.append(dado[:])
    dado.clear()
print(galera)
#outro exercício
galera = []
dado = []
totmai = totmen = 0
for c in range(0, 3):
    dado.append(str(input('Nome: ')))
    dado.append(int(input('Idade: ')))
    galera.append(dado[:])
    dado.clear()

for p in galera:
    if p[1] >= 21:
        print(f'{p[0]} é maior de idade.')
        totmai += 1
    else:
        print(f'{p[1]} é menor de idade.')
        totmen += 1
print(f'Temos {totmai} maiores e {totmen} menores de idade. ')
