from calculator.exceptions import ParenthesesError, MissingOperandError, OperatorPlacementError
from calculator.operators.unary import UnaryOperator


class Validator:
    """Validates mathematical expressions for syntax and character correctness."""

    def __init__(self, operators: dict):
        self.operators = operators

    def validate(self, expression: list):
        """Validates the expression for syntax and character correctness."""
        self._validate_logical_structure(expression)

    def _validate_logical_structure(self, expression: list):
        """
        validates the expression for syntax and logic correctness.
        :param expression: list of tokens (numbers, operators, parentheses)
        :return: True if the expression is valid, raises an exception otherwise.
        """
        operand_next = True # Expecting an operand first
        depth = 0 # Track parentheses depth
        prev_token = None
        for token in expression:
            if isinstance(token, (int, float)):
                if not operand_next:
                    raise MissingOperandError("Unexpected number found.")
                operand_next = False
            elif token == '(':
                if not operand_next:
                    raise MissingOperandError("Unexpected '(' found.")
                depth += 1
                operand_next = True
            elif token == ')':
                if operand_next:
                    raise MissingOperandError("Unexpected ')' found.")
                depth -= 1
                if depth < 0:
                    raise ParenthesesError("Unmatched closing parenthesis found.")
                operand_next = False

            elif token in self.operators:
                op = self.operators[token]
                operator_is_unary = isinstance(op, UnaryOperator)
                prev_op = self.operators.get(prev_token)
                if isinstance(prev_op, UnaryOperator) and prev_op.is_sign and op is not prev_op:
                    raise OperatorPlacementError(f"'{token}' can't come after a minus sign.")

                elif operator_is_unary and not op.can_repeat and prev_token == token:
                    raise OperatorPlacementError(f"'{token}' can't be repeated.")

                elif operator_is_unary and op.is_prefix:
                    if not operand_next:
                        raise MissingOperandError(f"Unexpected unary prefix operator '{token}' found.")

                elif operator_is_unary:
                    if operand_next:
                        raise MissingOperandError(f"Unexpected unary postfix operator '{token}' found.")
                #binary operator
                else:
                    if operand_next:
                        raise MissingOperandError(f"Unexpected binary operator '{token}' found.")
                    operand_next = True
            prev_token = token

        if operand_next:
            raise MissingOperandError("Expression is incomplete.")
        if depth != 0:
            raise ParenthesesError("Unmatched opening parenthesis found.")
