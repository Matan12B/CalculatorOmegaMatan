import abc


class Operator(abc.ABC):
    symbol: str = ""
    precedence: int = 0


