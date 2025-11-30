class Empleado:
    empresa = "SENA Mosquera - CBA"

    def __init__(self, nombre, identificacion, salario_base):
        self.nombre = nombre
        self.identificacion = identificacion
        self.salario_base = salario_base
        self.horas_trabajadas = 0

    def registrar_horas(self, horas):
        self.horas_trabajadas += horas
        return f"{self.nombre} trabajó {horas} horas"

    def calcular_salario(self):
        return self.salario_base

    def __str__(self):
        return f"{self.nombre} - ID: {self.identificacion}"


class Instructor(Empleado):
    def __init__(self, nombre, identificacion, salario_base, especialidad):
        super().__init__(nombre, identificacion, salario_base)
        self.especialidad = especialidad
        self.cursos_activos = []
        self.estudiantes_atendidos = 0

    def asignar_curso(self, nombre_curso):
        self.cursos_activos.append(nombre_curso)
        return f"Curso '{nombre_curso}' asignado a {self.nombre}"

    def calcular_salario(self):
        bonus_cursos = len(self.cursos_activos) * 200000
        bonus_estudiantes = self.estudiantes_atendidos * 5000
        return self.salario_base + bonus_cursos + bonus_estudiantes

    def __str__(self):
        return f"Instructor {super().__str__()} - {self.especialidad}"


class Administrativo(Empleado):
    def __init__(self, nombre, identificacion, salario_base, departamento):
        super().__init__(nombre, identificacion, salario_base)
        self.departamento = departamento
        self.proyectos_completados = 0

    def completar_proyecto(self, nombre_proyecto):
        self.proyectos_completados += 1
        return f"Proyecto '{nombre_proyecto}' completado por {self.nombre}"

    def calcular_salario(self):
        bonus = self.proyectos_completados * 150000
        return self.salario_base + bonus

    def __str__(self):
        return f"Administrativo {super().__str__()} - Dpto. {self.departamento}"


print("=== SISTEMA DE EMPLEADOS ===\n")

instructor1 = Instructor("Iván Malaver", "ID001", 3000000, "Programación Python")
instructor2 = Instructor("María López", "ID002", 3000000, "Bases de Datos")
admin1 = Administrativo("Carlos Ruiz", "ID003", 2500000, "Recursos Humanos")

print(instructor1.asignar_curso("POO en Python"))
print(instructor1.asignar_curso("Django Avanzado"))
instructor1.estudiantes_atendidos = 45

print(instructor2.asignar_curso("SQL Básico"))
instructor2.estudiantes_atendidos = 30

print(admin1.completar_proyecto("Sistema de Nómina"))
print(admin1.completar_proyecto("Portal de Inscripciones"))

instructor1.registrar_horas(40)
admin1.registrar_horas(38)

print("\n=== SALARIOS DEL MES ===")
print(f"{instructor1.nombre}: ${instructor1.calcular_salario():,}")
print(f"{instructor2.nombre}: ${instructor2.calcular_salario():,}")
print(f"{admin1.nombre}: ${admin1.calcular_salario():,}")
