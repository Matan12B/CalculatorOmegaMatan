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

    def main(self):
        while True:
            try:
                exp = input("Enter expression: ")
                parsed_exp = self.parser.parse(exp)
                parsed_exp = self.minus_classifier.classify(parsed_exp)
                self.calc_validator.validate(parsed_exp)
                result = round(self.evaluator.calculate_exp(parsed_exp), 10)
                result = result if int(result) != result else int(result)
                display = "".join(exp.split())
                print(f"{display} = {result}")
            except CalculatorException as e:
                print(f"Calculator Error: {e}")
            except (EOFError, KeyboardInterrupt):
                print("\nBye")
                break

