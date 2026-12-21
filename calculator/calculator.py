from calculator.constants import ROUNDING_DIGITS
from calculator import validator
from calculator.evaluator import Evaluator
from calculator.parser import Parser
from calculator.operators import ALL as OPERATORS
from calculator.minus_classifier import MinusClassifier
from calculator.exceptions import CalculatorException


class Calculator:
    def __init__(self):
        self.operators = {cls.symbol: cls() for cls in OPERATORS}
        self.calc_validator = validator.Validator(self.operators)
        self.parser = Parser(self.operators)
        self.minus_classifier = MinusClassifier(self.operators)
        self.evaluator = Evaluator(self.operators)

    def _format_result(self, result):
        """
        format the result
        :param result:
        :return:
        """
        result = round(result, ROUNDING_DIGITS)
        return result if int(result) != result else int(result)


    def _display_answer(self, expression, result):
        """
        print the final expression in the format exp = result
        :param expression:
        :param result:
        :return:
        """
        display = "".join(expression.split())
        print(f"{display} = {result}")

    def evaluate(self, exp: str) -> float:
        """
        evaluate the given expression
        :param exp: str
        :return: result as int or float
        """
        parsed_exp = self.parser.parse(exp)
        parsed_exp = self.minus_classifier.classify(parsed_exp)
        self.calc_validator.validate(parsed_exp)
        return self._format_result(self.evaluator.calculate_exp(parsed_exp))

    def main(self):
        while True:
            try:
                exp = input("Enter expression: ")
                result = self.evaluate(exp)
                self._display_answer(exp, result)
            except CalculatorException as e:
                print(f"Calculator Error: {e}")
            except (EOFError, KeyboardInterrupt):
                print("\nBye")
                break
