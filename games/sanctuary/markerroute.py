import json
import struct
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from data import root, script
from keymap import keyboard
from run import encode, rows, run

base = encode(Path("keyboard.txt").read_text())


def test(c):
    t, h, j, k = c
    action = keyboard(encode(f"j{h} . uj{j} . {k} . d .55"))
    v = base[:13768] + bytes(2 * t) + action
    a = list(rows(run(v)))[6884:]
    near = min(a, key=lambda r: abs(r[3] - 160 * 512) + abs(r[4] - 432 * 512))
    return (
        c,
        near[:9],
        a[-1][:9],
        sorted(
            {
                r[-1].split("(")[1].split(",")[0]
                for r in a
                if r[-1].startswith("Running(")
            }
        ),
    )


if __name__ == "__main__":
    s = script(root / "Hell42.tsc")
    assert s.split("#0200")[1].split("#0300")[0].strip() == ""
    npcs = [
        n
        for n in struct.iter_unpack("<6H", (root / "Hell42.pxe").read_bytes()[8:])
        if n[3] in (200, 300)
    ]
    cases = list(
        product(
            [0, 1, 3],
            range(1, 6),
            range(1, 12),
            ["d", "u", "s", "j", "dp", "dt", "dq", "dj", "ds"],
        )
    )
    with ThreadPoolExecutor(5) as pool:
        result = list(pool.map(test, cases))
    print(
        npcs,
        len(result),
        Counter(r[2][1] for r in result),
        Counter(e for r in result for e in r[3]),
        sum(
            abs(r[1][4] - 432 * 512) < 2 * 512 and abs(r[1][3] - 160 * 512) < 2 * 512
            for r in result
        ),
    )
    Path("markerroute.json").write_text(
        json.dumps({"placement": npcs, "tests": result}) + "\n"
    )
