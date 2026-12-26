from hallcoast import Path, coast, encode, keyboard
from select_run import compact


def rise(q):
    w = coast(q)
    v = w[: 2 * 13865] + w[2 * 13866 : 2 * 13950] + w[2 * 13949 :]
    assert keyboard(v) == v
    return v


record = rise((14349, 2, 14355))
if __name__ == "__main__":
    p = Path("hallrise.txt")
    if not p.exists():
        p.write_text(compact(record))
    assert encode(p.read_text()) == record
