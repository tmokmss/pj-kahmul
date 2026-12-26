import re
from itertools import product

from coverexit import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    os,
    rows,
    run,
)
from exitgate import cases, route

bases = {k: route(k) for k in range(len(cases))}


def shoot(q):
    k, f, g, n = q
    w = bytearray(bases[k])
    off = len(w) // 2 - 18028
    for i in range(11114, 11146):
        j = 2 * (i + off)
        fire = 128 * int(i in (f, f + g) or i < 11114 + n * 2 and i % 2 == 0)
        w[j] = w[j] & 127 | fire
        w[j + 1] = w[j + 1] & 127 | fire
    assert keyboard(w) == w
    return bytes(w)


def test(q):
    v = shoot(q)
    r = next(rows(run(v[: len(v) - 2 * (18028 - 11175)], False)))
    m = re.search(r"\|322,672,200,(\d+),(\d+)\b", r[-1])
    if not m:
        return
    return [int(m[1]), q, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    ks = list(
        {(v[2], v[-1][3]): k for k, v in enumerate(cases) if v[2] < 2577}.values()
    )
    jobs = list(product(ks, range(11126, 11132), [4, 5], [4, 5]))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] <= 968 for r in out), out[:1])
    Path("exitshot.json").write_text(json.dumps(out) + "\n")
