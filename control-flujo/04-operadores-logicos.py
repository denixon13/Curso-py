# and, or, not

gas = False
encendedor = True
edad = 18


if gas and (encendedor or edad > 17):
    print("Puedes proceder")
if not gas and (encendedor or edad > 17):
    print("Puedes proceder otra vez")
if gas and encendedor:
    print("Puedes pasar")
if gas or encendedor:
    print("Puedes avanzar")
if not gas and encendedor:
    print("No Puedes pasar")
