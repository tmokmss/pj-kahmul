from presscrossfire import Path, compact, encode, keyboard, record
from pressweave import ThreadPoolExecutor, json, product, rows, run, weave

base = weave((12993, 12993, 0))[:26110] + record[2 * 13057 :]


def bute(q):
    swap, i, n = q
    v = bytearray(base)
    v[2 * swap + 1] |= 2
    for t in range(i, i + n):
        v[2 * t : 2 * t + 2] = bytes([128, 128]) if (t - i) % 2 == 0 else bytes(2)
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = bute(q)
    p = next(rows(run(v, False)))
    return [p[1] != 91, p[2], q, p[:17]]


if __name__ == "__main__":
    jobs = list(product([13053, 13055], range(13062, 13099), [1, 3, 5, 7, 9, 11]))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(not r[0] for r in out), out[:1])
    Path("pressbute-search.json").write_text(json.dumps(out) + "\n")
    p = Path("pressbute.txt")
    v = bute((13055, 13076, 1))
    if not p.exists():
        p.write_text(compact(v))
    assert encode(p.read_text()) == v
