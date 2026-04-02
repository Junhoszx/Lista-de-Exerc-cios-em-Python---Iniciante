import moedapy34

p = float(input('Digite o preço: R$ '))
print(f'A metade de R$ {p:.2f} é R$ {moedapy34.metade(p):.2f}')
print(f'O dobro de R$ {p:.2f} é R$ {moedapy34.dobro(p):.2f}')
print(f'Aumentando 10%, temos R$ {moedapy34.aumentar(p, 10)}')








