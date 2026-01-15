import pytest

# Фикстура используется для практики в test_circle и test_square
@pytest.fixture
def side_negative():
    side = -5

    yield side
