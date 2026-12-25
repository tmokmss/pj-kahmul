import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from random import Random

from run import encode, rows, run

base = encode(Path("driftlate.txt").read_text())


def approach(c):
    t, j, l, h, cnt = c
    return base[: 2 * t] + encode(f"l{j} lj{l} l{h} lj{cnt} l70")


def test(c):
    b = approach(c)
    r = next(rows(run(b[: 2 * 3540], False)))
    return r[3], r[4], r[7], r[8], c


if __name__ == "__main__":
    g = Random(812)
    cases = [
        (
            g.randint(3380, 3410),
            g.randint(1, 23),
            g.randint(12, 56),
            g.randint(1, 36),
            g.randint(6, 46),
        )
        for _ in range(3500)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(
        out[:3],
        min(z for z in out if z[2] == 45),
        sum(z[0] < 2080 * 512 and z[1] <= 144 * 512 for z in out),
    )
    Path(".local/highstep").write_text(json.dumps(out))
