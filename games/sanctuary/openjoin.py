import ast
from collections import Counter

from openeye import Path, ThreadPoolExecutor, attack, base, encode, rows, run


def join(c):
    case, n = c
    return attack(case)[: 2 * n] + base[20680:] + encode("f230")


def test(z):
    b = attack(z[-1])
    r = next((r for r in rows(run(b[:20700])) if r[1] == 87 and r[16] == 311), None)
    if not r:
        return
    c = z[-1], r[0]
    b = join(c)
    q = next(rows(run(b[: 2 * (11295 + r[0] - 10340)], False)))
    return -int(q[16] == 421), -q[7], q[14], q[16], r[3] // 512, r[17] // 512, c


if __name__ == "__main__":
    cases = ast.literal_eval(Path(".local/openeye").read_text())
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), Counter(x[3] for x in out), out[:3])
    Path(".local/openjoin").write_text(repr(out))
