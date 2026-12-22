import pytest

from calculator.calculator import Calculator
from calculator.exceptions import CalculatorException


calc = Calculator()


@pytest.mark.parametrize("exp", [
    "2*^3",
    "",
    " \t ",
    "abc",
    "2+[3]",
    "+2",
])
def test_invalid(exp):
    with pytest.raises(CalculatorException):
        calc.evaluate(exp)
