class Board:
    def __init__(self, size:int):
        self.board = [[None for _ in range(size)] for _ in range(size)]