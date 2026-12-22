import pytest

from calculator.calculator import Calculator
from calculator.exceptions import (
    DigitSumError, DivisionByZeroError, FactorialError,
    InvalidCharacterError, InvalidNumberError, MissingOperandError,
    MissingOperatorError, NonRealResultError, OperatorPlacementError,
    ParenthesesError, ResultTooLargeError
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
    # minus and tilde
    ("2^-2", 0.25),
    ("2*-2^2", 8),
    ("-3!", -6),
    ("-5%3", -2),
    ("-(-3)", 3),
    ("2^~1", 0.5),
    # precedence and left to right order
    ("10-3-2", 5),
    ("2*3$4", 8),
    ("2^3%2", 2),
    ("6@2&3", 3),
    # factorial and digit sum
    ("0!", 1),
    ("3!!", 720),
    ("99##", 9),
    ("1.5#", 6),
    # numbers without a digit on one side of the dot
    (".5+5.", 5.5),
])
def test_edge_values(exp, expected):
    assert calc.evaluate(exp) == pytest.approx(expected)


@pytest.mark.parametrize("exp, error", [
    ("2/0", DivisionByZeroError),
    ("(-3)!", FactorialError),
    ("(-8)^0.5", NonRealResultError),
    ("~~3", OperatorPlacementError),
    ("(2+3", ParenthesesError),
    # missing operator
    ("(2)3", MissingOperatorError),
    ("(2)(3)", MissingOperatorError),
    ("2~3", MissingOperatorError),
    # missing operand
    ("2**3", MissingOperandError),
    ("2+", MissingOperandError),
    ("!5", MissingOperandError),
    ("()", MissingOperandError),
    # wrong placement, numbers and characters
    ("2+3)", ParenthesesError),
    ("-~3", OperatorPlacementError),
    ("2 3", InvalidNumberError),
    ("1.2.3", InvalidNumberError),
    ("2+a", InvalidCharacterError),
    # math errors
    ("0^-1", DivisionByZeroError),
    ("171!", ResultTooLargeError),
    ("(10^20*1.5)#", DigitSumError),
    # huge numbers
    ("9^(9^8)", ResultTooLargeError),
    ("9" * 5000, ResultTooLargeError),
    ("9" * 400 + ".0", ResultTooLargeError),
])
def test_edge_errors(exp, error):
    with pytest.raises(error):
        calc.evaluate(exp)
