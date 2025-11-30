class Animal:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        self.vivo = True

    def comer(self):
        return f"{self.nombre} está comiendo"

    def dormir(self):
        return f"{self.nombre} está durmiendo"

    def hacer_sonido(self):
        return "El animal hace un sonido"


class Perro(Animal):
    def __init__(self, nombre, edad, raza):
        super().__init__(nombre, edad)
        self.raza = raza

    def ladrar(self):
        return "¡Guau guau!"

    def hacer_sonido(self):
        return self.ladrar()

    def comer(self):
        return f"{self.nombre} está comiendo croquetas de {self.raza}"


class Gato(Animal):
    def __init__(self, nombre, edad, color):
        super().__init__(nombre, edad)
        self.color = color

    def maullar(self):
        return "¡Miau miau!"

    def hacer_sonido(self):
        return self.maullar()

    def comer(self):
        return f"{self.nombre} el gato {self.color} está comiendo pescado"


mi_perro = Perro("Max", 3, "Labrador")
mi_gato = Gato("Luna", 2, "negro")

print(mi_perro.dormir())
print(mi_gato.dormir())
print(mi_perro.comer())
print(mi_gato.comer())
print(mi_perro.ladrar())
print(mi_gato.maullar())
