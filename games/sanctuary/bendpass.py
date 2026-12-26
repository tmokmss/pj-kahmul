from bendfall import Path, bend, keyboard, record, rows, run
from lipverify import compact, encode


def route(q):
    start, end, stop, left = q
    v = bytearray(bend((822, 0, left)) + record[2686:])
    v[2 * start : 2 * end] = bytes([2, 0]) * (end - start)
    v[2082 : 2 * stop] = bytes([2, 0]) * (stop - 1041)
    assert keyboard(v) == v
    return bytes(v)


best = route((801, 812, 1068, 1069))
if __name__ == "__main__":
    p = Path("bendpass.txt")
    if not p.exists():
        p.write_text(compact(best))
    assert encode(p.read_text()) == best
    print(next(rows(run(best, False)))[:17])
