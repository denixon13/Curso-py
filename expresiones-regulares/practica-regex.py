import re

cadena="Vamos a aprender de expresiones regulares en Python. Python es un lenguaje de sintaxis sencilla"

#print(re.search("aprenderrrr", cadena))

textoBuscar="Python"

# if re.search(textoBuscar, cadena) is not None:

#     print("he encontrado la palabara ")
# else:
#     print("no existe la palabra")

# textoEncontrado=re.search(textoBuscar, cadena)

# print(textoEncontrado.start())

# print(textoEncontrado.end())

# print(textoEncontrado.span())

print(len(re.findall(textoBuscar, cadena)))