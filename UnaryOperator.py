from abc import abstractmethod

from Operator import Operator


class UnaryOperator(Operator):
    symbol: str
    precedence: int
    # left: false, right: true
    position: bool
    @abstractmethod
    def calculate(self, a, b):
        pass
