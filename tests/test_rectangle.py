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

@pytest.mark.parametrize(("side_a1", "side_b1", "side_a2", "side_b2", "sum_area"), [(3, 5, 4, 6, 39), (3.5, 5.5, 4.5, 6.5, 48.5)], ids=['integer', 'float'])
def test_rectangle_add_area(side_a1, side_b1, side_a2, side_b2, sum_area):
    s1 = Rectangle(side_a1, side_b1)
    s2 = Rectangle(side_a2, side_b2)
    assert round(s1.add_area(s2), 4) == sum_area, f"Sum of the areas of the rectangles must be {sum_area}"