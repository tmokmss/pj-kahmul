import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import encode, rows, run
from turnearly import winner


def kick(q):
    d, n, left, count, right = q
    k = left + count - 1
    return (
        winner[: 2 * d]
        + keyboard(encode("dj"))
        + keyboard(encode("ldj")) * (n - 1)
        + encode("l") * (left - d - n)
        + keyboard(encode("lj")) * (count - 1)
        + winner[2 * 247 : 2 * 311]
        + encode("l") * (364 - 64 - k)
        + winner[2 * 364 : 2 * right]
        + keyboard(encode("rj")) * (586 - right)
    )


def test(q):
    v = kick(q)
    assert len(v) == 1172
    p = next(rows(run(v, False)))
    if p[2] == 155 and p[7] == 50 and p[3] >= 73166:
        return [-p[3], q, p[:15]]


if __name__ == "__main__":
    assert kick((219, 2, 244, 4, 568)) == winner[:1172]
    jobs = list(
        product(
            range(215, 221), [1, 2, 4, 8], range(238, 248), range(1, 7), range(566, 569)
        )
    )
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    Path("shaftkick.json").write_text(json.dumps(out) + "\n")
    print(len(jobs), len(out), out[:2])
