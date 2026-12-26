import os

from twindive import (
    Path,
    ThreadPoolExecutor,
    dive,
    encode,
    json,
    keyboard,
    product,
    rows,
    run,
)


def early(c):
    n, f, g = c
    _, m, p = cases[n]
    t = p[0]
    b = bytearray(dive(m) + keyboard(encode("lj80")))
    for i in [t + f, t + f + g, t + f + g + 4]:
        b[2 * i] |= 128
        b[2 * i + 1] |= 128
    return b


cases = json.loads(Path("twindive-search.json").read_text())


def test(c):
    b = early(c)
    p = next(rows(run(b[: 2 * 9250], False)))
    a = [
        int(v.split(",")[3])
        for v in p[-1].split("|")
        if v.startswith(("322,368,", "322,336,"))
    ]
    if len(a) == 2:
        return [max(a), sum(a), c, a, p[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    candidates = {}
    for n, (t, m, p) in enumerate(cases):
        candidates.setdefault((p[4] // 512, m[0]), n)
    jobs = list(product(candidates.values(), range(0, 20, 3), [4, 10, 16, 22]))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] <= 968 for r in out), out[:2])
    Path("twindivefire-search.json").write_text(json.dumps(out) + "\n")
