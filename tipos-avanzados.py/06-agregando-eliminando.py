mascotas = [
    "wolfgan",
    "Pelusa",
    "Pulga",
    "Felipe",
    "Pulga",
    "Chanchito feliz"
]

mascotas.insert(1, "Melvin")
mascotas.append("Chanchito triste")  # inserta elemento al final

# se elimina solo el primer elemento, si es que se repite en la lista
mascotas.remove("Pulga")
mascotas.pop()  # eliminar ultimo elemnto de arreglo
mascotas.pop(2)
del mascotas[0]
mascotas.clear()  # limpia por completo el array
print(mascotas)
