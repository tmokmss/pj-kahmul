from itertools import product

from flareloop import (
    Path,
    ThreadPoolExecutor,
    encode,
    floor,
    json,
    keyboard,
    lift,
    os,
    rows,
    run,
    setup,
)
from select_run import compact


def exitkeys(base, q):
    n, t, duration, side = q
    return floor(base, n)[: len(base) + 2 * t] + keyboard(
        encode(f"{side}uf{duration} uf1300")
    )


def test(q):
    v = exitkeys(base, q)
    a = list(rows(run(v, seed=329030).split(f"@ {len(base) // 2 + 1100} ", 1)[-1]))
    r = next((p for p in a if p[16] == 400), None)
    if r:
        return [r[2], -r[7], q, r[:19], a[-1][:19]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    base = lift(*setup(329030), (218, 3, "r", "d"))
    jobs = list(
        product([144, 186], range(1240, 1460, 10), [14, 34, 60, 100, 150], ["l", "r"])
    )
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("flareexit.json").write_text(json.dumps(out) + "\n")
    if out:
        Path("flareexit.txt").write_text(
            compact(exitkeys(base, out[0][2])[: 2 * out[0][3][0]])
        )
