from ledgestone import Path, keyboard, stone
from lipverify import compact, encode


def finish(q, n):
    w = stone(q)
    v = w[: 2 * (7585 - n)] + w[2 * 7585 :]
    assert keyboard(v) == v
    return bytes(v)


best = finish((7282, 7512, 7531, 2), 1)

if __name__ == "__main__":
    p = Path("ledgepass.txt")
    if not p.exists():
        p.write_text(compact(best))
    assert encode(p.read_text()) == best
