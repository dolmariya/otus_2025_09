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

@pytest.mark.parametrize(("side_a1", "side_b1", "side_c1", "side_a2", "side_b2", "side_c2", "sum_area"),
                                 [(3, 8, 10, 4, 6, 9, 19.4839), (3.5, 8.5, 10.5, 4.5, 6.5, 9.5, 26.2847)], ids=['integer', 'float'])
def test_triangle_add_area(side_a1, side_b1, side_c1, side_a2, side_b2, side_c2, sum_area):
        s1 = Triangle(side_a1, side_b1, side_c1)
        s2 = Triangle(side_a2, side_b2, side_c2)
        assert round(s1.add_area(s2), 4) == sum_area, f"Sum of the areas of the triangles must be {sum_area}"