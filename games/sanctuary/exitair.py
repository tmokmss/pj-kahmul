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
from exitpair import pair

bases = {n: pair((0, n, 0, 12385)) for n in range(6, 9)}


def air(q):
    n, t, j, b = q
    v = bytearray(bases[n])
    for k in range(11327, 11352):
        i = 2 * (k - n)
        v[i] = v[i] & 188 | int(t <= k and k not in (11335, 11344))
        for h in [i, i + 1]:
            v[h] = v[h] & 191 | 64 * (j <= k < b - 1 or k >= b)
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = air(q)
    p = next(rows(run(v[: 2 * 11358], False)))
    if p[7] < 35:
        return
    r = next(rows(run(v[: 2 * (11649 - q[0])], False)))
    if r[3] > 685 * 512 or r[7] < 25:
        return
    z = next(rows(run(v, False)))
    return [z[1] != 91, z[2], q, p[:11], r[:15], z[:17]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(
        product(
            range(6, 9), range(11327, 11335), range(11335, 11342), range(11345, 11352)
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(not r[0] for r in out), out[:1])
    Path("exitair.json").write_text(json.dumps(out) + "\n")
