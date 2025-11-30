class Estudiante:
    institucion = "SENA Mosquera - CBA"

    def __init__(self, nombre, edad, grado):
        self.nombre = nombre
        self.edad = edad
        self.grado = grado
        self.calificaciones = []
        self.__promedio_interno = 0.0

    def agregar_calificacion(self, calificacion):
        self.calificaciones.append(calificacion)
        self.__calcular_promedio()

    def __calcular_promedio(self):
        if self.calificaciones:
            self.__promedio_interno = sum(self.calificaciones) / len(self.calificaciones)

    def obtener_promedio(self):
        return self.__promedio_interno


estudiante1 = Estudiante("María", 18, "10°")
estudiante2 = Estudiante("Carlos", 17, "9°")

print(estudiante1.institucion)
print(estudiante2.institucion)

estudiante1.agregar_calificacion(85)
estudiante1.agregar_calificacion(90)

print(f"Promedio de {estudiante1.nombre}: {estudiante1.obtener_promedio()}")
