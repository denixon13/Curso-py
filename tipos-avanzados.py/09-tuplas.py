# una tupla es similar a una lista con la diferencia de que no la puedes modificar
# pero si puedes crear otras tuplas en base a otras tuplas ya existentes

numeros = (1, 2, 3) + (4, 11, 6)
print(numeros)

punto = tuple([1, 2])
print(punto)
menosNumeros = numeros[:5]
print(menosNumeros)
primero, segundo, *otros = numeros
print(primero, segundo, otros)
for n in numeros:
    print(n)

listaNumeros = list(numeros)
listaNumeros[1] = "chnachito feliz"
print(listaNumeros)
