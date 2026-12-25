import json
from collections import Counter
from pathlib import Path

from blastproof import base, best, new
from phasebullet import compare

if __name__ == "__main__":
    runs = [best, base, new]
    inputs = [v[: 2 * t] for t, v in zip([6442, 6418, 6410], runs, strict=True)] + [
        v + bytes(150) for v in runs
    ]
    states, trials = compare(inputs, 5954, 5995, range(211001, 211065))
    for col in zip(*trials.values(), strict=True):
        print(Counter((stage, t if stage in (85, 91) else None) for stage, t in col))
    Path("blastroom.json").write_text(
        json.dumps({"states": states, "trials": trials}) + "\n"
    )
