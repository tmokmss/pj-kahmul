import json
from collections import Counter
from pathlib import Path

from blastland import base, land
from phasebullet import compare

if __name__ == "__main__":
    cases = [
        c
        for stage, t, _, c in json.loads(Path(".local/blastland").read_text())
        if stage == -91 and t == 6441
    ]
    inputs = [base + bytes(150)] + [land(c) for c in cases]
    states, trials = compare(inputs, 10630, 10674, range(209001, 209065))
    for col in zip(*trials.values(), strict=True):
        print(Counter(t if stage == 91 else None for stage, t in col))
    Path("blastseed.json").write_text(
        json.dumps({"cases": cases, "states": states, "trials": trials}) + "\n"
    )
