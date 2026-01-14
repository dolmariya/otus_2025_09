from src.Triangle import Triangle
import pytest


@pytest.mark.parametrize(("side_a", "side_b", "side_c", "area"), [(3, 8, 10, 9.9216), (3.5, 8.5, 10.5, 13.4099)],
                         ids=['integer', 'float'])
def test_triangle_area(side_a, side_b, side_c, area):
    r = Triangle(side_a, side_b, side_c)
    assert round(r.get_area(),
                 4) == area, f"Triangle with sides {side_a} and {side_b} and {side_c} should have area {area}"


@pytest.mark.parametrize(("side_a", "side_b", "side_c", "perimeter"), [(3, 8, 10, 21), (3.5, 8.5, 10.5, 22.5)],
                         ids=['integer', 'float'])
def test_triangle_perimeter(side_a, side_b, side_c, perimeter):
    r = Triangle(side_a, side_b, side_c)
    assert r.get_perimeter() == perimeter, (f"Triangle with sides {side_a} and {side_b} and {side_c} should have "
                                            f"perimeter {perimeter}")
@pytest.mark.parametrize(("side_a", "side_b", "side_c"), [(-3, 8, 10), (3.5, -8.5, 10.5), (3.5, 8.5, 0)],
                         ids=['integer', 'float', 'zero'])
def test_triangle_negative_side(side_a, side_b, side_c):
    with pytest.raises(ValueError):
        Triangle(side_a, side_b, side_c)