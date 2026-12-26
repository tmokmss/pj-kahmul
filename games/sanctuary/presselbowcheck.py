import os

from lipverify import adjust, counted, folder, menu, replay
from mesahoverfastcheck import approach_press, paths
from presselbow import elbow, encode, fast, keyboard, winner
from pressplunge import Path, ThreadPoolExecutor, json, product, rows, run


def near(q):
    v = elbow((13162, *q))
    a = list(rows(run(v)))
    p = next((p for p in a[13193:] if p[-1].startswith("Running(110,")), None)
    if not p:
        return [q, None, a[-1][:10]]
    w = v[: 2 * p[0]] + fast[2 * 13210 :]
    assert keyboard(w) == w
    r = next(rows(run(w, False)))
    return [q, p[:10], r[:10]]


def approach_fall(s):
    _, state = approach_press(s, paths)
    if state is None:
        return [], None
    return fight(s, state, winner[2 * 12680 : 2 * 13057])


def fight(s, state, attacks):
    p, u = state
    i = p[0]
    v = bytearray(u[: 2 * i] + attacks + keyboard(encode("uf400")))
    if (p[3], p[5]) == (84979, -678):
        v[2 * i + 2] = v[2 * i + 2] & 252 | 1
    assert keyboard(v) == v
    a = list(rows(run(v, seed=s)))
    assert a[i] == p
    h = next((r for r in a[i:] if r[16] == 501), None)
    if not h:
        return [p[:17]], None
    return [p[:17], h[:17]], v[: 2 * h[0]]


def trial(s):
    fixed = [next(rows(run(v, False, seed=s)))[:10] for v in (fast, winner)]
    states, v = approach_fall(s)
    if v is None:
        return [s, fixed, *states]
    p, h = states
    res = []
    for w in (fast, winner):
        z = v[: 2 * h[0]] + w[2 * 13057 :]
        assert keyboard(z) == z
        b = list(rows(run(z, seed=s)))
        assert b[h[0]][:17] == h
        leave = next((r[2] - h[2] for r in b if r[1] == 85), None)
        res.append(
            [leave, b[h[0] + 137][:10] if len(b) > h[0] + 137 else None, b[-1][:10]]
        )
    return [s, fixed, p[:17], h[:17], res]


if __name__ == "__main__":
    a = list(rows(run(winner)))
    b = replay(menu(adjust(winner)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b) and b[-1][1:3] == [91, 5756]
    os.environ["HAZARDS"] = "1"
    jobs = list(
        product(range(13174, 13179), range(13192, 13197), range(2, 7), range(1, 6))
    )
    with ThreadPoolExecutor(3) as pool:
        window = list(pool.map(near, jobs))
        print(
            len(window),
            sum(r[2][1] == 91 for r in window),
            sum(r[2][1:3] == [91, 5756] for r in window),
            flush=True,
        )
        out = list(pool.map(trial, range(391001, 391065)))
    print(sum(len(r) >= 3 for r in out), sum(len(r) == 5 for r in out))
    Path("presselbowcheck.json").write_text(
        json.dumps({"story": b[-1][:17], "window": window, "seeds": out}) + "\n"
    )
