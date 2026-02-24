# numeros = [17,24,7,39,8,51,92]

# print(list(filter(lambda numero_par: numero_par%2==0, numeros)))

class empleado:

    def __init__(self, nombre, cargo, salario):

        self.nombre=nombre
        self.cargo=cargo
        self.salario=salario
    
    def __str__(self):

        return f"{self.nombre} que trabaja como {self.cargo} tiene un salario de {self.salario} $"

listaEmpleados=[
    empleado("Juan", "Director", 750000),
    empleado("Ana", "Preseidenta", 850000),
    empleado("Antonio", "Administrativo", 25000),
    empleado("Sara", "Secretaria", 27000)
]

salariosAltos= filter(lambda empleado:empleado.salario>50000, listaEmpleados)

for empleado_salario in salariosAltos:

    print(empleado_salario)