class Pato:
    def hacer_sonido(self):
        return "¡Cuac!"

    def nadar(self):
        return "El pato está nadando"


class Persona:
    def hacer_sonido(self):
        return "¡Hola!"

    def nadar(self):
        return "La persona está nadando"


class Robot:
    def hacer_sonido(self):
        return "Beep boop"

    def nadar(self):
        return "El robot está flotando"


def actividad_en_piscina(participante):
    print(participante.nadar())
    print(f"Dice: {participante.hacer_sonido()}")


pato = Pato()
persona = Persona()
robot = Robot()

print("=== DÍA EN LA PISCINA ===")
actividad_en_piscina(pato)
print()
actividad_en_piscina(persona)
print()
actividad_en_piscina(robot)
