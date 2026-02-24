class persona ():

    def __init__(self, nombre, edad, Lugar_residencia):

        self.nombre = nombre
        self.edad = edad
        self.lugar_residencia = Lugar_residencia

    def descripcion(self):
        print("Nombre: ", self.nombre, " Edad: ", self.edad, " Residencia: ", self.lugar_residencia)

class empleado(persona):

    def __init__(self, salario, antiguedad, nombre_empleado, edad_empleado, resiencia_empleado):

        super().__init__(nombre_empleado, edad_empleado, resiencia_empleado)

        self.salario = salario
        self.antiguedad = antiguedad
    
    def descripcion(self):
        super().descripcion()
        print("Salario: ", self.salario, "Antiguedad: ", self.antiguedad, "años")

antonio = empleado(1500, 15, "Antonio", 55, "Ecuador")

antonio.descripcion()

print(isinstance(antonio, persona))