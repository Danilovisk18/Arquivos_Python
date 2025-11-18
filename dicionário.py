idade = {'Lucas':'17','Eduardo':'18','Maria':'20','Daniel':'15'}
idade2 = {}
for indice,valor in enumerate(idade):
    print(indice+1,':',valor)
    idade2.update(idade)

idade.clear()
print(idade)
print(idade2)