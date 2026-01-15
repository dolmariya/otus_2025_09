from src.Figure import Figure


class Triangle(Figure):
    def __init__(self, side_a: int | float, side_b: int | float, side_c: int | float):
        if not ((side_a + side_b > side_c) and (side_a + side_c > side_b) and (
                side_b + side_c > side_a)): raise ValueError("Should be a Triangle")
        self.side_a = side_a
        self.side_b = side_b
        self.side_c = side_c

    def get_perimeter(self):
        return self.side_a + self.side_b + self.side_c

    def get_area(self):
        pp = self.get_perimeter() / 2
        return (pp * (pp - self.side_a) * (pp - self.side_b) * (pp - self.side_c)) ** 0.5