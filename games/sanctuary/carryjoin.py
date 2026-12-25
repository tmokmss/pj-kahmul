import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from formcarry import base, carry
from run import encode, rows, run
from select_run import compact


def test(z):
    b = carry(z[-1])
    path = list(rows(run(b[:19700] + encode("p"))))
    t = next(r[0] for r in path if r[16] == 222)
    r = next(r for r in reversed(path[-2:]) if r[11] == 10)
    full = b[: 2 * t] + base[19694:] + encode(".100")
    end = next(rows(run(full, False)))
    return -end[1], end[2], -r[14], t, z[0], z[-1]


if __name__ == "__main__":
    cases = json.loads(Path("formcarry.json").read_text())["results"]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), Counter((z[0], z[2]) for z in out), out[:1])
    Path("carryjoin.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        z = out[0]
        b = carry(z[-1])[: 2 * z[3]] + base[19694:] + encode(".100")
        end = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("carryjoin.txt").write_text(compact(b[: 2 * end]))
