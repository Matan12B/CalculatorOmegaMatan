import abc


class Operator(abc.ABC):
    Symbol: str = ""
    precedence: int = 0
    from_right: bool = False
    
    def calculate(self):
        pass

