from calculator.exceptions import FactorialError, DigitSumError, ResultTooLargeError
from abc import abstractmethod
from calculator.operators.base_operator import Operator


class UnaryOperator(Operator):
    is_prefix: bool
    can_repeat: bool = True
    is_sign: bool = False
    operand_before: bool
    operand_after: bool

    @abstractmethod
    def calculate(self, value: int) -> float:
        pass


class Factorial(UnaryOperator):
    symbol: str = "!"
    precedence: int = 6
    is_prefix: bool = False
    can_repeat: bool = True
    # largest n that n! fits in a float
    MAX_VALUE: int = 170
    operand_before: bool = True
    operand_after: bool = False

    def calculate(self, value: int) -> int:
        if value < 0 or value != int(value):
            raise FactorialError("Factorial is not defined for negative numbers or non-integers.")
        elif value > self.MAX_VALUE:
            raise ResultTooLargeError(f"Factorial is only supported up to {self.MAX_VALUE}.")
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
    operand_before: bool = False
    operand_after: bool = True

    def calculate(self, value: float) -> float:
        return -value


class Minus(UnaryOperator):
    is_prefix: bool = True
    can_repeat: bool = True
    is_sign: bool = True
    operand_before: bool = False
    operand_after: bool = True

    def calculate(self, value: float) -> float:
        return -value


class UnaryMinus(Minus):
    symbol: str = "u-"
    precedence: int = 2


class SignMinus(Minus):
    symbol: str = "s-"
    precedence: int = 7



class DigitSum(UnaryOperator):
    symbol: str = "#"
    precedence: int = 6
    is_prefix: bool = False
    can_repeat: bool = True
    operand_before: bool = True
    operand_after: bool = False

    def calculate(self, value: float) -> float:
        if "e" in str(value):
            raise DigitSumError("Digit sum is not defined for numbers in scientific notation.")
        ret = 0
        temp = str((abs(value))).replace(".", "")
        for digit in temp:
            ret += int(digit)
        return ret
