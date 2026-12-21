from calculator.exceptions import InvalidNumberError, InvalidCharacterError


class Parser:
    def __init__(self, operators: dict):
        self.operators = operators

    def parse(self, exp: str) -> list:
        """
        Parses the expression into a list of numbers and operators.
        :param exp: The expression to parse.
        :return: A list containing the parsed numbers and operators.
        """
        self._check_spaces_in_numbers(exp)
        exp = "".join(exp.split())
        self._check_characters(exp)
        return self._tokenize(exp)

    def _check_spaces_in_numbers(self, exp: str):
        """
        check if numbers in expression have spaces
        for example: '2 3'
        raises InvalidNumberError
        :param exp: str of exp to check
        :return: None
        """
        prev = ""
        saw_space = False
        # digits that build a number . for floats
        digits = "0123456789."
        for char in exp:
            if char.isspace():
                saw_space = True
                continue
            if saw_space and prev and prev in digits and char in digits:
                raise InvalidNumberError("Whitespaces can't split a number.")
            prev = char
            saw_space = False

    def _tokenize(self, exp: str) -> list:
        """
        Tokenizes the expression into a list of numbers and operators.
        :param exp: The expression to tokenize.
        :return: A list containing the tokenized numbers and operators.
        """
        parsed_exp = []
        i = 0
        while i < len(exp):
            if exp[i].isdigit() or exp[i] == ".":
                num, i = self._build_number(exp, i)
                parsed_exp.append(num)
            else:
                parsed_exp.append(exp[i])
                i += 1
        return parsed_exp

    def _build_number(self, exp: str, i: int) -> tuple:
        """
        Builds a number from the expression starting at index i.
        :param exp: The expression to parse.
        :param i: The starting index.
        :return: A tuple containing the number (float or int) and the new index."""
        num = ""
        while i < len(exp) and (exp[i].isdigit() or exp[i] == "."):
            num += exp[i]
            i += 1
        if num.count(".") > 1 or num == ".":
            raise InvalidNumberError(f"Invalid number '{num}'.")
        ret = float(num) if "." in num else int(num)
        return ret, i

    def _check_characters(self, exp: str):
        """
        Checks if the expression contains only valid characters (digits and operators and parentheses).
        :param exp: expression to check
        :return: None
        """
        for char in exp:
            if not char.isdigit() and char not in self.operators and char not in ["(", ")"] and not char == ".":
                raise InvalidCharacterError(char)

