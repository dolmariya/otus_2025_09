from src.Square import Square
import pytest


@pytest.mark.parametrize(("side_a", "area"), [(3, 9), (3.5, 12.25)], ids=['integer', 'float'])
def test_square_area(side_a, area):
    r = Square(side_a)
    assert r.get_area() == area, f"Square with side {side_a} should have area {area}"


@pytest.mark.parametrize(("side_a", "perimeter"), [(3, 12), (3.5, 14)], ids=['integer', 'float'])
def test_square_perimeter(side_a, perimeter):
    r = Square(side_a)
    assert r.get_perimeter() == perimeter, f"Square with side {side_a} should have perimeter {perimeter}"

def test_square_negative_side(side_negative):
    side_a = side_negative
    with pytest.raises(ValueError):
        Square(side_a)
