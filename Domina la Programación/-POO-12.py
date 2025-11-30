class Figura:
    def area(self):
        pass

    def perimetro(self):
        pass


class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return 3.1416 * self.radio ** 2

    def perimetro(self):
        return 2 * 3.1416 * self.radio


class Cuadrado(Figura):
    def __init__(self, lado):
        self.lado = lado

    def area(self):
        return self.lado ** 2

    def perimetro(self):
        return 4 * self.lado


class Rectangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura

    def perimetro(self):
        return 2 * (self.base + self.altura)


class Triangulo(Figura):
    def __init__(self, base, altura, lado1, lado2, lado3):
        self.base = base
        self.altura = altura
        self.lado1 = lado1
        self.lado2 = lado2
        self.lado3 = lado3

    def area(self):
        return (self.base * self.altura) / 2

    def perimetro(self):
        return self.lado1 + self.lado2 + self.lado3


def mostrar_info_figura(figura):
    nombre = figura.__class__.__name__
    print(f"\n{nombre}:")
    print(f" Área: {figura.area():.2f}")
    print(f" Perímetro: {figura.perimetro():.2f}")


figuras = [
    Circulo(5),
    Cuadrado(4),
    Rectangulo(6, 3),
    Triangulo(4, 5, 4, 5, 6)
]

print("=== CALCULADORA DE FIGURAS ===")
for figura in figuras:
    mostrar_info_figura(figura)
