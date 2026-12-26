import os

from ninefinishcheck import adjust, counted, encode, folder, menu, passage, replay
from stepwalk import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    product,
    rows,
    run,
    step,
    walk,
)

finish = encode(Path("walkfinish.txt").read_text())


def compare(s):
    return passage(s, (step, finish), (14848, 14849, 15840, 16034))


def nearby(q):
    j, n, k = q
    v = bytearray(finish)
    v[2 * 14805 : 2 * 14816] = (
        bytes.fromhex("8280") * (2 + j)
        + bytes.fromhex("c2c0") * (5 + n - j)
        + bytes.fromhex("8280")
        + bytes.fromhex("c2c0") * (3 - n)
    )
    v[2 * 15924] |= 1
    v[2 * (15924 + k)] &= 252
    assert keyboard(v) == v
    if q == (0, 0, 0):
        assert v == finish
    a = list(rows(run(v)))
    return [q, a[14848][:9], a[16034][:17], a[-1][:9]]


if __name__ == "__main__":
    assert finish == walk((1, 5, 0, 15))
    a = list(rows(run(finish)))
    b = replay(menu(adjust(finish)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b) and b[-1][1:3] == [91, 5783]
    print(b[-1][:17], flush=True)
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        window = list(pool.map(nearby, product(range(-2, 3), repeat=3)))
        print([p[0] for p in window if p[-1][1] == 91], flush=True)
        out = list(pool.map(compare, range(355001, 355065)))
    print(
        {p[1] for t in out for p in t[1]},
        sum(t[2][1] == 82 for t in out),
        sum(bool(t[3]) for t in out),
        sum(len(t) == 7 for t in out),
    )
    Path("walkfinishcheck.json").write_text(
        json.dumps({"story": b[-1][:17], "window": window, "seeds": out}) + "\n"
    )
