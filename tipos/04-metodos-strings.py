animal = "  CHanchito feliz  "
print(animal.upper())  # Uppercase
print(animal.lower())  # Lowercase
print(animal.capitalize())  # primer espacio Uppercase
print(animal.title())  # Primeras letras de las palabras mayusculas
print(animal.strip())  # remueve los espacios de derecha y izquierda
print(animal.rstrip())  # remueve los espacios de derecha
print(animal.lstrip())  # remueve los espacios de izquierda
print(animal.strip().capitalize())
print(animal.find("ch"))  # Buscar
print(animal.replace("nch", "j"))  # Remplazar
print("nch" in animal)  # Boolean
print("nch" not in animal)  # Boolean
