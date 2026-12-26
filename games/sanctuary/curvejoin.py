from ledgecurve import Path, ThreadPoolExecutor, base, glide, json, keyboard, rows, run
from select_run import compact


def join(q):
    c, g, offset = q
    return (
        glide(c)[: 2 * (902 + 216 - g + offset)]
        + base[2 * 902 : 2 * (1148 - offset)]
        + base[2 * 1148 :]
    )


def test(q):
    v = join(q)
    d = 216 - q[1]
    r = next(rows(run(v[: 2 * (1391 + d)], False)))
    if r[4] < 1300 * 512 or r[11:14] != [10, 2, 41] or r[14] < 28:
        return
    a = next(rows(run(v, False)))
    return [-a[1], a[2], q, r[:15], a[:15]]


if __name__ == "__main__":
    opts = {}
    for x, c, r in json.loads(Path("ledgecurve-search.json").read_text()):
        if x < 66435:
            opts.setdefault((x, r[4], r[8]), c)
    jobs = [(c, g, o) for c in opts.values() for g in range(1, 8) for o in range(-4, 5)]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("curvejoin-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        b = join(out[0][2])
        assert keyboard(b) == b
        Path("curvejoin.txt").write_text(compact(b))
