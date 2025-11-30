class Perro:
    def __init__(self, nombre, raza, edad):
        self.nombre = nombre
        self.raza = raza
        self.edad = edad

    def ladrar(self):
        return f"{self.nombre} dice: ¡Guau guau!"

    def describir(self):
        return f"{self.nombre} es un {self.raza} de {self.edad} años"


perro1 = Perro("Max", "Labrador", 3)
perro2 = Perro("Luna", "Pastor Alemán", 5)

print(perro1.ladrar())
print(perro2.describir())
