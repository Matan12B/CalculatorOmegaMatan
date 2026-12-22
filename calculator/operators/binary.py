from calculator.exceptions import DivisionByZeroError, NonRealResultError
from abc import abstractmethod
from calculator.operators.base_operator import Operator


class BinaryOperator(Operator):
    """operator base class for binary operators"""
    operand_before: bool = True
    operand_after: bool = True

    @abstractmethod
    def calculate(self, left, right):
        """calc the result each op implements it"""
        pass


class Addition(BinaryOperator):
    symbol: str = "+"
    precedence: int = 1

    def calculate(self, left, right):
        """sum left and right"""
        return left + right


class Subtraction(BinaryOperator):
    symbol: str = "-"
    precedence: int = 1

    def calculate(self, left, right):
        """subtract right from left"""
        return left - right


class Multiplication(BinaryOperator):
    symbol: str = "*"
    precedence: int = 2

    def calculate(self, left, right):
        """mul left and right"""
        return left * right


class Division(BinaryOperator):
    symbol: str = "/"
    precedence: int = 2

    def calculate(self, left, right):
        """divide left by right and check div by 0"""
        if right == 0:
            raise DivisionByZeroError("Cannot divide by zero.")
        return left / right


class Power(BinaryOperator):
    symbol: str = "^"
    precedence: int = 3

    def calculate(self, left, right):
        """raise left to the power of right"""
        if left < 0 and right != int(right):
            raise NonRealResultError("Result is not real.")
        elif left == 0 and right < 0:
            raise DivisionByZeroError("Cannot divide by zero.")
        else:
            # float will raise overflow error and not freeze the program
            float(left) ** right
            return left ** right


class Modulo(BinaryOperator):
    symbol: str = "%"
    precedence: int = 4

    def calculate(self, left, right):
        """calc the left modulo right"""
        if right == 0:
            raise DivisionByZeroError("Cannot calculate modulo by zero.")
        return left % right


class Max(BinaryOperator):
    symbol: str = "$"
    precedence: int = 5

    def calculate(self, left, right):
        """return the max(left, right)"""
        return left if left > right else right


class Min(BinaryOperator):
    symbol: str = "&"
    precedence: int = 5

    def calculate(self, left, right):
        """return the min(left, right)"""
        return left if left < right else right


class Average(BinaryOperator):
    symbol: str = "@"
    precedence: int = 5

    def calculate(self, left, right):
        """return the avg of left and right"""
        return (left + right) / 2
