class CalculatorException(Exception):
    """Base class for exceptions raised by the calculator."""


class ExpressionSyntaxError(CalculatorException):
    """Raised when the expression has a syntax error."""


class InvalidCharacterError(ExpressionSyntaxError):
    """Raised when the expression contains a character that isn't allowed."""

    def __init__(self, char: str):
        self.char = char
        super().__init__(f"Invalid character '{char}'")


class InvalidNumberError(ExpressionSyntaxError):
    """Raised when the expression contains an invalid number."""


class MissingOperandError(ExpressionSyntaxError):
    """Raised when an operand is missing."""


class MissingOperatorError(ExpressionSyntaxError):
    """Raised when an operator is missing between two operands."""


class ParenthesesError(ExpressionSyntaxError):
    """Raised when there is a problem with parentheses."""


class OperatorPlacementError(ExpressionSyntaxError):
    """raised when an operator placement is wrong"""


# math: valid syntax, undefined result
class CalculationError(CalculatorException):
    """Raised when a calculation results in an undefined value."""


class DigitSumError(CalculationError):
    """Raised when the digit sum operator is used incorrectly."""


class DivisionByZeroError(CalculationError):  # 2/0, 5%0
    """Raised when division by zero is attempted."""


class FactorialError(CalculationError):  # (-3)!, 2.5!
    """Raised when factorial is attempted on a non-integer or negative number."""


class NonRealResultError(CalculationError):  # (-8)^0.5
    """Raised when a calculation results in a non-real number."""


class ResultTooLargeError(CalculationError):
    """Raised when calculation result overflows"""
