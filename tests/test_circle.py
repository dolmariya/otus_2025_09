from src.Circle import Circle
import pytest


@pytest.mark.parametrize(("side_a", "area"), [(3, 28.2743), (3.5, 38.4845)], ids=['integer', 'float'])
def test_circle_area(side_a, area):
    r = Circle(side_a)
    assert round(r.get_area(), 4) == area, f"Circle with radius {side_a} should have area {area}"


@pytest.mark.parametrize(("side_a", "perimeter"), [(3, 18.8496), (3.5, 21.9911)], ids=['integer', 'float'])
def test_circle_perimeter(side_a, perimeter):
    r = Circle(side_a)
    assert round(r.get_perimeter(), 4) == perimeter, f"Circle with radius {side_a} should have perimeter {perimeter}"

def test_circle_negative_radius(side_negative):
    radius = side_negative
    with pytest.raises(ValueError):
        Circle(radius)
