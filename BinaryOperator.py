import abc
from abc import abstractmethod

from Operator import Operator


class BinaryOperator(Operator):
    symbol: str
    precedence: int

    @abstractmethod
    def calculate(self, a, b):
        pass
