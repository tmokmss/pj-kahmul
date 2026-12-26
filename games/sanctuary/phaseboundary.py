import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from detach import off
from keymap import keyboard
from run import encode, rows, run

base = encode(Path("trimsix.txt").read_text())


def trial(c):
    i, t, key = c
    menu = bytearray(keyboard(encode("i")) + off)
    menu[2 * t : 2 * t + 2] = keyboard(encode(key))
    end = 14140 + len(menu) // 2 + 680
    v = base[: 2 * i] + menu + base[2 * i : 2 * end]
    a = list(rows(run(v).split("@ 14139 ", 1)[1]))
    first = a[0]
    r = next((r for r in a if r[16] >= 421), a[-1])
    return [c, r[16], r[2] - first[2], r[0] - first[0], min(s[21] for s in a), r[7]]


if __name__ == "__main__":
    jobs = list(
        product(
            [14140, 14190, 14241, 14242, 14783],
            range(1, 64),
            ["i", "e", "ij", "is", "ej"],
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = list(pool.map(trial, jobs))
    print(
        len(jobs),
        Counter((r[1], r[2]) for r in out).most_common(6),
        sum(r[1] >= 421 and r[2] < 644 for r in out),
        sum(r[4] == 260 for r in out),
    )
    Path("phaseboundary.json").write_text(json.dumps(out) + "\n")
