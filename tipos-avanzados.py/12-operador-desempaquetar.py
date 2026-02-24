# lista1 = [1, 2, 3, 4]
# lista2 = (1, 2, 3, 4)
# print(1, 2, 3, 4)
# print(*lista)
# print(*lista2)

# lista3 = [5, 6]

# combinada = ["hola", *lista1, "mundo", *lista3]
# print(combinada)

punto1 = {"x": 19, "y": "hola"}
punto2 = {"y": 15}

nuevoPunto = {**punto1, "lala": "hola mundo", **punto2, "z": "mundo"}
print(nuevoPunto)
