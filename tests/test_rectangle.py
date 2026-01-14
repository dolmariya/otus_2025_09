from src.Rectangle import Rectangle
import pytest


@pytest.mark.parametrize(("side_a", "side_b", "area"), [(3, 5, 15), (3.5, 5.5, 19.25)], ids=['integer', 'float'])
def test_rectangle_area(side_a, side_b, area):
    r = Rectangle(side_a, side_b)
    assert r.get_area() == area, f"Rectangle with sides {side_a} and {side_b} should have area {area}"

@pytest.mark.parametrize(("side_a", "side_b", "perimeter"), [(3, 5, 16), (3.5, 5.5, 18)], ids=['integer', 'float'])
def test_rectangle_perimeter(side_a, side_b, perimeter):
    r = Rectangle(side_a, side_b)
    assert r.get_perimeter() == perimeter, f"Rectangle with sides {side_a} and {side_b} should have perimeter {perimeter}"

@pytest.mark.parametrize(("side_a", "side_b"), [(-3, 5), (3.5, -5.5)], ids=['integer', 'float'])
def test_rectangle_negative_side(side_a, side_b):
    with pytest.raises(ValueError):
        Rectangle(side_a, side_b)