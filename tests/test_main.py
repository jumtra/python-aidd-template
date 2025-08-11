from my_module.main import add, multiply, subtract


def test_add() -> None:  # noqa: D103
    assert add(1, 2) == 3  # noqa: PLR2004
    assert add(-1, 1) == 0
    assert add(0, 0) == 0


def test_subtract() -> None:  # noqa: D103
    assert subtract(5, 3) == 2  # noqa: PLR2004
    assert subtract(3, 5) == -2  # noqa: PLR2004
    assert subtract(0, 0) == 0
    assert subtract(0, 0) == 0


def test_multiply() -> None:
    """Test the multiply function."""
    product1 = 6
    product2 = -5
    product3 = 0
    assert multiply(2, 3) == product1
    assert multiply(-1, 5) == product2
    assert multiply(0, 10) == product3
