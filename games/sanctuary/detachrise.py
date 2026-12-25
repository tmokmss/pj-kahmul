import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from detach import encode, keyboard, off, on, rows, run
from select_run import compact

w = encode(Path("detachgate.txt").read_text())


def skip(n):
    return (
        keyboard(encode("rj")) * (n - 1)
        + keyboard(encode("rji"))
        + off
        + encode("r")
        + keyboard(encode("ri"))
        + on
    )


def route(c):
    n, h, u = c
    return (
        w
        + skip(n)
        + keyboard(encode(f"r6 rj{h} r"))
        + (keyboard(encode(f"uj{u} r")) if u else b"")
        + keyboard(encode("rj55 r10 rj r rj50 r10"))
    )


def test(c):
    b = route(c)[: 2 * (3426 + 216 + 120)]
    r = next(rows(run(b, False)))
    if r[7] >= 40:
        return [-r[3], r[2], r[4] // 512, r[8], c]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = sorted(
            filter(None, pool.map(test, product(range(1, 31), range(1, 20), [0, 3, 6])))
        )
    print(len(out), out[:5])
    Path("detachrise.json").write_text(json.dumps(out) + "\n")
    if out:
        Path(".local/rise.txt").write_text(compact(route(out[0][-1])))
