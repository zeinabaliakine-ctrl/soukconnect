"""Alertes de stock bas pour les coopératives."""

from dataclasses import dataclass

from soukconnect.commande import Commande
from soukconnect.produit import ProduitEnStock


@dataclass(frozen=True)
class Alerte:
    cooperative: str
    sku: str
    stock_restant: int


class AlerteStock:
    def __init__(self, seuil: int = 5) -> None:
        self.seuil = seuil
        self.alertes: list[Alerte] = []

    def sur_commande_payee(self, commande: Commande) -> None:
        for ligne in commande.lignes:
            produit = ligne.produit

            if not isinstance(produit, ProduitEnStock):
                continue

            if produit.stock < self.seuil and produit.cooperative is not None:
                self.alertes.append(
                    Alerte(
                        cooperative=produit.cooperative.nom,
                        sku=produit.sku,
                        stock_restant=produit.stock,
                    )
                )
