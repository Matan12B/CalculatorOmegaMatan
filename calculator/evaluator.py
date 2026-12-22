from calculator.constants import OPEN_PAREN, CLOSE_PAREN
from calculator.exceptions import ResultTooLargeError
from calculator.operators.unary import UnaryOperator

# largest float
MAX_RESULT = 1.7976931348623157e308


class Evaluator:
    """calculate  tokenized expression"""

    def __init__(self, operators):
        # dict of op symbol = op obj
        self.operators = operators
        # values stack (numbers)
        self.values_stack = []
        # operator objects stack
        self.operators_stack = []

    def _calculate_top_operator(self):
        """
        calculate the top operator in the stack to the top two values or top value
        if the operator is unary.
        :return: None
        """
        operator = self.operators_stack.pop()
        try:
            if isinstance(operator, UnaryOperator):
                result = operator.calculate(self.values_stack.pop())
            else:
                right = self.values_stack.pop()
                left = self.values_stack.pop()
                result = operator.calculate(left, right)
        except OverflowError:
            raise ResultTooLargeError("Result is too large.")
        if abs(result) > MAX_RESULT:
            raise ResultTooLargeError("Result is too large.")
        self.values_stack.append(result)

    def calculate_expression(self, exp: list) -> float:
        """
        calculates the result of the expression
        by applying the self.operators to the values in the correct order.
        :param exp: tokenized list (operators, paren and numbers)
        :return: the result of the expression as an int or float
        """
        self.values_stack, self.operators_stack = [], []
        for token in exp:
            if isinstance(token, (int, float)):
                self.values_stack.append(token)
            elif token == OPEN_PAREN:
                self.operators_stack.append(token)
            elif token == CLOSE_PAREN:
                self._handle_close_paren()
            else:
                self._handle_operator(token)
        while self.operators_stack:
            self._calculate_top_operator()
        return self.values_stack[0]

    def _handle_close_paren(self):
        """
        applies operators until the matching '(' and removes it from the stack.
        :return: None
        """
        while self.operators_stack and self.operators_stack[-1] != OPEN_PAREN:
            self._calculate_top_operator()
        self.operators_stack.pop()

    def _handle_operator(self, op):
        """
        handles the operator by applying the top operator in the stack
        if it has higher or equal precedence than the current operator,
        and then pushing the current operator onto the stack.
        :param op: operator
        :return: None
        """
        op_obj = self.operators[op]
        if op_obj.operand_before:
            while (self.operators_stack and self.operators_stack[-1] != OPEN_PAREN and
                   self.operators_stack[-1].precedence >= op_obj.precedence):
                self._calculate_top_operator()
        self.operators_stack.append(op_obj)
