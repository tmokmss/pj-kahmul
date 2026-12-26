from crowneye import (
    Path,
    ThreadPoolExecutor,
    compact,
    json,
    keyboard,
    product,
    rows,
    run,
    src,
)


def aim(q):
    z = bytearray(src)
    for i, d in q:
        z[2 * i] = (z[2 * i] & 115) | d
        z[2 * i + 1] = (z[2 * i + 1] & 127) | (d & 128)
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = aim(q)
    r = next(rows(run(z[: 2 * 14947], False)))
    eyes = [int(t.split(",")[3]) for t in r[-1].split("|") if t.startswith("342")]
    if r[16] != 400:
        return [0, sum(max(0, x - 899) for x in eyes), q, eyes, r[:17]]
    e = next(rows(run(z, False)))
    return [-e[1], e[2], q, eyes, e[:17]]


if __name__ == "__main__":
    jobs = [
        [(i, d)]
        for i, d in product(range(14764, 14835), [0, 128, 132, 136])
        if src[2 * i] & 140 != d
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(jobs), sum(r[0] < 0 for r in out), sum(r[0] == -91 for r in out), out[:1])
    Path("crownfour-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        Path("crownfour.txt").write_text(compact(aim(out[0][2])))
