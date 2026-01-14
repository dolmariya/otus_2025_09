from src.Figure import Figure
import math


class Circle(Figure):
    def __init__(self, radius: int | float):
        if radius <= 0:
            raise ValueError(f'Circle should have side greate then 0, actual {radius}')
        self.radius = radius

    def get_area(self):
        return math.pi * (self.radius ** 2)

    def get_perimeter(self):
        return 2 * math.pi * self.radius