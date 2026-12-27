from champion.selfmodel import SelfModel


def test_claims_are_corrected_by_reality(tmp_path):
    model = SelfModel(None)
    assert model.claim("a", 0.3) == (0.3, 0.0)
    first = model.meet([("a", True, 100), ("b", False, 300)] * 10)
    later = model.meet([("a", True, 100), ("b", False, 300)] * 10)
    assert later < first
    assert model.claim("a", 0.3)[0] > 0.9 and model.claim("b", 0.3)[0] < 0.1
    model.save(tmp_path)
    again = SelfModel(tmp_path)
    assert again.families == model.families


def test_a_new_champion_trusts_old_claims_less():
    model = SelfModel(None)
    model.meet([("a", True, 1)] * 40)
    sure = model.claim("a", 0.0)[0]
    model.changed("8")
    assert 0 < model.claim("a", 0.0)[0] < sure


def test_the_weakest_place_comes_first_and_has_a_control():
    model = SelfModel(None)
    model.meet([("good", True, 1)] * 6 + [("bad", False, 1)] * 6 + [("rare", False, 1)])
    assert model.weakest(1) == ["bad"]
    assert set(model.anywhere(5, seed=1)) == {"good", "bad"}
