import json
import os
from collections import Counter
from pathlib import Path

from blastmargin import best, new
from phasebullet import bullet_engine
from run import rows, run


def align(v, t):
    a = list(rows(run(v)))
    death = next((r[0] for r in a[6035:] if r[16] == 501), None)
    if death is None:
        return None, a[-1][1:3], a[-1][1:3]
    adjusted = v[: 2 * death] + v[2 * t :]
    b = next(rows(run(adjusted, False)))
    return death, a[-1][1:3], b[1:3]


if __name__ == "__main__":
    inputs = [v + bytes(150) for v in (new, best)]
    data = []
    with bullet_engine(inputs, 5950, 5995):
        for seed in range(214001, 214065):
            os.environ["BULLET_TEST"] = str(seed)
            data.append([seed, align(inputs[0], 6193), align(inputs[1], 6189)])
    for k in (1, 2):
        print(Counter((a[k][1][0], a[k][2][0]) for a in data))
        print(Counter(a[k][2][1] for a in data if a[k][2][0] == 91))
    Path("blastalign.json").write_text(json.dumps(data) + "\n")
