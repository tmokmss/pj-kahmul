import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownstreamtail import tail
from crowntailseed import best
from flarecheck import adjust, counted, folder, menu, replay
from keymap import keyboard
from run import rows, run


def test(q):
    v = bytearray(best + bytes(100))
    for i, d in zip((14853, 15047, 15293, 15942), q, strict=True):
        j = 2 * (i + d)
        k = 2 * i
        v[k : k + 2], v[j : j + 2] = v[j : j + 2], v[k : k + 2]
    assert keyboard(v) == v
    return [q, next(rows(run(v, False)))[:17]]


if __name__ == "__main__":
    assert best == tail(((15716, 15792, 15830), 4, 0))[: len(best)]
    a = list(rows(run(best)))
    b = replay(menu(adjust(best)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b)
    assert b[-1][1:3] == [91, 5809]
    with ThreadPoolExecutor(3) as pool:
        out = list(pool.map(test, product(range(-2, 3), repeat=4)))
    print(
        b[-1][:10],
        len(out),
        sum(t[1][1] == 91 for t in out),
        sum(t[1][1:3] == [91, 5809] for t in out),
    )
    Path("crowntailcheck.json").write_text(
        json.dumps({"story": b[-1][:19], "near": out}) + "\n"
    )
