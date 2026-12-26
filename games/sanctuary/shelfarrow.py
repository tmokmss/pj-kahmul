import os
from tempfile import TemporaryDirectory

import run
from shelffuel import (
    Path,
    ThreadPoolExecutor,
    crossing,
    enter,
    fast,
    json,
    keyboard,
    rows,
    unpack,
)
from shelfhit import change, observe
from shelfsource import build, trace


def play(seed):
    _, w, p = crossing(seed, 112, fast, ref, buttons)
    if p[1] != 82:
        return [seed]
    v = w + enter(p, 2)
    i = p[0] + 9455 - 8303 + 4 * (p[8] < 9) + 216 * (p[7] <= 22)
    assert v[2 * i : 2 * i + 2] == fast[18910:18912]
    return [seed, p, v, i, run.run(v[: 2 * i], seed=seed)]


def detect(case):
    if len(case) == 1:
        return []
    seed, _p, v, i, original = case
    chunks = run.run(v[: 2 * i], seed=seed).split("~")
    assert "".join(chunks[::2]) == original
    r = next(rows(original.splitlines()[-1]))
    threats = []
    for x in chunks[1::2]:
        z, n, k, u, y, vx, act, vy = map(int, x[2:].split())
        if z != i or k != 312 or act != 11:
            continue
        for t in range(1, 21):
            dx = u + vx * t - r[3] + 1535 * t
            dy = (
                y
                + vy * t
                + 16 * t * (t + 1)
                - r[4]
                - sum(min(1535, 80 * j) for j in range(t))
            )
            if max(abs(dx), abs(dy)) <= 4096:
                threats.append([n, t, dx, dy])
                break
    return threats


def compare(q):
    case, threats = q
    if len(case) == 1:
        return case
    seed, p, v, i, _ = case
    before = observe(v, seed, p)
    after = before
    if threats:
        w = change(v, i, 0, 9)
        j = 2 * (i + 22)
        w = w[:j] + bytes([1, 0]) * 13 + w[j:]
        assert keyboard(w) == w
        after = observe(w, seed, p)
    return [seed, threats, before, after]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with TemporaryDirectory() as tmp, ThreadPoolExecutor(4) as pool:
        exe = build(Path(tmp))
        trace(exe)
        ref = list(rows(run.run(fast)))
        buttons = unpack(fast)
        cases = list(pool.map(play, range(387001, 387065)))
        old = run.exe
        try:
            run.exe = exe
            threats = list(pool.map(detect, cases))
        finally:
            run.exe = old
        out = list(pool.map(compare, zip(cases, threats)))
        Path("shelfarrow.json").write_text(json.dumps(out) + "\n")
        ok = [z for z in out if len(z) > 1]
        print(len(ok), sum(bool(z[1]) for z in ok))
        for j in (2, 3):
            print(
                sum(8 in [h[1] for h in z[j][1]] for z in ok),
                sum((z[j][0][0] or 999) <= 550 for z in ok),
                [sum(bool(z[j][0][i]) for z in ok) for i in range(3)],
            )
