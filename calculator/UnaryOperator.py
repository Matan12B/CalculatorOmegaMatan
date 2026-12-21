from abc import abstractmethod
from calculator.Operator import Operator


class UnaryOperator(Operator):
    is_prefix: bool
    can_repeat: bool = True
    is_sign: bool = False

    @abstractmethod
    def calculate(self, operand: int) -> int:
        pass
