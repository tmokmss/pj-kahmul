import os

from farpair import Path, ThreadPoolExecutor, fire, json, product, rows, run


def ready(c):
    a, d, t = c
    b = fire((a, d, t))
    b[2 * (a - 2) + 1] &= 254
    for i in range(a - 6, a - 2):
        b[2 * i] &= 127
        b[2 * i + 1] &= 127
    b[2 * (a - 6) + 1] |= 1
    return b


def test(c):
    b = ready(c)
    p = next(rows(run(b[: 2 * 8469], False)))
    s = next(v for v in p[-1].split("|") if v.startswith("322,864,"))
    return [int(s.split(",")[3]), c, p[11:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = [
        c for c in product(range(8396, 8439), range(4, 16), [0]) if c[0] + c[1] <= 8448
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, cases))
    print(len(cases), sum(r[0] <= 968 for r in out), out[:4])
    Path("farready-search.json").write_text(json.dumps(out) + "\n")
