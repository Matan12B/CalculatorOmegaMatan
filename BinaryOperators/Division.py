from BinaryOperator import BinaryOperator


class Division(BinaryOperator):

    symbol: str = "/"
    precedence: int = 2

    def calculate(self, left, right):
        return left / right