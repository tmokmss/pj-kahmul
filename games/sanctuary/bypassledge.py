import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from random import Random

from bypasslife import base
from run import encode, rows, run


def ledge(c):
    t, j, h, l, k = c
    return (
        base[: 2 * 1095]
        + encode("rs") * (t - 1095)
        + encode("rjs") * j
        + encode("rs") * h
        + encode("ls") * l
        + encode("rs") * k
        + encode("rjs50 rf140")
    )


def test(c):
    r = next(rows(run(ledge(c)[:2580], False)))
    if "901," in r[-1][:24] and r[1] == 80:
        return r[2], r[3], r[4], r[5], r[6], r[8], c


if __name__ == "__main__":
    g = Random(196)
    cases = [
        (
            g.randint(1095, 1105),
            g.randint(1, 12),
            g.randint(0, 10),
            g.randint(6, 34),
            g.randint(1, 20),
        )
        for _ in range(5000)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:2])
    Path(".local/bypassledge").write_text(json.dumps(out))
