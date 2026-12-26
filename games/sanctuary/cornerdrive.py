import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import encode, rows, run
from turnearly import winner


def drive(q):
    k, t, start = q
    v = (
        winner[: 2 * 311]
        + encode("l") * (k - 311)
        + encode("r") * (t - k)
        + winner[2 * 403 : 2 * 557]
        + encode("r") * (start - t - 154)
        + keyboard(encode("rj")) * (586 - start)
    )
    assert len(v) == 1172 and keyboard(v) == v
    return v


def test(q):
    p = next(rows(run(drive(q), False)))
    if p[2] == 155 and p[3] >= 73166 and p[7] == 50:
        return [-p[3], q, p[:15]]


if __name__ == "__main__":
    jobs = list(product(range(351, 378), range(396, 409, 2), range(563, 572)))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    Path("cornerdrive.json").write_text(json.dumps(out) + "\n")
    print(len(jobs), len(out), out[:1])
