import re

# lista=['Ana',
#        'Pedro',
#        'Maria',
#        'Rosa',
#        'Sandra',
#        'Celia']

# for elemento in lista:
#     if re.findall('[o-t]',elemento):
#         print(elemento)

lista=['Ma1',
       'Se1',
       'Ma2',
       'Ba1',
       'Ma3',
       'Va1',
       'Va2',
       'Ma4']

for elemento in lista:
    if re.findall('Ma[0-3]',elemento):
        print(elemento)