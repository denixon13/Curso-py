# def evaluaEdad(edad):

#     if edad < 0:
#         raise TypeError("No se permiten edades negatiivas")
#     if edad < 20:
#         return "eres muy joven"
#     elif edad < 40:
#         return "eres joven"
#     elif edad < 65:
#         return "eres maduro"
#     elif edad < 100:
#         return "Cuidate..."


# print(evaluaEdad(-18))

import math


def calculRaiz(num1):
    if num1 < 0:
        raise ValueError("el numero no puede ser negativo")
    else:
        return math.sqrt(num1)


op1 = int(input("Intoduce un numero:  "))

try:
    print(calculRaiz(op1))

except ValueError as ErrorNumeroNegativo:

    print(ErrorNumeroNegativo)


print("Programa terminado")
