import abc
from abc import abstractmethod


class Operator(abc.ABC):
    symbol: str = ""
    precedence: int = 0

    @abstractmethod
    def calculate(self):
        pass

