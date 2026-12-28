from collections import namedtuple

from champion.projects import CLAIM, OPEN, PATIENCE, Projects, skill

View = namedtuple("View", "id family")


def session(family, forecast_right, forecast_wrong, n=40):
    """Half of the tries solved, with the forecast given to each kind."""
    return [(family, forecast_right, True), (family, forecast_wrong, False)] * (n // 2)


def test_skill_is_zero_for_the_average_and_one_for_certainty():
    assert skill([(0.5, 1), (0.5, 0)] * 20)[0] == 0
    assert skill([(1.0, 1), (0.0, 0)] * 20)[0] == 1
    assert skill([(1.0, 1)] * 40) is None
    assert skill([(0.5, 1), (0.5, 0)]) is None


def test_projects_open_where_forecasts_are_worst_and_are_limited():
    projects = Projects(None)
    attempts = []
    for k, sureness in enumerate((0.5, 0.55, 0.6, 0.65, 0.7)):
        attempts += session(f"f0{k}", sureness, 1 - sureness)
    projects.watch(attempts)
    assert [p["family"] for p in projects.open] == ["f00", "f01", "f02"]
    assert len(projects.open) == OPEN


def test_a_project_is_given_up_when_nothing_moves_and_stays_on_record(tmp_path):
    projects = Projects(None)
    for _ in range(PATIENCE + 1):
        projects.watch(session("f00", 0.5, 0.5))
    assert [row["outcome"][:8] for row in projects.closed] == ["given up"]
    assert not projects.open  # not taken up again at once
    projects.save(tmp_path)
    assert Projects(tmp_path).closed == projects.closed


def test_a_project_is_reached_when_the_skill_rises():
    projects = Projects(None)
    projects.watch(session("f00", 0.5, 0.5))
    for _ in range(PATIENCE):
        projects.watch(session("f00", 0.9, 0.1, n=80))
    assert projects.closed[0]["outcome"] == "reached"


def test_projects_claim_only_their_share():
    projects = Projects(None)
    projects.watch(session("f00", 0.5, 0.5))
    views = [View(str(k), "f00" if k % 2 else "f01") for k in range(100)]
    claimed = projects.claim(views, 50)
    assert len(claimed) == int(50 * CLAIM) and {v.family for v in claimed} == {"f00"}
