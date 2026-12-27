from abc import ABC, abstractmethod

from .team import Team

class Figure(ABC):
    def __init__(self, team:Team):
        self.team = None
        self.ability = True

    @abstractmethod
    def move(self):
        pass
