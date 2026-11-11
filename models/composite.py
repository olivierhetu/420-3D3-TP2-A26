from composant import Composant
from abc import ABC, abstractmethod

class Composite(Composant,ABC):
    def __init__(self, nom: str):
        super().__init__(nom)
        self.enfants: list[Composant] = []

    def ajouter(self, enfant: Composant):
        self.enfants.append(enfant)
        
    def retirer(self, enfant: Composant):
        self.enfants.remove(enfant)

    def prix_total(self) -> float:
        return sum(e.prix_total() for e in self.enfants)

    def nb_items(self) -> int:
        return sum(e.nb_items() for e in self.enfants)

class Bundle(Composite):
    pass