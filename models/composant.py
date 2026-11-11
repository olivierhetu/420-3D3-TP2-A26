from abc import ABC, abstractmethod

class Composant(ABC):
    @abstractmethod

    def __init__(self, nom: str):
        self.nom = nom
    @abstractmethod
    def prix_total(self) -> float:
        pass
    @abstractmethod
    def nb_items(self) -> int:
        pass