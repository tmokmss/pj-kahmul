import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from dashbridge import link
from keymap import keyboard
from run import rows, run
from select_run import compact

base = link((1, 1, 0))


def exchange(c):
    b, e, change = c
    w = base.copy()
    if change:
        w[2 * b + 1] |= 2
        w[2 * e + 1] |= 1
    else:
        for i in range(b, e, 2):
            w[2 * i] &= 127
            w[2 * i + 1] &= 127
    assert keyboard(w) == w
    return w


def test(c):
    r = next(rows(run(exchange(c), False)))
    return -r[1], r[2], r[16], r[15], c


if __name__ == "__main__":
    cases = [
        (b, e, change)
        for start, end in [(9436, 9488), (9836, 9854)]
        for change in (0, 1)
        for b in range(start, end, 2 if not change else 1)
        for e in range(b + 2, min(b + 17, end + 1), 2 if not change else 1)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), sum(r[0] == -91 for r in out), out[:5])
    Path(".local/dashexchange").write_text(json.dumps(out))
    if out[0][0] == -91 and out[0][1] < 6394:
        v = exchange(out[0][-1])
        n = next(r[0] for r in rows(run(v)) if r[1] == 91)
        Path("dashexchange.txt").write_text(compact(v[: 2 * n]))
