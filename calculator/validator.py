from calculator.constants import OPEN_PAREN, CLOSE_PAREN
from calculator.exceptions import (ParenthesesError, MissingOperandError,
                                   OperatorPlacementError, MissingOperatorError)
from calculator.operators.unary import UnaryOperator


class Validator:
    """checks tokenized list for correct logic"""

    def __init__(self, operators: dict):
        self.operators = operators
        # True when the next token must be an operand (number ( or prefix)
        self.operand_next = True
        # parentheses depth
        self.depth = 0
        self.prev_token = None

    def validate(self, expression: list) -> None:
        """
        validates the expression for syntax and logic
        :param expression: list of tokens (numbers operators parentheses)
        :return: None or raises an exception if the expression is invalid
        """
        self.operand_next = True
        self.depth = 0
        self.prev_token = None
        for token in expression:
            if isinstance(token, (int, float)):
                self._check_number()
            elif token == OPEN_PAREN:
                self._check_open_paren()
            elif token == CLOSE_PAREN:
                self._check_close_paren()
            elif token in self.operators:
                self._check_operator(token)
            self.prev_token = token

        if self.prev_token is None:
            raise MissingOperandError("Expression is empty.")
        if self.operand_next:
            raise MissingOperandError("Missing number at the end of the expression.")
        if self.depth != 0:
            raise ParenthesesError("Unmatched opening parenthesis found.")

    def _check_number(self) -> None:
        """
        checks that a number appears where an operand is expected.
        :return: None
        """
        if not self.operand_next:
            raise MissingOperatorError("Missing operator before a number.")
        self.operand_next = False

    def _check_open_paren(self) -> None:
        """
        checks that ( appears where an operand is expected.
        :return: None
        """
        if not self.operand_next:
            raise MissingOperatorError("Missing operator before '('.")
        self.depth += 1

    def _check_close_paren(self) -> None:
        """
        checks that ) closes a complete operand and has a matching (
        :return: None
        """
        if self.operand_next:
            raise MissingOperandError("Missing number before ')'.")
        self.depth -= 1
        if self.depth < 0:
            raise ParenthesesError("Unmatched closing parenthesis found.")

    def _check_operator(self, token: str) -> None:
        """
        checks the operator rules and its position in the expression.
        :param token: operator symbol
        :return: None
        """
        op = self.operators[token]
        self._check_after_minus_sign(op)
        self._check_repeat(op)
        if op.operand_before == self.operand_next:
            if op.operand_before:
                raise MissingOperandError(f"Missing number before '{token}'.")
            raise MissingOperatorError(f"Missing operator before '{token}'.")
        self.operand_next = op.operand_after

    def _check_after_minus_sign(self, op) -> None:
        """
        checks that only the same minus comes after a minus sign
        :param op: current operator object
        :return: None
        """
        prev_op = self.operators.get(self.prev_token)
        if isinstance(prev_op, UnaryOperator) and prev_op.is_sign and op is not prev_op:
            raise OperatorPlacementError(f"'{op.symbol}' can't come after a minus sign.")

    def _check_repeat(self, op) -> None:
        """
        checks that an operator that can't repeat doesn't come twice in a row
        :param op: operator object
        :return: None
        """
        prev_op = self.operators.get(self.prev_token)
        if isinstance(op, UnaryOperator) and not op.can_repeat and op is prev_op:
            raise OperatorPlacementError(f"'{op.symbol}' can't be repeated.")
