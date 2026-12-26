from itertools import product

from driftpass import encode, keyboard
from flarewing import (
    Path,
    ThreadPoolExecutor,
    contact,
    jobs,
    json,
    os,
    rows,
    run,
    volley,
)


def setup(s):
    v, k = contact(next(r for r in jobs if r[0] == s))[0]
    w = volley(v, k, (1, 4, 1))
    a = list(rows(run(w, seed=s)))
    j = next(p[0] for p in a if p[24] and p[16] in (221, 222))
    return w, j


def lift(w, j, q):
    d, n, move, aim = q
    v = w[: 2 * (j + d)] + keyboard(encode(f"{move}f{n} . ufjo46 {aim}f70"))
    assert keyboard(v) == v
    return v


def test(q):
    v = lift(w, j, q)
    r = next(rows(run(v, False, seed=s)))
    eyes = [int(t.split(",")[3]) for t in r[-1].split("|") if t.startswith("342,")]
    return [
        sum(max(0, h - 899) for h in eyes)
        if r[7] and len(eyes) == 8 and r[4] < 150 * 512
        else 9999,
        -r[7],
        q,
        r[:19],
        eyes,
    ]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    s = 329030
    w, j = setup(s)
    with ThreadPoolExecutor(4) as pool:
        out = sorted(
            pool.map(
                test,
                product(
                    range(210, 251, 4),
                    [1, 3, 6, 9, 12],
                    ["l", "r"],
                    ["r", "u", "d", "rd"],
                ),
            )
        )
    print(len(out), sum(r[0] < 9999 for r in out), out[:2])
    Path("flarelift.json").write_text(json.dumps(out) + "\n")
