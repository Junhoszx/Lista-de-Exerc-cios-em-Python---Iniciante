a = input('Digite algo: ')
print(f'O tipo primitivo dese valor é{type(a)}')
print('Só tem espaços?', a.isspace())
print('É um número?', a.isnumeric())
print('É alfabético?', a.isalpha())
print('É alfanumérico?', a.isalnum())
print('Está em maiúscula?', a.isupper())
print('Está em minúscul', a.islower())
print('Está capitalizada?', a.istitle())


