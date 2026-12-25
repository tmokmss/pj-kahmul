import os

from mesapass import Path, ThreadPoolExecutor, glide, json, product, rows, run


def pair(c):
    route, i, d = c
    b = bytearray(glide(route) + bytes(160))
    for t in range(i - 6, 8646):
        mask = 128 if t in (i, i + d) else 0
        b[2 * t] = b[2 * t] & 127 | mask
        b[2 * t + 1] = b[2 * t + 1] & 127 | mask | int(t == i - 6)
    return b


def test(c):
    b = pair(c)
    p = next(rows(run(b[: 2 * (5921 + 2740)], False)))
    s = next(v for v in p[-1].split("|") if v.startswith("322,864,"))
    return [int(s.split(",")[3]), c, p[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    routes = {}
    for t, x, c, r in json.loads(Path("mesapass-search.json").read_text()):
        if t < 2682:
            routes.setdefault(tuple(r[3:9]), c)
    cases = list(
        product(list(routes.values())[:8], range(8588, 8608), [4, 5, 6, 7, 8, 10, 12])
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(cases), sum(r[0] <= 968 for r in out), out[:2])
    Path("mesapair-search.json").write_text(json.dumps(out) + "\n")
