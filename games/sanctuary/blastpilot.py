import json
import os
from collections import Counter
from pathlib import Path

import run
from blastproof import new
from phasebullet import bullet_engine


def test(seed):
    os.environ["BULLET_TEST"] = str(seed)
    v = new + bytes(150)
    a = list(run.rows(run.run(v)))
    death = next((r[0] for r in a[6039:] if r[16] == 501), None)
    before = a[-1][1:3]
    if death is None:
        return seed, death, None, before, before
    adjusted = v[: 2 * death] + v[12386:]
    b = list(run.rows(run.run(adjusted)))
    entry = next((r[0] for r in b if r[1] == 85), None)
    if entry is None:
        return seed, death, None, before, b[-1][1:3]
    after = next(run.rows(run.run(adjusted[: 2 * entry] + v[12820:], False)))
    return seed, death, entry, before, after[1:3]


if __name__ == "__main__":
    with bullet_engine([new], 5954, 5995):
        data = [test(seed) for seed in range(212001, 212065)]
    print(Counter((x[3][0], x[4][0]) for x in data))
    print(Counter(x[4][1] for x in data if x[4][0] == 91))
    Path("blastpilot.json").write_text(json.dumps(data) + "\n")
