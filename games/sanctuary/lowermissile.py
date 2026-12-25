import os

from elbowshelfcheck import (
    Path,
    ThreadPoolExecutor,
    chosen,
    encode,
    json,
    keyboard,
    product,
    rows,
    run,
)


def test(c):
    t, d, n, wait = c
    b = chosen[: 2 * t] + keyboard(encode(f"l{d} dj{n} lq l{wait} lf90"))
    a = list(rows(run(b).split(f"@ {t - 1} ", 1)[1]))
    low = [p for p in a if p[3] <= 1901 * 512 and p[4] >= 184 * 512 and p[11] == 10]
    if not low:
        return
    hits = [
        int(s.split(",")[3])
        for p in low
        for s in p[-1].split("|")
        if s.startswith("322,1584,")
    ]
    return [min(hits), c, low[0][:15], low[-1][:15], min(p[14] for p in low)]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(
        product(range(7019, 7040, 2), range(29, 54, 4), [1, 15, 30], [4, 24, 44, 64])
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[2][14] > r[-1] for r in out), out[:1])
    Path("lowermissile-search.json").write_text(json.dumps(out) + "\n")
