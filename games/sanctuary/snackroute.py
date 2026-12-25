from ast import literal_eval
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from run import rows, run
from snackheal import heal


def test(c):
    b = heal(c)
    d = 2825 - c[0][0]
    r = next(rows(run(b[: 2 * (5560 - d)], False)))
    if r[7] and "901," in r[-1].split("|")[0]:
        return -r[7], r[2], r[12], r[3] // 512, c


if __name__ == "__main__":
    cases = [z[-1] for z in literal_eval(Path(".local/snackheal").read_text())]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), Counter((z[0], z[2]) for z in out), out[:1])
    Path(".local/snackroute").write_text(repr(out))
