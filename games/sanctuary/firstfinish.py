import firstaim
from firstaim import (
    Path,
    ThreadPoolExecutor,
    aim,
    change,
    compact,
    equip,
    firstswarm,
    json,
    product,
    rows,
    run,
)


def finish(c):
    n, start, length = c
    b = versions[n].copy()
    for i in range(start, start + length):
        b[2 * i] = b[2 * i] & 115 | 4
        b[2 * i + 1] &= 127
        if (i - start) % 2 == 0:
            b[2 * i] |= 128
            b[2 * i + 1] |= 128
    return b + bytes(100)


def test(c):
    p = next(rows(run(finish(c), False)))
    return [-p[1], p[2], c, p[:19]]


if __name__ == "__main__":
    firstswarm.bases = {12900: equip(12900)}
    firstaim.versions = {n: change((12900, 13000, n)) for n in (14, 42)}
    cases = [
        r[2]
        for r in json.loads(Path("firstaim-search.json").read_text())
        if r[-1][16] == 1002
    ]
    versions = {i: aim(c) for i, c in enumerate(cases)}
    jobs = [(i, 14250, 0) for i in versions] + list(
        product(range(4), range(14250, 14351, 16), range(2, 90, 2))
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(jobs), sum(r[0] == -91 for r in out), out[:2])
    Path("firstfinish-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        b = finish(out[0][2])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("firstfinish.txt").write_text(compact(b[: 2 * t]))
