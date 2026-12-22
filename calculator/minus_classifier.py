from calculator.constants import OPEN_PAREN, CLOSE_PAREN
from calculator.operators.unary import UnaryOperator
from calculator.operators import SignMinus, UnaryMinus, Subtraction


class MinusClassifier:
    """decide what each minus symbol actually is (sign unary or binary)"""

    def __init__(self, operators):
        self.operators = operators

    def classify(self, expression: list) -> list:
        """
        return new expression with minus types in (-, u-, s-)
        :param expression: tokenized math expression
        :return: expression with updated minus types
        """
        return_list = []
        for token in expression:
            if token == Subtraction.symbol:
                prev = return_list[-1] if return_list else None
                token = self._classify_minus(prev)
            return_list.append(token)
        return return_list

    def _classify_minus(self, prev_token):
        """
        return new minus type if minus type is in (-, u-, s-)
        :param prev_token: previous token
        :return: the current minus type
        """
        if prev_token in (None, OPEN_PAREN, UnaryMinus.symbol):
            return UnaryMinus.symbol
        elif self._is_ends_operand(prev_token):
            return Subtraction.symbol
        else:
            return SignMinus.symbol

    def _is_ends_operand(self, prev_token):
        """
        Checks if the token ends an operand, meaning a minus after it is subtraction.
        :param prev_token: previous token
        :return: True if the token ends an operand, False otherwise.
        """
        if isinstance(prev_token, (int, float)) or prev_token == CLOSE_PAREN:
            return True
        operator = self.operators.get(prev_token)
        return isinstance(operator, UnaryOperator) and not operator.is_prefix
