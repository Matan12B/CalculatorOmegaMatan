from BinaryOperator import BinaryOperator


class Power(BinaryOperator):
    symbol: str = "^"
    precedence: int = 3
    from_right: bool = True
    def calculate(self, left, right):
        return left ** right
