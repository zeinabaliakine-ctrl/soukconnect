import re
from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from soukconnect.exceptions import CodePromoInvalide
from soukconnect.outils import arrondir


@dataclass(frozen=True)
class CodePromo:
    code: str
    pourcentage: int
    expire_le: date | None = None

    def remise(self, sous_total: Decimal, aujourd_hui: date) -> Decimal:
        if self.expire_le is not None and aujourd_hui > self.expire_le:
            raise CodePromoInvalide("Code promo expiré")

        return arrondir(sous_total * Decimal(self.pourcentage) / Decimal("100"))

    def __post_init__(self) -> None:
     code = self.code.strip().upper()

     if not 1 <= self.pourcentage <= 50:
        raise ValueError("Pourcentage invalide")

     if not re.fullmatch(r"[A-Z0-9]{4,20}", code):
        raise ValueError("Code promo invalide")

     object.__setattr__(self, "code", code)
