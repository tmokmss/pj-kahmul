import os

from rockrush import Path, ThreadPoolExecutor, json, product, rows, run, rush


def launch(c):
    i, d = c
    b = bytearray(rush((8322, 8375, 1)))
    for t in range(i - 6, len(b) // 2):
        mask = 128 if t in (i, i + d) else 0
        b[2 * t] = b[2 * t] & 127 | mask
        b[2 * t + 1] = b[2 * t + 1] & 127 | mask | int(t == i - 6)
    return b + bytes(100)


def test(c):
    b = launch(c)
    p = next(rows(run(b[: 2 * (5921 + 2764)], False)))
    s = next(v for v in p[-1].split("|") if v.startswith("322,864,"))
    return [int(s.split(",")[3]), c, p[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = list(product(range(8603, 8640), range(4, 13)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), sum(r[0] <= 968 for r in out), out[:2])
    Path("rocklaunch-search.json").write_text(json.dumps(out) + "\n")
