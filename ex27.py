#Dicionários
#Para pegar somente o de cima ( Star Wars, 1977, George Lucas)
#print(filme.values())

#para pegar o de baixo ( titulo, ano , diretor)
#print(filme.keys())

#para pegar o de cima e de baixo ( Star Wars, titulo, 1977, ano, George Lucas, diretor)
#print(filme.items())

#for k, v in filme.items():
    #print(f'O {k} é {v}')
     
filme = {
    'titulo': 'Star Wars',
    'ano': 1977,
    'diretor': 'George Lucas'
}

for k, v in filme.items():
    print(f'O {k} é {v}')

