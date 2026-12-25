from collections import Counter

from pressfinecheck import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    product,
    rows,
    run,
    selected,
)
from run import encode


def attempt(c):
    start, n, aim, menu = c
    v = bytearray(selected[: 2 * 13425])
    for t in reversed(range(start, start + n)):
        i = t * 2
        v[i] = (v[i] & 64) | aim | 128
        v[i + 1] |= 128
        if menu:
            v[i] |= 32
            v[i + 1] |= 16
            v[i + 2 : i + 2] = encode(". e")
    assert keyboard(v) == v
    a = list(rows(run(v).split("@ 13359 ", 1)[1]))
    events = [r for r in a if r[-1].startswith(("Running(1000,", "Running(1001,"))]
    flag = next((i for i, r in enumerate(a) if r[24]), None)
    return [
        c,
        [[r[0], r[2], r[15], r[16], r[24]] for r in events],
        [] if flag is None else [r[15:17] for r in a[flag : flag + 4]],
        any(r[24] and r[15] == 0 for r in a),
    ]


if __name__ == "__main__":
    cases = list(product(range(13380, 13397), [1, 2, 4, 8], [1, 2, 4, 8], [0, 1]))
    with ThreadPoolExecutor(5) as pool:
        out = list(pool.map(attempt, cases))
    print(
        len(out),
        Counter(len(e) for c, e, f, z in out),
        sum(z for c, e, f, z in out),
        Counter(f[0][1] for c, e, f, z in out if f),
        min(min(p[0] for p in f) for c, e, f, z in out if f),
    )
    Path("doublekill.json").write_text(json.dumps(out) + "\n")
