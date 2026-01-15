from src.Rectangle import Rectangle


class Square(Rectangle):
    def __init__(self, side_a: int | float):
        if side_a <= 0:
            raise ValueError(f'Square should have side greate then 0, actual {side_a}')
        super().__init__(side_a, side_a)