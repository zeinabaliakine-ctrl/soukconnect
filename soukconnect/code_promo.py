import re
from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from soukconnect.outils import arrondir


@dataclass(frozen=True)
class CodePromo:
    code: str
    pourcentage: int

    def remise(self, sous_total: Decimal, _aujourd_hui: date) -> Decimal:
       return arrondir(sous_total * Decimal(self.pourcentage) / Decimal("100"))

    def __post_init__(self) -> None:
     code = self.code.strip().upper()

     if not 1 <= self.pourcentage <= 50:
        raise ValueError("Pourcentage invalide")

     if not re.fullmatch(r"[A-Z0-9]{4,20}", code):
        raise ValueError("Code promo invalide")

     object.__setattr__(self, "code", code)
