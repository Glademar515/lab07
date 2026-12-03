from abc import ABC, abstractmethod


class FiguraGeometrica(ABC):
    @abstractmethod
    def calcular_area(self) -> float:
        pass


class Rectangulo(FiguraGeometrica):
    def __init__(self, base: float, altura: float):
        self.base = base
        self.altura = altura

    def calcular_area(self) -> float:
        return self.base * self.altura


class Circulo(FiguraGeometrica):
    def __init__(self, radio: float):
        self.radio = radio

    def calcular_area(self) -> float:
        return 3.1416 * (self.radio ** 2)


class Trapecio(FiguraGeometrica):
    def __init__(self, base_mayor: float, base_menor: float, altura: float):
        self.base_mayor = base_mayor
        self.base_menor = base_menor
        self.altura = altura

    def calcular_area(self) -> float:
        return ((self.base_mayor + self.base_menor) * self.altura) / 2


class CalculadoraAreas:
    def sumar_areas(self, figuras: list[FiguraGeometrica]) -> float:
        return sum(figura.calcular_area() for figura in figuras)


class ReporteAreas:
    def mostrar(self, total: float) -> None:
        print(f"Área total calculada: {total:.2f}")


if __name__ == "__main__":
    figuras = [
        Rectangulo(4, 5),
        Circulo(3),
        Trapecio(8, 4, 3),
    ]
    calculadora = CalculadoraAreas()
    reporte = ReporteAreas()

    total_areas = calculadora.sumar_areas(figuras)
    reporte.mostrar(total_areas)
