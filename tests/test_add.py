from tinycalc import add


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    from tinycalc import subtract
    assert subtract(5, 3) == 2


def test_multiply():
    from tinycalc import multiply
    assert multiply(4, 3) == 12
