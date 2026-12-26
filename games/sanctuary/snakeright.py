import json
from itertools import product
from pathlib import Path

from salvoapproach import base, rows, run


def arm(q):
    a, b, c, d, shield = q
    v = bytearray(base[: 2 * 7410])
    for start, end, keep in [
        (763, 1384, a),
        (1386, 1432, b),
        (1434, 1528, c),
        (1530, 1545, d),
    ]:
        if not keep:
            continue
        v[2 * start + 1] = v[2 * start + 1] & 252 | (0 if start == 763 else 2)
        v[2 * end + 1] = 1
        for k in (793, 1477):
            if start < k < end:
                v[2 * k - 1] |= 2
                v[2 * k + 1] |= 1
    if shield:
        v[2 * 3615 + 1] |= 2
        v[2 * 3621 + 1] |= 1
    return bytes(v)


if __name__ == "__main__":
    out = []
    for q in product(range(2), repeat=5):
        v = arm(q)
        r = next(rows(run(v, False)))
        out.append([q, r[:15]])
    print(
        len(out),
        sum(r[1] == 82 for q, r in out),
        max((r[12], r[13], q) for q, r in out if r[1] == 82 and r[11] == 1),
    )
    Path("snakeright.json").write_text(json.dumps(out) + "\n")
