from .cell import Cell
class Board:
    def __init__(self, size:int):
        self.board = [[Cell() for _ in range(size)] for _ in range(size)]