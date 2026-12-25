from itertools import product

from combat import foe
from select_run import compact
from shortorbit import (
    Path,
    ThreadPoolExecutor,
    encode,
    json,
    keyboard,
    rows,
    run,
    shift,
)

start = shift(40)[: 2 * 13754] + encode(
    json.loads(Path("orbitbeam-search.json").read_text())[-1][5]
)
assert start == keyboard(start)


def variant(c):
    t, n, d, m = c
    b = bytearray(start[: 2 * 13931])
    for i in range(t, min(13931, t + n)):
        b[2 * i] = b[2 * i] & 243 | d
    if m:
        b[t * 2 + 1] |= 1
        b[(t + m) * 2 + 1] |= 2
    return b


def test(c):
    b = variant(c)
    p = next(rows(run(b, False)))
    if p[7] < 3 or p[16] not in (313, 400, 401):
        return
    eyes = foe(p, 3)
    return [sum(max(0, e[3] - 899) for e in eyes), len(eyes), c, p[:19], eyes]


if __name__ == "__main__":
    jobs = list(
        product(range(13780, 13920, 2), [2, 4, 8, 12, 16], [0, 4, 8], [0, 4, 8])
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("orbitburst-search.json").write_text(json.dumps(out[:80]) + "\n")
    Path("orbitburst.txt").write_text(compact(variant(out[0][2])))
