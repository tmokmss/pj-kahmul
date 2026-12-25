from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import encode, rows, run
from select_run import compact

base = encode(Path("leftclimb.txt").read_text())


def shoot(c):
    t, period, k, phase, d = c
    b = bytearray(base)
    for i in range(t, 11126):
        b[2 * i] = (1 if (i + phase) % period < k else 2) | (
            128 if (i + d) % 2 == 0 else 0
        )
    return b


def test(c):
    r = next(rows(run(shoot(c), False)))
    if r[7]:
        return r[15], r[16], c


if __name__ == "__main__":
    cases = list(
        product(range(10965, 10999, 2), range(2, 7), range(1, 4), range(4), range(2))
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:1])
    Path(".local/leftcurly").write_text(repr(out))
    if out:
        b = shoot(out[0][-1]) + encode(".240")
        end = next((r[0] for r in rows(run(b)) if r[1] == 91), len(b) // 2)
        Path("leftcurly.txt").write_text(compact(b[: 2 * end]))
