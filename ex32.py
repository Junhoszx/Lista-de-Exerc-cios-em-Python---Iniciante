
def voto(ano):
    """
    Sistema para saber se a idade é permitida para votar. O from datetime import date serve para importar a data do tal evento (ano, mês, dia), ja para horas, minutos e segundos utiliza o datetime no lugar do date.
    """
    from datetime import date
    atual = date.today().year
    idade = atual - ano
    if idade < 16:
        return f'Com {idade} anos: NÃO VOTA.'
    elif 16 <= idade < 18 or idade > 65:
        return f'Com {idade} anos: VOTO OPCIONAL.'
    else:
        return f'Com {idade} anos: VOTO OBRIGATÓRIO.'
print(voto(2008))



