from BinaryOperator import BinaryOperator


class Subtraction(BinaryOperator):
    symbol: str = "-"
    precedence: int = 1

    def calculate(self, left, right):
        return left - right