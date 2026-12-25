import os

from twinrise import Path, ThreadPoolExecutor, json, lift, product, rows, run

alts = {}
for t, c, r, p in json.loads(Path("twinrise-search.json").read_text()):
    alts.setdefault(p[4] // 256, (t, c))
options = list(alts.values())


def strike(c):
    k, d, g = c
    t, m = options[k]
    b = bytearray(lift(m) + bytes(200))
    i = t + d
    b[2 * (i - 6) + 1] |= 1
    for z in [i, i + g]:
        b[2 * z] |= 128
        b[2 * z + 1] |= 128
    return b


def test(c):
    p = next(rows(run(strike(c)[: 2 * 9085], False)))
    a = [
        int(v.split(",")[3])
        for v in p[-1].split("|")
        if v.startswith(("322,368,", "322,336,"))
    ]
    return [sum(a), c, a, p[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(product(range(len(options)), range(0, 19, 2), [4, 6, 10, 14]))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, jobs))
    print(
        len(jobs),
        sum(v[0] < 2000 for v in out),
        sum(max(v[2]) <= 968 for v in out),
        out[:2],
    )
    Path("twinstrike-search.json").write_text(json.dumps(out) + "\n")
