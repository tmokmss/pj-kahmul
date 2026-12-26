import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from pressglide import record
from run import encode, rows, run


def rise(q):
    start, up = q
    v = bytearray(record[: 2 * (11640 + start - 1)])
    v += (
        keyboard(encode(f"lji . e uj{up - 1} uji . e"))
        if up > 1
        else keyboard(encode("lji . e uji . e"))
    )
    v += keyboard(encode(f"lj{67 - start - up}"))
    v += record[2 * 11707 :]
    assert len(v) == len(record) + 8 and keyboard(v) == v
    return v


def measure(q):
    v = rise(q)
    p = next(rows(run(v[: 2 * 11668], False)))
    return [q, p[:15]]


if __name__ == "__main__":
    jobs = list(product(range(7, 19), range(1, 10)))
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(measure, jobs))
    Path("gatevolley.json").write_text(json.dumps(out) + "\n")
    print(
        [
            (q, p[2], p[3] // 512, p[4] // 512)
            for q, p in out
            if 168 <= p[4] // 512 <= 173
        ]
    )
