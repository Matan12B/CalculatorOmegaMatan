import abc


class Operator(abc.ABC):
    Symbol: str = ""
    precedence: int = 0
    
    def calculate(self):
        pass

