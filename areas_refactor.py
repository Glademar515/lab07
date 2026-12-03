def calc(t, a, b):
    if t == 1:
        return a * b
    elif t == 2:
        return (a * b) / 2
    elif t == 3:
        return 3.1416 * (a ** 2)
    return 0


PI = 3.1416


def area_rectangulo(base: float, altura: float) -> float:
    return base * altura


def area_triangulo(base: float, altura: float) -> float:
    return (base * altura) / 2


def area_circulo(radio: float) -> float:
    return PI * (radio ** 2)


if __name__ == "__main__":
    print("Antes (rectángulo 4x5):", calc(1, 4, 5))
    print("Después - Rectángulo (4x5):", area_rectangulo(4, 5))
    print("Después - Triángulo (6x4):", area_triangulo(6, 4))
    print("Después - Círculo (r=3):", area_circulo(3))
