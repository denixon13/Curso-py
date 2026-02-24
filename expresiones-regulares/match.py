import re

nombre1= "Sandra Lopez"
nombre2= "Antonio Gomez"
nombre3= "sandra Lopez"

codigo1="asdjasdasdlkasdlkasdaslkd711sladlkasld"
codigo2="asjkdbasdasn71kjsadaslkdalksdlkandlkasndl"
codigo3="sahldaslkdjlasjdsa71kldklsandklaslkddskaksd"

# if re.match("Sandra", nombre3, re.IGNORECASE):  #distingue entre mayusculas y minusculas

#     print("Hemos encontrado el nombre")
# else:
#     print("No la hemos encontrado")

if re.search("71", codigo3):  #distingue entre mayusculas y minusculas

    print("Hemos encontrado el codigo")
else:
    print("No la hemos encontrado")

