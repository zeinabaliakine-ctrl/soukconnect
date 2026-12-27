"""Le client : la personne qui achète sur SoukConnect."""

import re

# Expression régulière simple pour valider un e-mail :
# du texte sans "@" ni espace, puis "@", puis du texte sans "@" ni espace,
# puis un point et au moins 2 lettres (.ma, .com...).
# On la crée une seule fois, en haut du fichier.
MOTIF_EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[a-z]{2,}$", re.IGNORECASE)


class Client:
    """Un client de la plateforme, identifié par son e-mail."""

    def __init__(self, nom: str, email: str, ville: str, est_pro: bool = False):
        # 1. On vérifie d'abord : un Client invalide ne doit jamais exister.
        if not nom or not nom.strip():
            raise ValueError("Le nom du client est obligatoire")
        if not MOTIF_EMAIL.match(email):
            raise ValueError(f"E-mail invalide : {email!r}")
        # 2. Puis on stocke. Le "_" devant le nom signifie : n'y touche pas de l'extérieur.
        self._nom = nom.strip()
        self._email = email.lower()  # e-mail conservé en minuscules
        self._ville = ville
        # Attention : "_est_pro" avec "_", car "est_pro" est déjà le nom de la méthode.
        self._est_pro = est_pro

    # --- Propriétés en lecture seule (pas de setter) ---------------------------------
    @property
    def nom(self) -> str:
        return self._nom

    @property
    def email(self) -> str:
        return self._email

    @property
    def ville(self) -> str:
        return self._ville

    # --- Comportement métier ---------------------------------------------------------
    def est_pro(self) -> bool:
        """Vrai si le client est un professionnel (hôtel, boutique...)."""
        return self._est_pro

    # --- Méthodes spéciales ----------------------------------------------------------
    def __eq__(self, autre: object) -> bool:
        """Deux clients de même e-mail sont le même client."""
        return isinstance(autre, Client) and self._email == autre._email

    def __hash__(self) -> int:
        """Doit rester cohérent avec __eq__ : même e-mail, même hash."""
        return hash(self._email)

    def __repr__(self) -> str:
        return f"Client(nom={self._nom!r}, email={self._email!r}, ville={self._ville!r})"
