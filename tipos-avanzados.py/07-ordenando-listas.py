numeros = [2, 4, 1, 45, 75, 22]
numeros2 = [2, 4, 1, 45, 75, 22]

# numeros.sort()  # ordena de menor a mayor
numeros2.sort(reverse=True)  # ordena de mayor a menor
numeros3 = sorted(numeros)  # devuelve una nueva lista
numeros4 = sorted(numeros, reverse=True)
print(numeros)
print(numeros2)
print(numeros3)
print(numeros4)

usuarios = [
    ["chanchito", 4],
    ["Felipe", 1],
    ["Pulga", 5]
]


# def ordena(elemento):
#     return elemento[1]


# usuarios.sort(key=ordena)
# (lambda paramtros:valorRetorno) es una funcion anonima
usuarios.sort(key=lambda el: el[1])
print(usuarios)
