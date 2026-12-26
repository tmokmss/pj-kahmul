from ninestep import Path, ThreadPoolExecutor, json, keyboard, nine, product, rows, run
from select_run import compact


def linked(q):
    d, e, f = q
    v = bytearray(nine)
    for i in [14360] if d is None else [14360, 13963]:
        v[2 * i] |= 32
        v[2 * i + 1] |= 16
        v[2 * i + 2 : 2 * i + 4] = bytes.fromhex("00000008")
    if d is not None:
        v[2 * 13986 : 2 * 13987] = bytes.fromhex("4240")
        v[2 * (13986 + d) : 2 * (13987 + d)] = bytes.fromhex("0200")
    k = 14404 + int(d is not None)
    v[2 * k : 2 * (k + e)] = bytes.fromhex("4240") * e
    j = 14379 + int(d is not None)
    v[2 * j : 2 * (j + 1)] = bytes.fromhex("4240")
    v[2 * (j + f) : 2 * (j + f + 1)] = bytes.fromhex("0200")
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = linked(q)
    a = list(rows(run(v)))
    return [q, a[14410 + int(q[0] is not None)][:9], a[-1][:9]]


if __name__ == "__main__":
    jobs = list(product([-4, -3, -2, -1, 0, 1, 2, None], range(3), range(2)))
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(test, jobs))
    Path("ninelink.json").write_text(json.dumps(out) + "\n")
    ok = [p for p in out if p[-1][1] == 91]
    best = min(ok, key=lambda p: p[-1][2])
    print(len(ok), best)
    Path("stepfinish.txt").write_text(compact(linked(best[0])))
