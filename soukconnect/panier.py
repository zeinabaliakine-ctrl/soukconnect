"""Le panier : ce que le client s'apprête à commander."""

from __future__ import annotations

from decimal import Decimal

from soukconnect.client import Client
from soukconnect.produit import ProduitEnStock, verifier_quantite


class LignePanier:
    """Un produit et sa quantité dans le panier."""

    def __init__(self, produit: ProduitEnStock, quantite: int):
        verifier_quantite(quantite)
        self.produit = produit
        self.quantite = quantite

    def sous_total(self) -> Decimal:
        return self.produit.prix * self.quantite

    def __repr__(self) -> str:
        return f"LignePanier({self.produit.sku!r}, quantite={self.quantite})"


class Panier:
    """Le panier d'un client.

    Le panier vérifie la disponibilité mais ne réserve pas le stock :
    la réservation a lieu quand la commande est passée.
    """

    def __init__(self, client: Client):
        self._client = client
        self._lignes: dict[str, LignePanier] = {}  # clé : SKU du produit

    @property
    def client(self) -> Client:
        return self._client

    @property
    def lignes(self) -> tuple[LignePanier, ...]:
        return tuple(self._lignes.values())

    def quantite_de(self, produit: ProduitEnStock) -> int:
        """Quantité de ce produit dans le panier (0 s'il n'y est pas)."""
        # 1. On cherche la ligne grâce au SKU. .get() renvoie None si la clé n'existe pas
        #    (alors qu'un simple [] lèverait une KeyError).
        ligne = self._lignes.get(produit.sku)
        # 2. Pas de ligne : le produit n'est pas dans le panier, donc 0.
        if ligne is None:
            return 0
        # 3. Sinon, on renvoie la quantité de la ligne.
        return ligne.quantite

    def ajouter(self, produit: ProduitEnStock, quantite: int = 1) -> None:
        """Ajoute ou cumule ; lève StockInsuffisant si le total dépasse le stock."""
        # 1. D'abord on refuse les quantités absurdes (0, négatif, pas un entier...).
        verifier_quantite(quantite)
        # 2. On calcule le TOTAL voulu : ce qui est déjà dans le panier + ce qu'on ajoute.
        #    (si le produit n'y est pas encore, quantite_de() renvoie 0).
        total = self.quantite_de(produit) + quantite
        # 3. On vérifie le stock sur ce TOTAL, pas seulement sur la quantité ajoutée.
        #    Si le stock ne suffit pas, StockInsuffisant est levée ici et le panier
        #    n'a pas encore été modifié (il reste donc cohérent).
        produit.verifier_disponibilite(total)
        # 4. Tout est bon : on crée (ou on remplace) la ligne avec la nouvelle quantité.
        self._lignes[produit.sku] = LignePanier(produit, total)

    def retirer(self, produit: ProduitEnStock, quantite: int | None = None) -> None:
        """Retire une quantité, ou toute la ligne si quantite vaut None ; KeyError si absent."""
        # 1. On récupère la ligne. Avec [], si le SKU est absent Python lève
        #    tout seul une KeyError : c'est exactement ce que demande l'énoncé.
        ligne = self._lignes[produit.sku]
        # 2. Pas de quantité donnée : on supprime toute la ligne et c'est fini.
        if quantite is None:
            del self._lignes[produit.sku]
            return
        # 3. Une quantité est donnée : on vérifie qu'elle est valide.
        verifier_quantite(quantite)
        # 4. Combien en restera-t-il dans le panier ?
        restant = ligne.quantite - quantite
        # 5. S'il ne reste plus rien (ou si on en retire plus que présent), on supprime la ligne.
        if restant <= 0:
            del self._lignes[produit.sku]
        # 6. Sinon on garde la ligne avec la quantité restante.
        else:
            ligne.quantite = restant

    def changer_quantite(self, produit: ProduitEnStock, quantite: int) -> None:
        """Fixe la quantité d'une ligne existante (KeyError si le produit est absent)."""
        # 1. La nouvelle quantité doit être valide (entier strictement positif).
        verifier_quantite(quantite)
        # 2. On ne modifie que ce qui existe déjà, comme dans retirer().
        if produit.sku not in self._lignes:
            raise KeyError(produit.sku)
        # 3. On vérifie le stock pour la NOUVELLE quantité (ici on remplace, on ne cumule pas).
        produit.verifier_disponibilite(quantite)
        # 4. On remplace la ligne par une ligne avec la nouvelle quantité.
        self._lignes[produit.sku] = LignePanier(produit, quantite)

    def nombre_articles(self) -> int:
        """Nombre total d'unités dans le panier (2 huiles + 1 tajine = 3)."""
        # On additionne les quantités de toutes les lignes.
        return sum(ligne.quantite for ligne in self._lignes.values())

    def sous_total(self) -> Decimal:
        """Montant total du panier, en Decimal."""
        # On additionne le sous-total de chaque ligne. Le 2e argument, Decimal("0"),
        # est la valeur de départ : il garantit un Decimal même si le panier est vide
        # (sinon sum() renverrait l'entier 0).
        return sum((ligne.sous_total() for ligne in self._lignes.values()), Decimal("0"))

    def est_vide(self) -> bool:
        """Vrai s'il n'y a aucune ligne."""
        # Un dictionnaire vide vaut False : "not" le transforme en True.
        return not self._lignes

    def vider(self) -> None:
        """Supprime toutes les lignes."""
        # clear() vide le dictionnaire sur place.
        self._lignes.clear()
