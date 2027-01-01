"""Recompute every Sparkle Index score from a published week and check it against the published scores.

    python reproduce_index.py index/visibility/2026-12-30.json
    python reproduce_index.py https://sparklelore.com/sparkle-index.json

Uses only the Python standard library and sparkle_score.py (method: WHITEPAPER.md). MIT license.
"""
import json
import sys
import urllib.request

import sparkle_score as ss


def load(src: str) -> dict:
    if src.startswith(("http://", "https://")):
        with urllib.request.urlopen(src, timeout=30) as r:
            return json.load(r)
    with open(src, encoding="utf-8") as f:
        return json.load(f)


def main(src: str) -> int:
    week = load(src)
    questions = [{"q": x["q"], "searches": x.get("weight_searches", 0), "aio_rate": x.get("aio_rate", 1.0),
                  "answers": x["answers"]} for x in week["questions"]]
    rows, bad = [], 0
    for r in week["scores"]:
        s = {k: round(v, 1) for k, v in ss.day_score(questions, r["name"]).items() if k in ("score", "google", "ai")}
        ok = all(abs(s[k] - r[k]) < 0.05 for k in s)
        bad += not ok
        rows.append((r["name"], r, s, ok))
    print(f'{week.get("name", "Sparkle Index")}, week {week.get("week", "?")}, {week.get("date", "")}: {len(questions)} questions\n')
    print(f'{"":>4}  {"company":<28} {"published":>9} {"recomputed":>10}')
    for i, (name, r, s, ok) in enumerate(rows[:20], 1):
        print(f'{i:>4}  {name[:28]:<28} {r["score"]:>9.1f} {s["score"]:>10.1f}{"" if ok else "  ≠"}')
    if len(rows) > 20:
        print(f'      … {len(rows) - 20} more')
    print(f'\n{len(rows) - bad} of {len(rows)} scores reproduced' + ("" if not bad else f"; {bad} differ"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "https://sparklelore.com/sparkle-index.json"))
