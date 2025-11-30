from abc import ABC, abstractmethod

class Vehiculo(ABC):
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
        self.encendido = False

    @abstractmethod
    def acelerar(self):
        pass

    @abstractmethod
    def frenar(self):
        pass

    def encender(self):
        self.encendido = True
        return f"{self.marca} {self.modelo} encendido"

    def apagar(self):
        self.encendido = False
        return f"{self.marca} {self.modelo} apagado"


class Automovil(Vehiculo):
    def __init__(self, marca, modelo, num_puertas):
        super().__init__(marca, modelo)
        self.num_puertas = num_puertas
        self.velocidad = 0

    def acelerar(self):
        if self.encendido:
            self.velocidad += 10
            return f"Automóvil acelerando a {self.velocidad} km/h"
        return "Debes encender el vehículo primero"

    def frenar(self):
        self.velocidad = max(0, self.velocidad - 10)
        return f"Frenando. Velocidad: {self.velocidad} km/h"


class Motocicleta(Vehiculo):
    def __init__(self, marca, modelo, cilindrada):
        super().__init__(marca, modelo)
        self.cilindrada = cilindrada
        self.velocidad = 0

    def acelerar(self):
        if self.encendido:
            self.velocidad += 15
            return f"Moto acelerando a {self.velocidad} km/h"
        return "Debes encender el vehículo primero"

    def frenar(self):
        self.velocidad = max(0, self.velocidad - 15)
        return f"Frenando. Velocidad: {self.velocidad} km/h"


auto = Automovil("Toyota", "Corolla", 4)
moto = Motocicleta("Yamaha", "MT-07", 700)

print(auto.encender())
print(auto.acelerar())
print(auto.acelerar())
print(auto.frenar())

print("\n" + moto.encender())
print(moto.acelerar())
print(moto.frenar())
