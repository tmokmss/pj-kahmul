import json
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from crownalignseed import best
from driftpair import crossing, retry, switches
from flarecheck import adjust, counted, folder, menu, replay
from mesahoverexit import finish
from mesahurtseed import measure
from ridgepresscheck import approach
from run import encode, rows, run

new = encode(Path("mesahoverfinish.txt").read_text())
paths = [(best, 10981), (new, 11190)]


def approach_press(s, paths):
    fixed = [next(rows(run(w, False, seed=s)))[:17] for w, _ in paths]
    d, k = crossing((s, 0, 11))
    a = list(rows(run(k, seed=s)))
    choices = [(d[2], k)]
    for t in sorted({p for p, hit, x in switches(a, k)}):
        v, b = retry(s, k, t)
        choices.append((b[-1][:15], v))
    r, v = max(choices, key=lambda p: (p[0][1] == 82, p[0][7], -p[0][2]))
    result = [s, fixed, r]
    if r[1] != 82:
        return result, None
    result.append([measure(v + w[2 * 6805 :], s) for w, _ in paths])
    _, inputs = approach(s, [s, None, r], v)
    if inputs is None:
        return result, None
    u = inputs[2]
    start = next((p for p in rows(run(u, seed=s)) if p[1] == 82 and p[16] == 101), None)
    if not start:
        return result, None
    return result, (start, u)


def trial(s):
    result, state = approach_press(s, paths)
    if state is None:
        return result
    start, u = state
    stats = []
    for w, i in paths:
        z = u[: 2 * start[0]] + w[2 * i :]
        a = list(rows(run(z, seed=s)))
        assert a[start[0]] == start
        stats.append(
            [
                next((p[:17] for p in a if p[1] == 82 and p[16] == 501), None),
                next((p[:17] for p in a if p[1] == 85), None),
                a[-1][:17],
            ]
        )
    return result + [start[:17], stats]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    assert new == finish((11677, 11718, 11735, 11759))[: len(new)]
    for w, i in paths:
        a = list(rows(run(w)))
        assert next(p[0] for p in a if p[1] == 82) == 6805
        assert next(p[0] for p in a if p[1] == 82 and p[16] == 101) == i
    b = replay(menu(adjust(new)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b) and b[-1][1:3] == [91, 5804]
    with ThreadPoolExecutor(3) as pool:
        out = list(pool.map(trial, range(341001, 341065)))
    print(
        b[-1][:17],
        len(out),
        sum(len(t) >= 4 for t in out),
        sum(len(t) == 6 for t in out),
    )
    for i in range(2):
        print(
            {t[1][i][1] for t in out},
            sum(len(t) >= 4 and bool(t[3][i][0]) for t in out),
            [sum(len(t) == 6 and bool(t[5][i][j]) for t in out) for j in (0, 1)],
        )
    Path("mesahovercheck.json").write_text(
        json.dumps({"story": b[-1][:17], "seeds": out}) + "\n"
    )
