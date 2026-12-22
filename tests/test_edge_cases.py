import pytest

from calculator.calculator import Calculator
from calculator.exceptions import (
    DivisionByZeroError, FactorialError, NonRealResultError,
    OperatorPlacementError, ParenthesesError
)


calc = Calculator()


@pytest.mark.parametrize("exp, expected", [
    ("2^3^2", 64),
    ("2*8/4", 4),
    ("2---3", -1),
    ("--2^2", 4),
    ("~-3!", 6),
    ("2---3!", -4),
    ("((((5))))", 5),
])
def test_edge_values(exp, expected):
    assert calc.evaluate(exp) == pytest.approx(expected)


@pytest.mark.parametrize("exp, error", [
    ("2/0", DivisionByZeroError),
    ("(-3)!", FactorialError),
    ("(-8)^0.5", NonRealResultError),
    ("~~3", OperatorPlacementError),
    ("(2+3", ParenthesesError),
])
def test_edge_errors(exp, error):
    with pytest.raises(error):
        calc.evaluate(exp)
