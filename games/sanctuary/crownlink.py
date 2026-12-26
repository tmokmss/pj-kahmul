from crownrapid import Path, ThreadPoolExecutor, base, json, keyboard, rapid, rows, run
from trimlimit import compact


def link(row):
    _, c, p = row
    return rapid(c)[: p[0] * 2] + base[13367 * 2 :] + bytes(40)


def test(row):
    v = link(row)
    r = next(rows(run(v, False)))
    return [-r[1], r[2], row, r[:17]]


if __name__ == "__main__":
    jobs = json.loads(Path("crownrapid-search.json").read_text())
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(jobs), sum(r[0] == -91 for r in out), out[:1])
    Path("crownlink-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        b = link(out[0][2])
        assert keyboard(b) == b
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("crownlink.txt").write_text(compact(b[: 2 * t]))
