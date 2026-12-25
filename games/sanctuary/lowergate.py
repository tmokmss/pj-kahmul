import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from data import root, script
from mesacheck import best, encode, keyboard, rows, run
from seamreach import collide, grid, tiles


def reach(opened):
    terrain = bytearray(grid)
    for y in range(9, 12):
        assert (
            f"<CMP0117:{y:04}:0028"
            in script(root / "Hell3.tsc").split("#0290")[1].split("#")[0]
        )
        assert tiles[terrain[160 * y + 117]] == 65
        if opened:
            terrain[160 * y + 117] = 28
    boundary = {(3840, y) for y in range(240, 417)}
    seen = set()
    minx = 3840
    for step in range(100):
        coming = set()
        for x, y in boundary:
            for i in range(x - 6, x + 7):
                for j in range(y - 6, y + 7):
                    if (i, j) in seen:
                        continue
                    seen.add((i, j))
                    for u, v in collide(i, j, terrain):
                        if u <= 3840 and 224 <= v <= 432:
                            coming.add((u, v))
        if not coming:
            return step, minx / 2, False
        minx = min(minx, min(u for u, v in coming))
        if minx <= 3720:
            return step + 1, minx / 2, True
        boundary = coming


def test(c):
    t, d, n = c
    prefix = best[: 2 * t] + keyboard(encode(f"l{d} dj{n} l90"))
    a = list(rows(run(prefix).split(f"@ {t - 1} ", 1)[1]))
    low = [r for r in a if r[4] > 112 * 512 and r[7]]
    first = next(
        (r[:10] for r in low if r[3] <= 1885 * 512 and r[4] >= 184 * 512), None
    )
    return [
        c,
        min((r[3] for r in low), default=None),
        first,
        any(r[-1].startswith("Running(290,") for r in a),
    ]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = list(
            pool.map(test, product(range(7046, 7068), range(29, 53, 2), [1, 6, 15, 30]))
        )
    hits = sorted((p[2][2], p) for p in out if p[2])
    print(
        len(out),
        len(hits),
        hits[:1],
        min(p[1] for p in out if p[1]) / 512,
        sum(p[3] for p in out),
        flush=True,
    )
    model = [reach(opened) for opened in (False, True)]
    print(model)
    Path("lowergate.json").write_text(
        json.dumps({"inputs": out, "model": model}) + "\n"
    )
