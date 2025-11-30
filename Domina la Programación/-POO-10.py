class SerVivo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.vivo = True

    def respirar(self):
        return f"{self.nombre} está respirando"


class Animal(SerVivo):
    def __init__(self, nombre, especie):
        super().__init__(nombre)
        self.especie = especie

    def moverse(self):
        return f"{self.nombre} se está moviendo"


class Mamifero(Animal):
    def __init__(self, nombre, especie, tipo_pelo):
        super().__init__(nombre, especie)
        self.tipo_pelo = tipo_pelo

    def amamantar(self):
        return f"{self.nombre} está amamantando a sus crías"


class Perro(Mamifero):
    def __init__(self, nombre, raza):
        super().__init__(nombre, "Canis familiaris", "corto")
        self.raza = raza

    def ladrar(self):
        return f"{self.nombre} dice: ¡Guau!"


mi_perro = Perro("Rex", "Pastor Alemán")
print(mi_perro.respirar())
print(mi_perro.moverse())
print(mi_perro.amamantar())
print(mi_perro.ladrar())
print(f"Raza: {mi_perro.raza}")
