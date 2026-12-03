from gestion_notes.stats import moyenne_promotion, taux_reussite


def test_moyenne_promotion():
    assert moyenne_promotion([10, 12, 14]) == 12


def test_taux_reussite():
    assert taux_reussite([8, 10, 12, 9]) == 0.5
    