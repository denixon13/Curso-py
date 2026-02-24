import pickle


fichero = open("lista_nombres", "rb")

lista = pickle.load(fichero)

print(lista)

## Creacio de fichero binario
# lista_nombres = ["Pedro", "Ana", "Maria", "Isabel"]

# fichero_binario = open("lista_nombres", "wb")

# pickle.dump(lista_nombres, fichero_binario)

# fichero_binario.close()

# del (fichero_binario)