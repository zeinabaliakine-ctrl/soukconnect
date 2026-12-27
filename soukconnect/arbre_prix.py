"""Arbre binaire de recherche (ABR) des produits, ordonné par prix."""

from __future__ import annotations

from collections import deque
from decimal import Decimal

from soukconnect.produit import Produit


class _Noeud:
    __slots__ = ("droite", "gauche", "prix", "produits")

    def __init__(self, produit: Produit):
        self.prix = produit.prix
        self.produits = [produit]
        self.gauche: _Noeud | None = None
        self.droite: _Noeud | None = None


class ArbrePrix:
    """Arbre binaire de recherche des produits, ordonné par prix."""

    def __init__(self) -> None:
        self._racine: _Noeud | None = None
        self._taille = 0

    def inserer(self, produit: Produit) -> None:
        """Insertion itérative, même si l'arbre est dégénéré."""
        self._taille += 1

        if self._racine is None:
            self._racine = _Noeud(produit)
            return

        noeud = self._racine

        while True:
            if produit.prix == noeud.prix:
                noeud.produits.append(produit)
                return

            if produit.prix < noeud.prix:
                if noeud.gauche is None:
                    noeud.gauche = _Noeud(produit)
                    return
                noeud = noeud.gauche

            else:
                if noeud.droite is None:
                    noeud.droite = _Noeud(produit)
                    return
                noeud = noeud.droite

    def rechercher_intervalle(
        self, prix_min: Decimal, prix_max: Decimal
    ) -> list[Produit]:
        """Produits dans l'intervalle, triés par prix."""
        resultat: list[Produit] = []
        pile: list[_Noeud] = []
        noeud = self._racine

        while pile or noeud is not None:
            while noeud is not None:
                if noeud.prix >= prix_min:
                    pile.append(noeud)
                    noeud = noeud.gauche
                else:
                    noeud = noeud.droite

            if not pile:
                break

            noeud = pile.pop()

            if noeud.prix > prix_max:
                break

            resultat.extend(noeud.produits)
            noeud = noeud.droite

        return resultat

    # --- Méthodes à compléter à l'étape 4 ---

    def minimum(self) -> Decimal | None:
        """Renvoie le plus petit prix, ou None si l'arbre est vide."""
        noeud = self._racine

        if noeud is None:
            return None

        while noeud.gauche is not None:
            noeud = noeud.gauche

        return noeud.prix

    def maximum(self) -> Decimal | None:
        """Renvoie le plus grand prix, ou None si l'arbre est vide."""
        noeud = self._racine

        if noeud is None:
            return None

        while noeud.droite is not None:
            noeud = noeud.droite

        return noeud.prix

    def hauteur(self) -> int:
        """Nombre de niveaux de l'arbre, sans récursion."""
        if self._racine is None:
            return 0

        file = deque([self._racine])
        hauteur = 0

        while file:
            hauteur += 1

            for _ in range(len(file)):
                noeud = file.popleft()

                if noeud.gauche is not None:
                    file.append(noeud.gauche)

                if noeud.droite is not None:
                    file.append(noeud.droite)

        return hauteur

    def __len__(self) -> int:
        return self._taille


def filtrer_lineaire(
    produits: list[Produit],
    prix_min: Decimal,
    prix_max: Decimal,
) -> list[Produit]:
    """Filtre tous les produits puis les trie par prix."""
    trouves = [p for p in produits if prix_min <= p.prix <= prix_max]
    return sorted(trouves, key=lambda p: p.prix)
