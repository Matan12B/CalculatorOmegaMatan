from BinaryOperator import BinaryOperator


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
        return left / right


class Power(BinaryOperator):
    symbol: str = "^"
    precedence: int = 3

    def calculate(self, left, right):
        return left ** right


class Module(BinaryOperator):
    symbol: str = "%"
    precedence: int = 4

    def calculate(self, left, right):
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
