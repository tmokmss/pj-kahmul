from ast import literal_eval
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

from run import Path, rows, run
from select_run import compact
from snackdash import base
from snackturn import turn


def join(z):
    b = turn(z[-1])[: 2 * (z[0] + 1504)]
    return b + base[8658:]


def test(z):
    b = join(z)
    r = next(rows(run(b, False)))
    return r[1], r[2], r[7], r[3] // 512, z


if __name__ == "__main__":
    cases = literal_eval(Path(".local/snackturn").read_text())
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    wins = [z for z in out if z[0] == 91]
    print(len(cases), Counter(z[0] for z in out), wins[:1], out[-1])
    Path(".local/snackjoin").write_text(repr(out))
    if wins:
        Path("snackjoin.txt").write_text(compact(join(wins[0][-1])))
