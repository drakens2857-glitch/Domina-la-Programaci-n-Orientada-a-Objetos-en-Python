class Persona:
    def __init__(self, nombre, edad):
        self.__nombre = nombre
        self.__edad = edad

    @property
    def edad(self):
        return self.__edad

    @edad.setter
    def edad(self, nueva_edad):
        if 0 <= nueva_edad <= 150:
            self.__edad = nueva_edad
        else:
            raise ValueError("Edad inválida. Debe estar entre 0 y 150")

    @property
    def nombre(self):
        return self.__nombre

    @property
    def es_mayor_edad(self):
        return self.__edad >= 18


persona = Persona("Ana", 25)
print(persona.edad)
persona.edad = 26
print(persona.edad)
print(persona.es_mayor_edad)
