"""Index inversé pour rechercher des produits par mots-clés."""

import re
import unicodedata

from soukconnect.produit import Produit


def mots_normalises(texte: str) -> list[str]:
    """Transforme le texte en mots minuscules sans accents."""
    texte = unicodedata.normalize("NFD", texte)
    texte = "".join(caractere for caractere in texte if unicodedata.category(caractere) != "Mn")
    return re.findall(r"[a-z0-9]+", texte.lower())


class IndexTexte:
    """Associe chaque mot aux produits qui le contiennent."""

    def __init__(self) -> None:
        self._index: dict[str, set[str]] = {}
        self._produits: dict[str, Produit] = {}

    def indexer(self, produit: Produit) -> None:
        """Ajoute un produit à l'index."""
        self._produits[produit.sku] = produit

        mots = mots_normalises(produit.nom)

        for mot in mots:
            self._index.setdefault(mot, set()).add(produit.sku)

    def rechercher(self, texte: str) -> list[Produit]:
        """Renvoie les produits contenant tous les mots recherchés."""
        mots = mots_normalises(texte)

        if not mots:
            return []

        correspondances = set(self._index.get(mots[0], set()))

        for mot in mots[1:]:
            correspondances.intersection_update(self._index.get(mot, set()))

        return [self._produits[sku] for sku in sorted(correspondances)]
