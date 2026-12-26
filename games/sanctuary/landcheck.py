import os

from ordercheck import adjust, carry, counted, data, encode, folder, menu, replay, trial
from wallland import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    new,
    place,
    product,
    rows,
    run,
)

fast = encode(Path("landend.txt").read_text())


def compare(s):
    fixed = [next(rows(run(v, False, seed=s)))[:17] for v in [new, fast]]
    r = carry(s)
    result = [s, fixed, r[4][0]]
    if not r[4][2]:
        return result
    _, v, a = trial(r, data["search"][0])
    start = next((p for p in a if p[1] == 88), None)
    if not start:
        return result
    for z in [new, fast]:
        w = z[:7476] + v[4472 : 2 * start[0]] + z[2 * 13880 :]
        assert keyboard(w) == w
        b = list(rows(run(w, seed=s)))
        result.append(
            [next((p[:17] for p in b if p[1] == 87 and p[16] == 421), None), b[-1][:17]]
        )
    return result


def test(q):
    v = place(q) + bytes(120)
    r = next(rows(run(v, False)))
    return [q, r[:17]]


if __name__ == "__main__":
    assert keyboard(fast) == fast == place((4, 17724, 17719))[: len(fast)]
    assert place((8, 0, 17714)) == new
    a = list(rows(run(fast)))
    b = replay(menu(adjust(fast)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b) and b[-1][1:3] == [91, 5775]
    print(b[-1][:17], flush=True)
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        controls = list(pool.map(test, product([8, 4], [0, 17724], [17714, 17719])))
        window = list(
            pool.map(
                test, product(range(2, 7), range(17722, 17727), range(17717, 17722))
            )
        )
        print([(q, r[1:3]) for q, r in controls], flush=True)
        seeds = list(pool.map(compare, range(369001, 369065)))
    print(sum(len(t) == 5 for t in seeds))
    Path("landcheck.json").write_text(
        json.dumps(
            {
                "story": b[-1][:17],
                "controls": controls,
                "window": window,
                "seeds": seeds,
            }
        )
        + "\n"
    )
