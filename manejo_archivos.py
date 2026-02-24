from io import open 

#archivo_texto = open("archivo.txt", "r") #un archivo se puede abrir en modo lectura, escritura, append

archivo_texto = open("archivo.txt", "r+") # Lectura y escritura 

lista_texto = archivo_texto.readlines()

lista_texto[1] = "Esta lista ha sido incluida desde el exterior \n"

archivo_texto.seek(0)

archivo_texto.writelines(lista_texto)

archivo_texto.close()

#print(archivo_texto.read(11)) #Lee hasta el caracter que le indicamos

# archivo_texto.seek(11) #Para posicionar el puntero


# archivo_texto.write("\n siempre es una buena ocasion para estudiar python")

#texto = archivo_texto.read()
# lineas_texto = archivo_texto.readlines()

# archivo_texto.close()

# print(lineas_texto)

# frase = "estupendo dia para estudiar Python \n el Martes"

# archivo_texto.write(frase)

# archivo_texto.close()