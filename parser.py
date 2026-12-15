class Parser:
    # dict of operators to their corresponding classes
    def __init__(self, operators: dict):
        self.operators = operators
    #todo split into multiple functions for better readability
    def parse(self, exp: str) -> list:
        """
        Parses the expression into a list of numbers and operators.
        :param exp: The expression to parse.
        :return: A list containing the parsed numbers and operators.
        """
        parsed_exp = []
        exp = "".join(exp.split())
        i = 0
        while i < len(exp):
            if exp[i].isdigit():
                num = ""
                while i < len(exp) and exp[i].isdigit():
                    num += exp[i]
                    i += 1
                parsed_exp.append(int(num))
            elif exp[i] in self.operators or exp[i] in ["(", ")"]:
                #todo add check for unary operators that can come after another op
                if parsed_exp and parsed_exp[-1] in self.operators and exp[i] in self.operators:
                    raise ValueError(f"Invalid expression: two operators in a row '{parsed_exp[-1]}' and '{exp[i]}'")
                parsed_exp.append(exp[i])
                i += 1
            else:
                raise ValueError(f"Invalid character '{exp[i]}' in expression.")
        return parsed_exp

    def validate_expression(self, exp: str) -> bool:
        """
        Validates the expression to ensure it contains only valid characters (digits and operators).
        :param exp: expression to validate
        :return: if the expression is valid or not
        """
        if not exp:
            raise ValueError("Expression cannot be empty.")
        i = 0
        while i < len(exp):
            if not exp[i].isdigit() and exp[i] not in self.operators and exp[i] not in ["(", ")"]:
                raise ValueError(f"Invalid character '{exp[i]}' in expression.")
            i += 1
        return True
