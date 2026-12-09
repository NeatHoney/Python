from abc import ABC, abstractmethod

class Empleado(ABC):
    @abstractmethod
    def calcular_salario(self):
        pass
    
    @abstractmethod
    def obtener_rol(self):
        pass
    
    def __str__(self, id_empleado, nombre, salario_base):
        return f"[{id_empleado}] {nombre} | Rol: {self.obtener_rol} | Salario: {salario_base}"
    
    def __gt__(self, otroEmpleado):
        son_iguales = False
        if self.id_empleado == otroEmpleado.id_empleado and self.nombre == otroEmpleado.nombre and self.salario_base == otroEmpleado.salario_base:
            son_iguales = True
        return son_iguales


class EmpleadoTiempoCompleto(Empleado):
    def __init__(self, id_empleado : int, nombre : str, salario_base : float, bono_fijo : float = 100.00):
        self.id_empleado = id_empleado
        self.nombre = nombre
        self.salario_base = salario_base
        self.bono_fijo = bono_fijo

    def calcular_salario(self):
        return self.salario_base + self.bono_fijo

    def obtener_rol(self):
        return "Tiempo Completo"

    def __str__(self):
        return super().__str__() + f"| Bono fijo: {self.bono_fijo}"


class EmpleadoTiempoParcial(Empleado):
    def __init_(self, id_empleado : int, nombre : str, salario_base : float, horas : int, salario_hora : float):
        self.id_empleado = id_empleado
        self.nombre = nombre
        self.salario_base = salario_base
        self.horas = horas
        self.salario_hora = salario_hora

    def calcular_salario(self):
        return self.horas * self.salario_hora

    def obtener_rol(self):
        return "Tiempo Parcial"

    def __str__(self):
            return super().__str__() + f"| Horas: {self.horas} | Salario hora: {self.salario_hora}"


class Gerente(Empleado):
    def __init__(self, id_empleado : int, nombre : str, salario_base : float, empleados_a_cargo : int, comision_por_empleado : float):
        self.id_empleado = id_empleado
        self.nombre = nombre
        self.salario_base = salario_base
        self.empleados_a_cargo = empleados_a_cargo
        self.comision_por_empleado = comision_por_empleado

    def calcular_salario(self):
        return self.salario_base + (self.empleados_a_cargo * self.comision_por_empleado)

    def obtener_rol(self):
        return "Gerente"

    def __str__(self):
            return super().__str__() + f"| Empleados a cargo: {self.empleados_a_cargo}] | Comision: {self.comision_por_empleado}"



try:
    e1 = EmpleadoTiempoCompleto(1, "Pikachu", 1000, 200)
except ValueError as e:
    print("Error")

try:
    e2 = EmpleadoTiempoParcial(2, "Charizard", 0, 40, 7.5)
except ValueError as e:
    print("Error")

try:
    e3 = Gerente(3, "Bulbasur", 1500, 10, 50)
except ValueError as e:
    print("Error")
    


print(e1.salario_base)
print(e2.salario_base)
print(e3.salario_base)




