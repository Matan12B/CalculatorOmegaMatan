from abc import abstractmethod

from Operator import Operator


class UnaryOperator(Operator):
    # left: false, right: true
    position: bool
    @abstractmethod
    def calculate(self, operand: int) -> int:
        pass
