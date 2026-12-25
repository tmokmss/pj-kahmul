import firstswarm
from firstswarm import (
    Path,
    ThreadPoolExecutor,
    change,
    compact,
    equip,
    json,
    product,
    rows,
    run,
)


def aim(c):
    n, start, length, d = c
    b = versions[n].copy()
    for i in range(start, start + length):
        b[2 * i] = b[2 * i] & 243 | d
    return b


def test(c):
    b = aim(c)
    p = next(rows(run(b, False)))
    if p[16] == 313:
        return
    return [-p[1], p[2], c, p[:19]]


if __name__ == "__main__":
    firstswarm.bases = {12900: equip(12900)}
    versions = {n: change((12900, 13000, n)) for n in (14, 42)}
    jobs = list(
        product(
            versions,
            [*range(13832, 13891, 2), *range(13960, 13999, 2)],
            [1, 2, 4, 6, 8, 12],
            [0, 4, 8],
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:2])
    Path("firstaim-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("firstaim.txt").write_text(compact(aim(out[0][2])))
