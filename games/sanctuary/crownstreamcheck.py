import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownstreamburst import burst
from flarecheck import adjust, counted, folder, menu, replay
from keymap import keyboard
from run import encode, rows, run

best = encode(Path("crownstreamburst.txt").read_text())


def test(q):
    a, b, c, d = q
    z = bytearray(best + bytes(100))
    for i, delta, bits in [
        (14229, a, 2),
        (14954, b, 128),
        (15947, c, 1),
        (16035, 3 * d, 2),
    ]:
        z[2 * i + 1] &= 255 - bits
        z[2 * (i + delta) + 1] |= bits
        if bits == 128:
            z[2 * i] &= 127
            z[2 * (i + delta)] |= 128
    assert keyboard(z) == z
    return [q, next(rows(run(z, False)))[:17]]


if __name__ == "__main__":
    assert best == burst((0, 15947, 16035, 0, 2))[: len(best)]
    a = list(rows(run(best)))
    b = replay(menu(adjust(best)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b)
    assert b[-1][1:3] == [91, 5811]
    with ThreadPoolExecutor(3) as pool:
        out = list(
            pool.map(
                test, product(range(-1, 2), range(-2, 3), range(-2, 3), range(-1, 2))
            )
        )
    print(
        b[-1][:10],
        len(out),
        sum(t[1][1] == 91 for t in out),
        sum(t[1][1:3] == [91, 5811] for t in out),
    )
    Path("crownstreamcheck.json").write_text(
        json.dumps({"story": b[-1][:19], "near": out}) + "\n"
    )
