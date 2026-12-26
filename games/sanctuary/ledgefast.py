from ledgepass import compact, encode
from ledgeramp import Path, keyboard, ramp


def hold(q):
    v = ramp(q)
    v[2 * 6234 : 2 * 6235] = bytes([66, 64])
    assert keyboard(v) == v
    return bytes(v)


fast = hold((6807, 6810, 7270))
if __name__ == "__main__":
    p = Path("ledgefast.txt")
    if not p.exists():
        p.write_text(compact(fast))
    assert encode(p.read_text()) == fast
