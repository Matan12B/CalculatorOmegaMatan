import validator
from UnaryOperator import UnaryOperator
from parser import Parser
from BinaryOperators import ALL as BINARY_OPERATORS
from UnaryOperators import ALL as UNARY_OPERATORS
from minus_classifier import MinusClassifier
from exceptions import CalculatorException, ResultTooLargeError

# largest float
MAX_RESULT = 1.7976931348623157e308

class Calculator:
    def __init__(self):
        self.operators = {cls.symbol: cls() for cls in BINARY_OPERATORS + UNARY_OPERATORS}
        self.calc_validator = validator.Validator(self.operators)
        self.parser = Parser(self.operators)
        self.minus_classifier = MinusClassifier(self.operators)

    def main(self) -> None:
        while True:
            try:
                exp = input("Enter expression: ")
                parsed_exp = self.parser.parse(exp)
                parsed_exp = self.minus_classifier.classify(parsed_exp)
                self.calc_validator.validate(parsed_exp)
                result = round(self.calculate_exp(parsed_exp), 10)
                result = result if int(result) != result else int(result)
                display = "".join(exp.split())
                print(f"{display} = {result}")
            except CalculatorException as e:
                print(f"Calculator Error: {e}")
            except (EOFError, KeyboardInterrupt):
                print("\nBye")
                break

    def _handle_close_paren(self, values, ops):
        """

        :param self:
        :param values:
        :param ops:
        :return:
        """
        while ops and ops[-1] != "(":
            self._apply_top(values, ops)
        ops.pop()

    def _handle_operator(self, op, values, ops):
        """
        handles the operator by applying the top operator in the stack
        if it has higher or equal precedence than the current operator,
        and then pushing the current operator onto the stack.
        :param op: operator
        :param values: current values stack
        :param ops: current operators stack
        :return:
        """
        op_obj = self.operators[op]
        is_prefix = isinstance(op_obj, UnaryOperator) and op_obj.is_prefix
        if not is_prefix:
            while ops and ops[-1] != "(" and ((ops[-1].precedence > op_obj.precedence or
                                              (ops[-1].precedence == op_obj.precedence and not
                                              op_obj.from_right))):
                self._apply_top(values, ops)
        ops.append(op_obj)

    def _apply_top(self, values, ops):
        """
        applies the top operator in the stack to the top two values.
        :param values:
        :param ops:
        :return:
        """
        op = ops.pop()
        try:
            if isinstance(op, UnaryOperator):
                result = op.calculate(values.pop())
            else:
                right = values.pop()
                left = values.pop()
                result = op.calculate(left, right)
        except OverflowError:
            raise ResultTooLargeError("Result is too large.")
        if abs(result) > MAX_RESULT:
            raise ResultTooLargeError("Result is too large.")
        values.append(result)

    def calculate_exp(self, exp: list) -> float:
        """
        calculates the result of the expression
        by applying the operators to the values in the correct order.
        :param exp:
        :return:
        """
        values, ops = [], []
        i = 0
        while i < len(exp):
            token = exp[i]
            if isinstance(token, (int, float)):
                values.append(token)
            elif token == "(":
                ops.append(token)
            elif token == ")":
                self._handle_close_paren(values, ops)
            else:
                self._handle_operator(token, values, ops)
            i += 1
        while ops:
            self._apply_top(values, ops)
        return values[0]


if __name__ == "__main__":
    calculator = Calculator()
    calculator.main()