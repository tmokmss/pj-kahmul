from itertools import pairwise

from lipverify import Path, ThreadPoolExecutor, json, keyboard, record, rows, run


def shots(a):
    return [p[0] for p, q in pairwise(a) if p[11] == q[11] == 10 and q[14] < p[14]]


def remove(i):
    v = bytearray(record)
    assert v[2 * i] & 128 and v[2 * i + 1] & 128
    v[2 * i] &= 127
    v[2 * i + 1] &= 127
    assert keyboard(v) == v
    a = list(rows(run(v + bytes(160))))
    last = next((p[:15] for p in reversed(a) if p[11] == 10), None)
    return [i, shots(a), last, a[-1][:17]]


if __name__ == "__main__":
    before = shots(list(rows(run(record))))
    with ThreadPoolExecutor(4) as pool:
        results = list(pool.map(remove, before))
    Path("lipammo.json").write_text(json.dumps(results) + "\n")
    print(
        len(before),
        [(i, len(s), last[14], p[2]) for i, s, last, p in results if p[1] == 91],
    )
