import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from mesahoverfastcheck import edits, fast
from mesahoversave import save
from run import rows, run


def window(q):
    v = save(([(i + n, d) for (i, d), n in zip(edits, q[:3], strict=True)], 5 - q[3]))
    if not any(q):
        assert v == fast
    return [q, next(rows(run(v, False)))[:17]]


if __name__ == "__main__":
    with ThreadPoolExecutor(3) as pool:
        out = list(pool.map(window, product(range(-2, 3), repeat=4)))
    print(
        len(out),
        sum(r[1] == 91 for q, r in out),
        sum(r[1:3] == [91, 5799] for q, r in out),
        min(r[2] for q, r in out if r[1] == 91),
    )
    print([q for q, r in out if sum(abs(x) for x in q) == 1 and r[1:3] == [91, 5799]])
    Path("mesahoverwindow.json").write_text(json.dumps(out) + "\n")
