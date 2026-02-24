usuarios = [
    ["Chanchito", 4],
    ["Felipe", 1],
    ["Pulga", 5]
]

# nombres = []
# for i in usuarios:
#     nombres.append(i[0])
# print(nombres)

# map
# nombres = [expresion for item in items]
# nombres = [usuario[0] for usuario in usuarios]

# filtrar - filter
# nombres = [usuario for usuario in usuarios if usuario[1] > 2]

# filtrar y transformar
# nombres = [usuario[0] for usuario in usuarios if usuario[1] > 2]

# nombres = list(map(lambda usuario: usuario[0], usuarios))

menosUsuarios = list(filter(lambda usuario: usuario[1] > 2, usuarios))
print(menosUsuarios)
