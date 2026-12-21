from BinaryOperator import BinaryOperator
from exceptions import DivisionByZeroError, NonRealResultError


class Addition(BinaryOperator):
    symbol: str = "+"
    precedence: int = 1

    def calculate(self, left, right):
        return left + right


class Subtraction(BinaryOperator):
    symbol: str = "-"
    precedence: int = 1

    def calculate(self, left, right):
        return left - right


class Multiplication(BinaryOperator):
    symbol: str = "*"
    precedence: int = 2

    def calculate(self, left, right):
        return left * right


class Division(BinaryOperator):
    symbol: str = "/"
    precedence: int = 2

    def calculate(self, left, right):
        if right == 0:
            raise DivisionByZeroError("Cannot divide by zero.")
        return left / right

class Power(BinaryOperator):
    symbol: str = "^"
    precedence: int = 3

    def calculate(self, left, right):
        if left < 0 and right != int(right):
            raise NonRealResultError("result is not real")
        elif left == 0 and right < 0:
            raise DivisionByZeroError("Cannot divide by zero.")
        else:
            return left ** right


class Module(BinaryOperator):
    symbol: str = "%"
    precedence: int = 4

    def calculate(self, left, right):
        if right == 0:
            raise DivisionByZeroError("using module by zero is not allowed.")
        return left % right

class Max(BinaryOperator):
    symbol: str = "$"
    precedence: int = 5

    def calculate(self, left, right):
        return left if left > right else right


class Min(BinaryOperator):
    symbol: str = "&"
    precedence: int = 5

    def calculate(self, left, right):
        return left if left < right else right

class Average(BinaryOperator):
    symbol: str = "@"
    precedence: int = 5

    def calculate(self, left, right):
        return (left + right) / 2