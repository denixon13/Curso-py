# for numero in range(5):
#     print(numero)
#     print(numero, numero * " hola mundo")

buscar = 10
for numero in range(5):
    print(numero)
    if numero == buscar:
        print("Encontrado", buscar)
        break
else:
    print("No encontrado")


for char in "ultimate Pyhon":
    print(char)
