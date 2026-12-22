import pytest

from calculator.calculator import Calculator


calc = Calculator()


@pytest.mark.parametrize("exp, expected", [
    ("5+4", 9),
    ("7-2", 5),
    ("3*2+5", 11),
    ("8/4", 2),
    ("2^3", 8),
    ("10%3", 1),
    ("7$2", 7),
    ("7&2", 2),
    ("4@2", 3),
    ("~3", -3),
    ("3!", 6),
    ("123#", 6),
    ("-2^2", -4),
    ("2*-3", -6),
    ("2--3", 5),
])
def test_simple(exp, expected):
    assert calc.evaluate(exp) == pytest.approx(expected)
