numero = int(input('Digite um numero: '))
antecessor = numero - 1
sucessor = numero + 1
print(f'Seu antecessor é {antecessor}')
print(f'Seu sucessor é {sucessor}')

numero = int(input('Digite um numero: '))
dobro = numero * 2
triplo = numero * 3
raiz_quadrada = numero ** (1/2)
print(f'O dobro do seu numero é {dobro}')
print(f'O triplo do seu numero é {triplo}')
print(f'A raiz do seu numero é {raiz_quadrada}')

nota1 = float(input('Digite a nota: '))
nota2 = float(input('Digite a nota: '))
media = (nota1 + nota2) / 2
print(f'A média das notas são {media}')

metro = float(input('Digite o comprimento: '))
cm = metro * 100
mm = metro * 1000
print(f'A medida em cm é de {cm}cm')
print(f'A medida em mm é de {mm}mm')

tabuada = int(input('Digite um número: '))
for i in range(1,11):
    print(f'{tabuada} * {i} = {tabuada * i}')

dinheiro = float(input('Quanto você tem na carteira? '))
dolar = 5.29
quanto_uss_pode_comprar = dinheiro / dolar
print(f'Você pode comprar {quanto_uss_pode_comprar:.2f} dólares!')

altura = float(input('Qual altura da parede? '))
largura = float(input('Qual largura da parede? '))
area = altura * largura
litro_de_tinta = area / 2
print(f'A área da parede é de {area}m²')
print(f'A quantidade de litros gastada para a parede ser pintada toda é de {litro_de_tinta:.2f} litros')

preço_do_produto = float(input('Qual o preço do produto? '))
novo_preço = preço_do_produto - (preço_do_produto * 0.05)
print(f'O preço do produto com desconto de 5% é {novo_preço:.2f}')

salario = float(input('Qual seu salário? '))
novo_salario = salario + (salario * 0.15)
print(f'Seu novo salário com o aumento de 15% é de R$ {novo_salario:.2f} !')

temperatura = float(input('Qual a temperatura em celcius de hoje? '))
fahrenheit = temperatura * 1.8 + 32
print(f'A temperatura de {temperatura}ºC em Fahrenheit corresponde a {fahrenheit}ºF!')

dias = int(input('Quantos dias o carro foi alugado? '))
km = float(input('Quantos km foi percorridos durante a viagem? '))
print(f'o valor a pagar foi no total de R${dias * 60 + km * 0.15:.2f}')
