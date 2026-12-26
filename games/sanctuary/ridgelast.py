import os

from ridgeprime import (
    Path,
    ThreadPoolExecutor,
    compact,
    fire,
    json,
    keyboard,
    product,
    rows,
    run,
)

start = fire((8249, 128))


def pair(q):
    v = bytearray(start)
    for k in {9756, 9775, *q}:
        for i in (2 * k, 2 * k + 1):
            v[i] = (v[i] & 127) + 128 * (k in q)
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    z = pair(q)
    r = next(rows(run(z[: 2 * 10133], False)))
    if not any(
        t.strip().startswith("322,336,184,") and t.strip().endswith(",2")
        for t in r[-1].split("|")
    ):
        return
    e = next(rows(run(z, False)))
    return [-e[1], e[2], q, r[:17], e[:17]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        q for q in product(range(9741, 9772), range(9758, 9785)) if q[1] - q[0] >= 4
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("ridgelast-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("ridgelast.txt").write_text(compact(pair(out[0][2])))
