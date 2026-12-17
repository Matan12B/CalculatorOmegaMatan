from abc import abstractmethod
from Operator import Operator


class UnaryOperator(Operator):
    is_prefix: bool

    @abstractmethod
    def calculate(self, operand: int) -> int:
        pass
