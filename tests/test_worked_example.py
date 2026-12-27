import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import sparkle_score as ss  # noqa: E402

EX = json.load(open(pathlib.Path(__file__).resolve().parents[1] / "examples" / "worked_example.json"))


def test_question_weights():
    w = ss.question_weights(EX["questions"], cap=False)
    assert round(w["best note taking app for students"], 2) == 12.23
    assert round(w["lecture notes app"], 2) == 9.61


def test_scores_match_whitepaper():
    assert round(ss.day_score(EX["questions"], "Lantern Notes", cap=False)["score"]) == 21
    assert round(ss.day_score(EX["questions"], "Inkwell", cap=False)["score"]) == 62


def test_points_left_on_the_table():
    left = ss.day_score(EX["questions"], "Lantern Notes", cap=False)["left"]
    assert left[0]["q"] == "lecture notes app" and round(left[0]["points"]) == 44


def test_bounds_and_monotonicity():
    qs = EX["questions"]
    for p in EX["products"]:
        assert 0 <= ss.day_score(qs, p)["score"] <= 100
    better = json.loads(json.dumps(qs))
    better[0]["answers"]["google"]["Lantern Notes"] = 2
    assert ss.day_score(better, "Lantern Notes")["score"] > ss.day_score(qs, "Lantern Notes")["score"]


def test_cap_holds_every_question_to_twice_the_average():
    qs = [{"q": f"q{i}", "searches": n, "answers": {}} for i, n in enumerate([100000, 10, 10, 10, 10])]
    w = ss.question_weights(qs)
    assert max(w.values()) <= 2 / len(qs) * sum(w.values()) + 1e-9


def test_question_naming_a_product_skips_only_that_product():
    qs = json.loads(json.dumps(EX["questions"]))
    qs.append({"q": "is inkwell good for lecture notes", "searches": 50,
               "answers": {"google": {"Inkwell": 1, "Lantern Notes": 2}, "chatgpt": {"Inkwell": 1}}})
    base_ink = ss.day_score(EX["questions"], "Inkwell", cap=False)["score"]
    assert ss.day_score(qs, "Inkwell", cap=False)["score"] == base_ink        # left out of Inkwell's score
    assert ss.day_score(qs, "Lantern Notes", cap=False)["score"] != ss.day_score(EX["questions"], "Lantern Notes", cap=False)["score"]
