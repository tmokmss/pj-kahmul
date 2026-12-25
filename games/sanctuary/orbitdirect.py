import ast
from collections import Counter

from orbitnear import Path, ThreadPoolExecutor, approach, rows, run
from run import encode
from select_run import compact


def direct(c):
    case, p, q = c
    b = approach(case)[: 2 * (q + 1)] + encode("rf160 .250")
    for t in range(11203, q + 1):
        b[2 * t] = 2 | (128 if t % 2 == 0 else 0)
        b[2 * t + 1] = 0
    b[2 * p + 1] = 1
    b[2 * q + 1] = 2
    return b


def check(c):
    r = next(rows(run(direct(c), False)))
    return -int(r[1] == 91), r[2] if r[1] == 91 else r[15], -r[7], r[16], c


if __name__ == "__main__":
    options = ast.literal_eval(Path(".local/orbitnear").read_text())[:60]
    cases = [
        (z[-1], p, q)
        for z in options
        for p in range(11190, 11202, 2)
        for q in (11242, 11246, 11250, 11254)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(check, cases))
    print(len(out), Counter(z[3] for z in out), out[:2])
    Path(".local/orbitdirect").write_text(repr(out))
    if out and out[0][0] < 0:
        b = direct(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("orbitdirect.txt").write_text(compact(b[: 2 * t]))
