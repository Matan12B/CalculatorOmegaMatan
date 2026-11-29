from BinaryOperator import BinaryOperator


class Module(BinaryOperator):
    symbol: str = "%"
    precedence: int = 4
    def calculate(self, left, right):
        return left % right