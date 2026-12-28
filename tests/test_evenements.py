from soukconnect.evenements import Evenements


def test_abonne_recoit_evenement():
    bus = Evenements()
    alertes = []

    bus.abonner("commande_payee", alertes.append)
    bus.publier("commande_payee", "ARG-250")

    assert alertes == ["ARG-250"]


def test_evenement_sans_abonne():
    bus = Evenements()
    bus.publier("commande_payee", "ARG-250")


def test_autre_evenement_non_recu():
    bus = Evenements()
    alertes = []

    bus.abonner("commande_payee", alertes.append)
    bus.publier("autre_evenement", "ARG-250")

    assert alertes == []
