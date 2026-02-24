from modulos import funciones_matematicas

class Areas:

    """Esta clase calcula las areas  de diferentes figuras geometricas"""

    def areaCuadrado(lado):

        """Calcula el area de un cuadrado elevando al cuadrado, el lado pasa por parametro """

        return f"El area del  cuadrado es: {lado*lado}"

    def areTriangulo(base, altura):

        """"Calcula el area de un triangulo, usando los parametros base y altura"""

        return f"El area del triangulo es: {base*altura}"

print(Areas.areaCuadrado(3))

print(Areas.areaCuadrado.__doc__) #imprime la documentacion asociada a la funcion

#help(Areas)

help(funciones_matematicas)