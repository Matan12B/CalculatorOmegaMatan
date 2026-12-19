from abc import abstractmethod
from Operator import Operator


class UnaryOperator(Operator):
    is_prefix: bool
    can_repeat: bool = True

    @abstractmethod
    def calculate(self, operand: int) -> int:
        pass
