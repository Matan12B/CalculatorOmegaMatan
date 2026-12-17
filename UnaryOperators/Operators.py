from UnaryOperator import UnaryOperator
from exceptions import FactorialError

class Factorial(UnaryOperator):
    symbol: str = "!"
    precedence: int = 6

    def calculate(self, value: int) -> int:
        if value < 0:
            raise FactorialError("Factorial is not defined for negative numbers.")
        elif value == 0 or value == 1:
            return 1
        else:
            result = 1
            for i in range(2, self.value + 1):
                result *= i
            return result

