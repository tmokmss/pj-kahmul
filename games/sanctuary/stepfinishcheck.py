import os

from ninefinishcheck import adjust, counted, encode, folder, menu, passage, replay
from ninelink import linked
from ninestep import Path, ThreadPoolExecutor, json, keyboard, nine, product, rows, run

step = encode(Path("stepfinish.txt").read_text())


def compare(s):
    return passage(s, (nine, step), (13963, 14015, 14361, 14411, 14450))


def nearby(q):
    v = bytearray(step)
    for i, d in zip([14361, 13963], q):
        k = 2 * i
        v[k] &= 223
        v[k + 1] &= 239
        v[k + 2 : k + 6] = bytes.fromhex("0200")
        j = 2 * (i + d)
        v[j] |= 32
        v[j + 1] |= 16
        v[j + 2 : j + 4] = bytes.fromhex("00000008")
    assert keyboard(v) == v
    a = list(rows(run(v)))
    return [q, a[14015][:9], a[14411][:9], a[-1][:9]]


if __name__ == "__main__":
    assert step == linked((-4, 1, 0)) == keyboard(step)
    a = list(rows(run(step)))
    b = replay(menu(adjust(step)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b) and b[-1][1:3] == [91, 5784]
    print(b[-1][:17], flush=True)
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        window = list(pool.map(nearby, product(range(-2, 3), repeat=2)))
        print([p[0] for p in window if p[-1][1] == 91], flush=True)
        out = list(pool.map(compare, range(354001, 354065)))
    print(
        {p[1] for t in out for p in t[1]},
        sum(t[2][1] == 82 for t in out),
        sum(bool(t[3]) for t in out),
        sum(len(t) == 7 for t in out),
    )
    Path("stepfinishcheck.json").write_text(
        json.dumps({"story": b[-1][:17], "window": window, "seeds": out}) + "\n"
    )
