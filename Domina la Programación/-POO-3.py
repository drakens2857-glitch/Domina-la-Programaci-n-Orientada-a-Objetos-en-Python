class Coche:
    def __init__(self, marca, color, velocidad=0):
        self.marca = marca
        self.color = color
        self.velocidad = velocidad
        self.encendido = False


coche1 = Coche("Toyota", "rojo")
coche2 = Coche("Ford", "azul", 50)

print(coche1.marca)
print(coche2.velocidad)
