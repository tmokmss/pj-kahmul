import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from keymap import keyboard
from mesafinal import record as best
from mesavalidate import new
from run import rows, run


def remove(mask):
    z = bytearray(best[: 2 * 8816])
    a = 8816
    n = 0
    for k in range(8816, 8833):
        if best[2 * a] & 32:
            if mask >> n & 1:
                z += new[2 * k : 2 * k + 2]
            else:
                z += best[2 * a : 2 * a + 6]
            a += 3
            n += 1
        else:
            z += best[2 * a : 2 * a + 2]
            a += 1
    assert n == 9
    z += best[2 * a :]
    assert keyboard(z) == z
    return bytes(z)


def test(mask):
    z = remove(mask)
    r = next(rows(run(z, False)))
    return [-r[1], r[2], len(z) // 2, mask, r[:15]]


if __name__ == "__main__":
    assert remove(0) == best
    with ThreadPoolExecutor(3) as pool:
        out = sorted(pool.map(test, range(512)))
    print(len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("mesamenus.json").write_text(json.dumps(out) + "\n")
