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
        exp = "".join(exp.split())
        self._check_charcters(exp)
        return self._tokenize(exp)

    def _tokenize(self, exp: str) -> list:
        """
        Tokenizes the expression into a list of numbers and operators.
        :param exp:
        :return:
        """
        parsed_exp = []
        i = 0
        while i < len(exp):
            if exp[i].isdigit():
                num, i = self._build_number(exp, i)
                parsed_exp.append(num)
            elif exp[i] in self.operators or exp[i] in ["(", ")"]:
                #todo add check for unary operators that can come after another op
                if parsed_exp and parsed_exp[-1] in self.operators and exp[i] in self.operators:
                    raise ValueError(f"Invalid expression: two operators in a row '{parsed_exp[-1]}' and '{exp[i]}'")
                parsed_exp.append(exp[i])
                i += 1
            else:
                raise ValueError(f"Invalid character '{exp[i]}' in expression.")
        return parsed_exp

    def _build_number(self, exp: str, i: int) -> tuple:
        """
        Builds a number from the expression starting at index i.
        :param exp: The expression to parse.
        :param i: The starting index.
        :return: A tuple containing the number and the new index."""
        num = ""
        while i < len(exp) and exp[i].isdigit():
            num += exp[i]
            i += 1
        return int(num), i

    def _check_charcters(self, exp: str):
        """
        Checks if the expression contains only valid characters (digits and operators).
        :param exp: expression to check
        :return: None
        """
        for char in exp:
            if not char.isdigit() and char not in self.operators and char not in ["(", ")"]:
                raise ValueError(f"Invalid character '{char}' in expression.")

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
