from itertools import product

from mesahold import encode, keyboard
from ridgebrace import (
    Path,
    ThreadPoolExecutor,
    adapt,
    crossing,
    json,
    os,
    re,
    rows,
    run,
    shoot,
)

os.environ["HAZARDS"] = "1"


def setup(s):
    d, keys = crossing((s, 0, 11))
    z = keys + adapt(d[2], (36, 1, 1, 8))
    a = list(rows(run(z, seed=s)))
    hit = next(r[2] for r in a if re.search(r"\|322,864,184,\d+,2\b", r[-1]))
    k = next(r[0] for r in a if r[2] == hit + 241) + 6
    return shoot(z, k, (2, 4)), k


def ledge(z, k, q):
    turn, n, wait, j = q
    v = z[: 2 * (k + turn)] + keyboard(
        encode(f". rj{n} .{wait} lj{j} l lj50 l20 lj8 l lj50 l20")
    )
    assert keyboard(v) == v
    return v


def test(q):
    v = ledge(z, k, q)
    a = list(rows(run(v, seed=316003).split(f"@ {k} ", 1)[1]))
    r = min(a, key=lambda r: r[3] if r[7] > 0 else 999999)
    return [r[3] // 512, -r[7], q, r[:15], a[min(150, len(a) - 1)][:15]]


if __name__ == "__main__":
    z, k = setup(316003)
    jobs = list(
        product(
            [7, 10, 14, 18, 22],
            [1, 4, 8, 12, 16, 20],
            range(155, 206, 10),
            [7, 10, 13, 16],
        )
    )
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(r[0] < 640 for r in out), out[:2])
    Path("ridgeledge-search.json").write_text(json.dumps(out) + "\n")
