import random
lista = []
for i in range(1,13):
    numero = random.randint(1,21)
    lista.append(numero)
lista.sort()
print(lista)
