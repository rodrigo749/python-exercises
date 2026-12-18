dias = int(input('Quantos dias o carro será alugado? '))
km = float(input('Quantos Km rodados? '))

pago = (dias * 60) + (km * 0.15)
print('O total a pagar é de R${:.2f}'.format(pago))