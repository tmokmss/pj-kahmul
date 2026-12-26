import os

from paireyefire import (
    Path,
    ThreadPoolExecutor,
    change,
    json,
    keyboard,
    product,
    rows,
    run,
)
from pairfinishcheck import (
    adjust,
    carry,
    counted,
    data,
    encode,
    folder,
    menu,
    pair,
    replay,
    trial,
)

gaze = encode(Path("gazeend.txt").read_text())


def compare(s):
    fixed = [next(rows(run(v, False, seed=s)))[:17] for v in [pair, gaze]]
    r = carry(s)
    out = [s, fixed, r[4][0], r[4][2]]
    if not r[4][2]:
        return out
    _, v, a = trial(r, data["search"][0])
    start = next((t for t in a if t[1] == 88), None)
    if not start:
        return out
    w = gaze[:7476] + v[4472 : 2 * start[0]] + gaze[2 * 13883 :]
    assert keyboard(w) == w
    a = list(rows(run(w, seed=s)))
    out.append(
        [next((r[:17] for r in a if r[1] == 87 and r[16] == 311), None), a[-1][:17]]
    )
    return out


def nearby(q):
    i, j, k = q
    v = bytearray(change((13, 0, 17757 + k)))
    for t in range(17395, 17468, 6):
        v[2 * t : 2 * t + 2] = bytes.fromhex("0000")
    for t in range(17395 + j, 17468 + j, 6):
        v[2 * t : 2 * t + 2] = bytes.fromhex("8480")
    v[2 * 17112 : 2 * 17125] = (
        pair[2 * 17112 : 2 * (17114 + i)]
        + gaze[2 * 17114 : 2 * 17123]
        + pair[2 * (17117 + i) : 2 * 17119]
    )
    assert keyboard(v) == v
    if q == (0, 0, 0):
        assert v[: len(gaze)] == gaze
    a = list(rows(run(v)))
    return [
        q,
        next((r[:19] for r in a if r[1] == 87 and r[16] == 400), None),
        a[-1][:17],
    ]


if __name__ == "__main__":
    assert keyboard(gaze) == gaze == change((13, 0, 17757))[: len(gaze)]
    a = list(rows(run(gaze)))
    b = replay(menu(adjust(gaze)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b) and b[-1][1:3] == [91, 5780]
    print(b[-1][:17], flush=True)
    controls = []
    for n, t in product([0, 13], [17755, 17757]):
        a = list(rows(run(change((n, 0, t)))))
        controls.append(
            [
                n,
                t,
                [
                    r[:17]
                    for r in a[17760:17863]
                    if r[11] == 10 and r[14] < a[r[0] - 1][14]
                ],
                a[-1][:17],
            ]
        )
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        window = list(pool.map(nearby, product(range(-2, 3), repeat=3)))
        print(
            sum(t[-1][1] == 91 for t in window),
            sum(t[-1][1:3] == [91, 5780] for t in window),
            flush=True,
        )
        out = list(pool.map(compare, range(360001, 360065)))
    print(
        {p[1] for t in out for p in t[1]},
        sum(t[2][1] == 82 for t in out),
        sum(len(t) == 5 for t in out),
    )
    Path("gazecheck.json").write_text(
        json.dumps(
            {"story": b[-1][:17], "window": window, "controls": controls, "seeds": out}
        )
        + "\n"
    )
