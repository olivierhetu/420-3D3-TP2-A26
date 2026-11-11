from feuille import Feuille

class ProduitNumerique(Feuille):
    def __init__(self, id: int, description: str, prix: float,
                     nb_ventes: int, image_url: str):
            super().__init__(f"{self.nom}")
            self.id = id
            self.description = description
            self.prix = prix
            self.nb_ventes = nb_ventes
            self.image_url = image_url
    def prix_total(self) -> float:
        return self.prix
    def nb_items(self) -> int:
        return 1