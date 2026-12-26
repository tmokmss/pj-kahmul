import os

from gazecheck import (
    adjust,
    carry,
    counted,
    data,
    encode,
    folder,
    gaze,
    menu,
    replay,
    trial,
)
from gazeclose import close
from gazeorder import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    order,
    product,
    rows,
    run,
)

best = encode(Path("orderend.txt").read_text())


def compare(s):
    fixed = [next(rows(run(v, False, seed=s)))[:17] for v in [gaze, best]]
    r = carry(s)
    out = [s, fixed, r[4][0], r[4][2]]
    if not r[4][2]:
        return out
    _, v, a = trial(r, data["search"][0])
    start = next((t for t in a if t[1] == 88), None)
    if not start:
        return out
    for z in [gaze, best]:
        w = z[:7476] + v[4472 : 2 * start[0]] + z[2 * 13883 :]
        assert keyboard(w) == w
        b = list(rows(run(w, seed=s)))
        out.append(
            [next((r[:17] for r in b if r[1] == 87 and r[16] == 203), None), b[-1][:17]]
        )
    return out


def nearby(q):
    i, n, t = q
    v = bytearray(order((7, t, n, 4)))
    v[2 * (17746 - 9) : 2 * (17756 - 9)] = close((7, i, 6, t))[
        2 * (17746 - 9) : 2 * (17756 - 9)
    ]
    assert keyboard(v) == v
    if q == (17748, 8, 17763):
        assert v[: len(best)] == best
    r = next(rows(run(v, False)))
    return [q, r[:17]]


if __name__ == "__main__":
    assert keyboard(best) == best == order((7, 17763, 8, 4))[: len(best)]
    a = list(rows(run(best)))
    b = replay(menu(adjust(best)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b) and b[-1][1:3] == [91, 5779]
    print(b[-1][:17], flush=True)
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        window = list(
            pool.map(
                nearby, product(range(17746, 17751), range(6, 11), range(17761, 17766))
            )
        )
        print(
            sum(t[-1][1] == 91 for t in window),
            sum(t[-1][1:3] == [91, 5779] for t in window),
            flush=True,
        )
        out = list(pool.map(compare, range(361001, 361065)))
    print(
        {p[1] for t in out for p in t[1]},
        sum(t[2][1] == 82 for t in out),
        sum(len(t) == 6 for t in out),
    )
    Path("ordercheck.json").write_text(
        json.dumps({"story": b[-1][:17], "window": window, "seeds": out}) + "\n"
    )
