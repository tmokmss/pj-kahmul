import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from detach import encode, keyboard, off, on, rows, run

w = encode(Path("detachdoor.txt").read_text())


def pit(c):
    start, n, brake = c
    return (
        w[: 2 * start]
        + keyboard(encode("lj")) * (n - 1)
        + keyboard(encode("lji"))
        + off
        + encode("l")
        + keyboard(encode("li"))
        + on
        + encode("l") * brake
        + encode("r") * (110 - brake)
    )


def test(c):
    b = pit(c)
    a = list(rows(run(b)))
    for r in a[470:]:
        if r[7] < 50:
            return
        if r[4] >= 380 * 512:
            return [r[2], r[3], r[8], r[0], c]


if __name__ == "__main__":
    for lo, hi in [(260, 282), (298, 311)]:
        with ThreadPoolExecutor(6) as pool:
            out = sorted(
                filter(
                    None,
                    pool.map(
                        test, product(range(lo, hi), range(1, 11), range(0, 49, 4))
                    ),
                )
            )
        print(len(out), out[:3])
        Path(f"detachpit{lo}.json").write_text(json.dumps(out) + "\n")
