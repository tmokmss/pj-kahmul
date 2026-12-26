from collections import Counter

from flarecheck import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    keys,
    product,
    rows,
    run,
)

base = keys[-1]


def aim(q):
    start, n, d, offset = q
    v = bytearray(base[:30656])
    for i in range(start, min(15324, start + n)):
        v[2 * i] = (v[2 * i] & 240) | (v[2 * i] & 3 if d is None else d)
        if offset != 2:
            for k in [2 * i, 2 * i + 1]:
                v[k] = (v[k] & 127) | (((i + offset) % 2) * 128)
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = aim(q)
    r = next(rows(run(v, False)))
    return r[16]


if __name__ == "__main__":
    turns = list(
        product(range(15302, 15318), [1, 2, 4, 6, 9, 14], [0, 1, 2], [0, 1, 2])
    )
    horizontal = [
        (i, j - i, None, o)
        for i, j, o in product(range(15278, 15306), range(15296, 15314, 2), range(3))
        if i < j
    ]
    out = {}
    with ThreadPoolExecutor(5) as pool:
        for name, jobs in [("turns", turns), ("horizontal", horizontal)]:
            actions = list(pool.map(test, jobs))
            out[name] = {
                "trials": len(jobs),
                "actions": Counter(actions),
                "earlier": [q for q, r in zip(jobs, actions, strict=True) if r == 401],
            }
    print(out)
    Path("flareeye.json").write_text(json.dumps(out) + "\n")
