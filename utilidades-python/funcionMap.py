
# Aplica una funcion a cada elemento de una lista iterable
class empleado:

    def __init__(self, nombre, cargo, salario):

        self.nombre=nombre
        self.cargo=cargo
        self.salario=salario
    
    def __str__(self):

        return f"{self.nombre} que trabaja como {self.cargo} tiene un salario de {self.salario} $"

listaEmpleados=[
    empleado("Juan", "Director", 6700),
    empleado("Ana", "Preseidenta", 7500),
    empleado("Antonio", "Administrativo", 2100),
    empleado("Sara", "Secretaria", 2150)
]

def calculo_comision(empleado):

    if empleado.salario<=3000:

        empleado.salario = empleado.salario*1.03

    return empleado

listaEmpleadosComision= map(calculo_comision, listaEmpleados)

for empleado in listaEmpleadosComision:

    print(empleado)