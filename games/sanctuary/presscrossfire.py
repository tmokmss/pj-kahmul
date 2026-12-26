from hallrise import Path, compact, encode, keyboard, record
from pressweave import weave


def crossfire(i):
    v = weave((i, i, 0))
    w = bytes(v[: 2 * 13058] + record[2 * 13057 :])
    assert keyboard(w) == w
    return w


winner = crossfire(12991)
if __name__ == "__main__":
    p = Path("presscrossfire.txt")
    if not p.exists():
        p.write_text(compact(winner))
    assert encode(p.read_text()) == winner
