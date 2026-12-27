"""Reference implementation of the Sparkle Score (method 2, December 2026).

The method is defined in WHITEPAPER.md and at https://sparklelore.com/sparkle-score.
This file follows that text section by section, uses only the Python standard library,
and reproduces the whitepaper's worked example (§12). MIT licensed: see LICENSE.

Input for one day is a list of questions:

    {"q": "lecture notes app", "searches": 390, "learning": false, "aio_rate": 1.0,
     "answers": {"google": {"Inkwell": 10},           # Google place (1-20), absent = not in top 20
                 "chatgpt": {"Inkwell": 3}}}           # order of first mention, None = named, place unknown

An engine key present in "answers" means that engine answered the question that day (E_q,t).
"""
from __future__ import annotations

import math
import random
import re
from statistics import mean

# §4 Engine weights (Table 1), proportional to estimated daily use.
ENGINE_W = {"google": 0.70, "aio": 0.12, "chatgpt": 0.10, "gemini": 0.04, "claude": 0.02, "aimode": 0.02}

# §5 Google: organic click-through rate by position, relative to #1 (Advanced Web Ranking, Google US,
# all devices, unbranded queries, July 2026). Positions 11-20 continue the 9 -> 10 step geometrically.
_CTR = [19.38, 9.64, 6.02, 3.88, 2.68, 1.86, 1.37, 1.10, 0.94, 0.81]
GOOGLE_V = [c / _CTR[0] for c in _CTR] + [_CTR[-1] / _CTR[0] * (_CTR[-1] / _CTR[-2]) ** k for k in range(1, 11)]

DECAY = 0.16      # §5 AI answers: v(k) = exp(-0.16 (k - 1))
QMAX = 2.0        # §3 no question may exceed 2/|Q| of the total weight


def google_value(place: int | None) -> float:
    """§5 v(k) = c(k)/c(1) for k <= 20, else 0."""
    return GOOGLE_V[place - 1] if place and 1 <= place <= 20 else 0.0


def ai_value(place: int | None, unknown: float) -> float:
    """§5 Eq. 3. `place` None means named but its order is unknown: the day's mean known value."""
    return unknown if place is None else math.exp(-DECAY * (place - 1))


def question_weights(questions: list[dict], cap: bool = True) -> dict[str, float]:
    """§3 Eq. 2: w_q = (1 + log2(1 + n_q)) * h_q, then held to 2/|Q| of the total, excess shared proportionally."""
    w = {x["q"]: (1 + math.log2(1 + x.get("searches", 0))) * (0.5 if x.get("learning") else 1.0) for x in questions}
    if not cap or not w:
        return w
    c = min(1.0, QMAX / len(w))
    for _ in range(50):
        total = sum(w.values())
        big = {k for k, v in w.items() if v > c * total + 1e-12}
        if not big:
            break
        rest = total - sum(w[k] for k in big)
        held = c * rest / (1 - c * len(big)) if c * len(big) < 1 else rest / max(1, len(w) - len(big))
        for k in big:
            w[k] = held
    return w


def engine_weight(engine: str, question: dict) -> float:
    """§4: the AI Overview weight is scaled by r_q, the share of days Google showed one for the question."""
    return ENGINE_W[engine] * (question.get("aio_rate", 1.0) if engine == "aio" else 1.0)


def _unknown_value(questions: list[dict]) -> float:
    known = [p for x in questions for e, a in x["answers"].items() if e != "google" for p in a.values() if p is not None]
    return mean(math.exp(-DECAY * (p - 1)) for p in known) if known else math.exp(-2 * DECAY)


def names_product(question: str, product: str) -> bool:
    """§10: does the question name the product? Every word of the product's name appears in the question."""
    words = lambda t: set(re.findall(r"[a-z0-9]+", t.lower()))
    name = {w for w in words(product) if len(w) > 2}
    return bool(name) and name <= words(question)


def day_score(questions: list[dict], product: str, cap: bool = True) -> dict:
    """§2 Eq. 1 for one product on one day: the score, its Google and AI parts, and points per question.

    §10: a question that names the product is left out of this product's score (numerator and denominator);
    the other products are still scored on it. Question weights are computed on the whole set.
    """
    W = question_weights(questions, cap)
    questions = [x for x in questions if not names_product(x["q"], product)]
    unk = _unknown_value(questions)
    num = den = gnum = gden = anum = aden = 0.0
    per_q = []
    for x in questions:
        wq, got, most = W[x["q"]], 0.0, 0.0
        for e, ans in x["answers"].items():
            we = engine_weight(e, x)
            v = google_value(ans.get(product)) if e == "google" else (ai_value(ans[product], unk) if product in ans else 0.0)
            got += wq * we * v
            most += wq * we
            if e == "google":
                gnum, gden = gnum + wq * we * v, gden + wq * we
            else:
                anum, aden = anum + wq * we * v, aden + wq * we
        num, den = num + got, den + most
        per_q.append({"q": x["q"], "got": got, "most": most})
    pct = lambda a, b: 100 * a / b if b else 0.0
    return {"score": pct(num, den), "google": pct(gnum, gden), "ai": pct(anum, aden),
            # "Points left on the table": what each question could still add to the score, largest first
            "left": sorted(({"q": r["q"], "points": pct(r["most"] - r["got"], den)} for r in per_q),
                           key=lambda r: -r["points"])}


def score(days: list[list[dict]], product: str) -> float:
    """§2: the reported score is the mean of the last seven daily scores."""
    return mean(day_score(d, product)["score"] for d in days[-7:])


def plus_minus(days: list[list[dict]], product: str, reps: int = 200, seed: int = 0) -> float:
    """§8 two-stage bootstrap: resample questions, then a day within the window for each; half the 5-95% width."""
    rng = random.Random(seed)
    days = days[-7:]
    qs = [x["q"] for x in days[-1]]
    by_day = [{x["q"]: x for x in d} for d in days]
    out = []
    for _ in range(reps):
        sample = []
        for q in (rng.choice(qs) for _ in qs):
            have = [d[q] for d in by_day if q in d]
            sample.append(dict(rng.choice(have), q=f"{q}#{len(sample)}"))
        out.append(day_score(sample, product)["score"])
    out.sort()
    return (out[int(0.95 * (reps - 1))] - out[int(0.05 * (reps - 1))]) / 2


if __name__ == "__main__":
    import json
    import sys

    path = sys.argv[1] if len(sys.argv) > 1 else "examples/worked_example.json"
    ex = json.load(open(path))
    for p in ex["products"]:
        r = day_score(ex["questions"], p, cap=ex.get("cap", True))
        print(f"{p}: {r['score']:.0f}  (Google {r['google']:.0f}, AI {r['ai']:.0f})")
        for x in r["left"]:
            if x["points"] >= 0.5:
                print(f"   {x['points']:.0f} points left on “{x['q']}”")
