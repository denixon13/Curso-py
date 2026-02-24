import re

# lista_nombre=['Ana Gomez',
#               'Maria Martin',
#               'Sandra Lopez',
#               'Santiago Martin',
#               'Sandra Fernandez']

# for elemento in lista_nombre:
#         if re.findall('^Sandra', elemento):
                
#                 print(elemento)

#         if re.findall('Martin$', elemento):
                
#                print(elemento)

lista_enlances=['http://pildorasinformaticas.es',
                'ftp://pildorasinformaticas.es',
                'http://pildorasinformaticas.com',
                'ftp://pildorasinformaticas.com']

for elemento in lista_enlances:
        if re.findall('es$', elemento):
                print(elemento)