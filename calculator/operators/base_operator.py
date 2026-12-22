import abc


class Operator(abc.ABC):
    """base class for all operators types"""
    symbol: str = ""
    precedence: int = 0


