import glob
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import reproduce_index  # noqa: E402


def test_every_published_week_reproduces():
    weeks = sorted(glob.glob(os.path.join(os.path.dirname(__file__), "..", "index", "*", "*.json")))
    assert weeks
    for w in weeks:
        assert reproduce_index.main(w) == 0, w
