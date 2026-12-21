import abc
from abc import abstractmethod

from calculator.Operator import Operator


class BinaryOperator(Operator):

    @abstractmethod
    def calculate(self, a, b):
        pass

