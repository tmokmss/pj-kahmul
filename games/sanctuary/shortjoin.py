from rightfall import (
    Path,
    ThreadPoolExecutor,
    base,
    json,
    keyboard,
    os,
    re,
    rows,
    run,
    splice,
)
from select_run import compact


def cut(q):
    c, early, turn, gain = q
    v = bytearray(splice(c))
    for i in range(7870, 7960):
        k = 2 * i
        v[k : k + 2] = bytes(
            [
                128 * (i % 2 == 0)
                + (2 if i < 7947 - turn else 9)
                + 64 * (7886 - early <= i < 7942 - early and i != 7888 - early),
                0,
            ]
        )
    return keyboard(v[: 2 * 7960]) + base[2 * (7960 + gain) :]


def timing(o):
    _, c, _ = o
    a = list(rows(run(splice(c)[: 2 * 7848]).split("@ 7800 ", 1)[1]))
    h = next(r for r in a if re.search(r"\|322,1584,200,\d+,2\b", r[-1]))
    return [h[2], c, a[42][:14]]


def test(q):
    b = cut(q)
    r = next(rows(run(b, False)))
    return [-r[1], r[2], q, r[:15]]


if __name__ == "__main__":
    options = json.loads(Path("rightfall-search.json").read_text())
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(5) as pool:
        timed = sorted(pool.map(timing, options))
    del os.environ["HAZARDS"]
    opts = {}
    for t, c, r in timed:
        opts.setdefault((t, c[0], r[4], r[6]), c)
    jobs = []
    for (t, stop, y, vy), c in opts.items():
        if t > 2146 or vy:
            continue
        for e in range(7804 - stop - 4, 7804 - stop + 5):
            for turn in range(-2, 10):
                jobs.append((c, e, turn, 2148 - t))
    print(len(opts), len(jobs), flush=True)
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("shortjoin-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        b = cut(out[0][2])
        assert keyboard(b) == b
        Path("shortjoin.txt").write_text(compact(b))
