from ast import literal_eval
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from run import rows, run
from select_run import compact
from slitjump import jump
from slitshot import base


def chest(z):
    return jump(z[-1])[: 2 * (1944 + z[0])] + base[11052:]


def test(z):
    b = chest(z)
    r = next(rows(run(b, False)))
    return -r[1], r[2], r[3] // 512, r[7], z


if __name__ == "__main__":
    cases = literal_eval(Path(".local/slitjump").read_text())
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(
        len(cases),
        Counter(z[0] for z in out),
        Counter(z[2] for z in out).most_common(5),
        out[:1],
    )
    Path(".local/slitchest").write_text(repr(out))
    if out[0][0] == -91:
        b = chest(out[0][-1])
        end = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("slitchest.txt").write_text(compact(b[: 2 * end]))
