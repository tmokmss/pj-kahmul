from ast import literal_eval
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from run import rows, run
from snackdash import base
from snackheal import heal


def align(z):
    return heal(z[-1])[: 2 * (1944 + z[1])] + base[11070:]


def test(z):
    a = list(rows(run(align(z))))
    r = a[-1]
    scripts = {v[-1].split(",")[0] for v in a if v[1] == 82}
    return (
        all(any(s.endswith("(" + e) for s in scripts) for e in ("390", "402")),
        r[1],
        r[2],
        r[3] // 512,
        r[16],
        z,
    )


if __name__ == "__main__":
    cases = literal_eval(Path(".local/snackroute").read_text())
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), Counter((z[0], z[1], z[4]) for z in out), out[-1])
    Path(".local/snackalign").write_text(repr(out))
