# set significa grupo o conjunto
# set es una conexion de datos que no se puede repetir

primer = {1, 1, 2, 2, 3, 4}  # al imprimir saca quita los elementos duplicados
segundo = [3, 4, 5]
segundo = set(segundo)
# primer.add(5)
# primer.remove(1)


print(primer | segundo)  # une dos sets
print(primer & segundo)  # interseccion
print(primer - segundo)  # diferencia
print(primer ^ segundo)  # diferencia simetrica

if 5 in segundo:
    print("hola mundo")
