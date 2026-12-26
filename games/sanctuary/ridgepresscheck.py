import re

from ridgebrace import adapt, brace, crossing, shoot
from ridgeguardend import (
    Path,
    ThreadPoolExecutor,
    defend,
    encode,
    finish,
    json,
    keyboard,
    land,
    rows,
    run,
)
from select_run import compact


def prepare(s):
    d, keys = crossing((s, 0, 11))
    return approach(s, d, keys)


def approach(s, d, keys):
    if d[2][1] != 82:
        return d, None
    z = keys + adapt(d[2], (36, 1, 1, 8))
    a = list(rows(run(z, seed=s)))
    hit = next((r[2] for r in a if re.search(r"\|322,864,184,\d+,2\b", r[-1])), None)
    if hit is None:
        return d, None
    state = next((r for r in a if r[2] == hit + 241 and r[1] == 82), None)
    if state is None or state[11] != 12:
        return d, None
    k = state[0] + 6
    v = shoot(z, k, (2, 4))
    w = finish(
        defend(land(v, k, (392, 4)), k, (2, 44, 25, "l")), (".", 1, 21, 5)
    ) + keyboard(encode("l19 .5 uf40"))
    assert keyboard(w) == w
    return d + [state[:15]], (v, k, w)


def test(s):
    d, inputs = prepare(s)
    if inputs is None:
        return d
    v, k, w = inputs
    stats = []
    for u in [brace(v, k, (1, 185, 12, ".")), w]:
        a = list(rows(run(u, seed=s)))
        stats.append(
            [
                next(
                    (r[:15] for r in a if r[7] > 0 and r[1] == 82 and r[3] < 512 * x),
                    None,
                )
                for x in [640, 448, 320]
            ]
            + [
                next((r[:15] for r in a if r[1] == 82 and r[16] == 101), None),
                a[-1][:15],
            ]
        )
    if s == 316003:
        Path("ridgepress.txt").write_text(compact(w))
    return d + stats


if __name__ == "__main__":
    ref = test(316003)
    print(ref[-1], flush=True)
    with ThreadPoolExecutor(4) as pool:
        data = list(pool.map(test, range(317001, 317065)))
    ok = [r for r in data if len(r) == 6]
    print(
        sum(r[2][1] == 82 for r in data),
        len(ok),
        [[sum(r[i][j] is not None for r in ok) for j in range(4)] for i in [4, 5]],
    )
    Path("ridgepresscheck.json").write_text(json.dumps([ref, *data]) + "\n")
