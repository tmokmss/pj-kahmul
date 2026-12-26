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
    k, d = q
    v = bytearray(start)
    v[2 * k] = (v[2 * k] & 115) | d
    v[2 * k + 1] = (v[2 * k + 1] & 127) | (d & 128)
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
        (i, d)
        for i, d in product(
            [*range(9227, 9464), *range(9684, 9724)], (0, 128, 132, 136)
        )
        if start[2 * i] & 140 != d
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("ridgecover-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("ridgecover.txt").write_text(compact(pair(out[0][2])))
