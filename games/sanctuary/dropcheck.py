import os

from driftpass import to_press
from ordercheck import (
    Path,
    ThreadPoolExecutor,
    adjust,
    best,
    carry,
    counted,
    encode,
    folder,
    json,
    keyboard,
    menu,
    product,
    replay,
    rows,
    run,
)
from orderdrop import drop

new = encode(Path("dropend.txt").read_text())


def compare(s):
    fixed = [next(rows(run(v, False, seed=s)))[:17] for v in [best, new]]
    r = carry(s)
    state = r[4][0]
    result = [s, fixed, state]
    if state[1] != 82 or not r[4][2]:
        return result
    v = to_press(r)[: 2 * state[0]]
    for z in [best, new]:
        w = v + z[2 * 8307 :]
        assert keyboard(w) == w
        a = list(rows(run(w, seed=s)))
        assert a[state[0]][:15] == state
        result.append(
            [
                next((p[:17] for p in a if p[1] == 82 and p[3] <= 420 * 512), None),
                next((p[:17] for p in a if p[1] == 82 and p[16] == 101), None),
                a[-1][:17],
            ]
        )
    return result


def nearby(q):
    v = drop(q) + bytes(60)
    r = next(rows(run(v, False)))
    return [q, r[:17]]


if __name__ == "__main__":
    assert keyboard(new) == new == drop((1, 12385, 12394)) + bytes(60)
    a = list(rows(run(new)))
    b = replay(menu(adjust(new)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b) and b[-1][1:3] == [91, 5778]
    print(b[-1][:17], flush=True)
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        window = list(
            pool.map(
                nearby, product(range(-1, 4), range(12383, 12388), range(12392, 12397))
            )
        )
        print(
            sum(t[-1][1] == 91 for t in window),
            sum(t[-1][1:3] == [91, 5778] for t in window),
            flush=True,
        )
        seeds = list(pool.map(compare, range(364001, 364065)))
    print(
        {p[1] for t in seeds for p in t[1]},
        sum(t[2][1] == 82 for t in seeds),
        sum(len(t) == 5 for t in seeds),
    )
    Path("dropcheck.json").write_text(
        json.dumps({"story": b[-1][:17], "window": window, "seeds": seeds}) + "\n"
    )
