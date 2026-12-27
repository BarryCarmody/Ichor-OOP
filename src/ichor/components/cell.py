from .figure import Figure
class Cell:
    def __init__(self):
        self.contains = None

    def containsFigure(self):
        return self.contains and isinstance(self.contains, Figure)