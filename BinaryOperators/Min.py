from BinaryOperator import BinaryOperator


class Min(BinaryOperator):
    symbol: str = "&"
    precedence: int = 5
    def calculate(self, left, right):
        return left if left < right else right
    
