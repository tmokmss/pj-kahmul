from pressplunge import (
    Path,
    fast,
    keyboard,
    plunge,
)
from run import encode
from select_run import compact


def elbow(q):
    stop, reverse, dive, a, b = q
    v = plunge((stop, reverse, dive))[: 2 * dive]
    for direction, n in [("d", a), ("l", b)]:
        v += keyboard(encode(direction + "j")) * (n - 1) + keyboard(
            encode(direction + "ji . e")
        )
    v += keyboard(encode("dj10 l10"))
    assert keyboard(v) == v
    return v


winner = bytes(elbow((13162, 13176, 13194, 4, 3))[: 2 * 13209] + fast[2 * 13210 :])
if __name__ == "__main__":
    assert keyboard(winner) == winner
    file = Path("presselbow.txt")
    if not file.exists():
        file.write_text(compact(winner))
    assert encode(file.read_text()) == winner
