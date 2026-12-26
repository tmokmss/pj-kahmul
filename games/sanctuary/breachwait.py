import json
import os
import re
from pathlib import Path

from breachjump import base, jump
from run import rows, run


def measure(v):
    a = list(rows(run(v)))
    return {
        "fuses": [
            next(r[2] for r in a if re.search(rf"\|322,{x},{y},\d+,2\b", r[-1]))
            for x, y in [(864, 184), (672, 200)]
        ],
        "positions": [a[i][:15] for i in [9619, 9639, 9938, 10042]],
        "end": a[-1][:15],
    }


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    v = jump((3, 9402, 9407, 9414, 4))
    out = [measure(w) for w in [base, v, v[:19140] + base[19140:]]]
    assert out[0]["positions"][:3] == out[2]["positions"][:3]
    print([(t["fuses"], t["positions"][1][7], t["end"][1:3]) for t in out])
    Path("breachwait.json").write_text(json.dumps(out) + "\n")
