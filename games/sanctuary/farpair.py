import os

from pressfinecheck import Path, ThreadPoolExecutor, json, product, rows, run, selected


def fire(c):
    a, d, t = c
    b = bytearray(selected[: 2 * 8570])
    for j in range(a - 2, 8449):
        i = 2 * j
        mask = 128 if j in (a, a + d, t) else 0
        b[i] = (b[i] & 127) | mask
        b[i + 1] = (b[i + 1] & 126) | mask | int(j == a - 2)
    return b


def test(c):
    b = fire(c)
    p = next(rows(run(b[: 2 * 8460], False)))
    if not any(
        v.startswith("322,864,") and v.strip().endswith(",2") for v in p[-1].split("|")
    ):
        return
    q = next(rows(run(b, False)))
    return [
        c,
        p[11:15],
        q[11:15],
        next(v.strip() for v in q[-1].split("|") if v.startswith("322,672,200,")),
    ]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = list(product(range(8394, 8425), range(4, 13), [0, 8440, 8444, 8448]))
    with ThreadPoolExecutor(5) as pool:
        out = list(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), sum(r[-1].endswith(",2") for r in out), out[:2])
    Path("farpair-search.json").write_text(json.dumps(out) + "\n")
