# def es_palindromo(texto):
#     texto = texto.lower()
#     return texto == texto[::-1]

def es_palindromo(texto):
    espacios = texto.replace(' ', '')
    invertir = ""
    for i in espacios:
        invertir = i + invertir
    return invertir == espacios


print("amo la paloma", es_palindromo("amo la paloma"))
print("construir", es_palindromo("construir"))
print("ojo", es_palindromo("ojo"))
