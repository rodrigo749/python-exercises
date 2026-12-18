from math import hypot
co = float(input('Comprimento do cateto oposto: '))
ca = float(input('Comprimento do catedo ajacente: '))
hi = hypot(co, ca)
print('A hipotenuza vai medir {:.2f}'.format(hi))



'''co = float(input('Comprimento do cateto oposto: '))
ca = float(input('Comprimento do catedo ajacente: '))
hi = (co ** 2 + ca ** 2 ) ** (1/2)
print('A hipotenuza vai medir {:.2f}'.format(hi))'''

