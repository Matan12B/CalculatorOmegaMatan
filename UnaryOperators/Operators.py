from UnaryOperator import UnaryOperator
from exceptions import FactorialError


class Factorial(UnaryOperator):
    symbol: str = "!"
    precedence: int = 6
    is_prefix: bool = False
    can_repeat: bool = False

    def calculate(self, value: int) -> int:
        if value < 0 or value != int(value):
            raise FactorialError("Factorial is not defined for negative numbers or non-integers.")
        elif value == 0 or value == 1:
            return 1
        else:
            result = 1
            for i in range(2, int(value) + 1):
                result *= i
            return result


class Tilde(UnaryOperator):
    symbol: str = "~"
    precedence: int = 6
    is_prefix: bool = True
    can_repeat: bool = False

    def calculate(self, value: float) -> float:
        return -value


class UnaryMinus(UnaryOperator):
    symbol: str = "u-"
    precedence: int = 6
    is_prefix: bool = True
    can_repeat: bool = True

    def calculate(self, value: float) -> float:
        return -value



class SignMinus(UnaryOperator):
    symbol: str = "s-"
    precedence: int = 7
    is_prefix: bool = True
    can_repeat: bool = True

    def calculate(self, value: float) -> float:
        return -value
