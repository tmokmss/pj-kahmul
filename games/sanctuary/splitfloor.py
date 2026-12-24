import ast

from eyesplit import Path, ThreadPoolExecutor, build, encode, rows, run
from select_run import compact
from shiftboss import base

a = build(ast.literal_eval(Path(".local/eyesplit").read_text())[0][3])[:21884]


def make(c):
    n, k, t = c
    b = a + encode(f"r{n} l{k} .400")
    return b[: 2 * (11336 + t)] + base[2 * 11366 :] + bytes(220)


def test(c):
    r = next(rows(run(make(c), False)))
    return -r[1], r[2] if r[1] == 91 else r[15], -r[7], c, r[0], r[3] // 512


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = sorted(
            pool.map(test, [(n, n + q, 0) for n in range(5, 66) for q in range(48, 63)])
        )
    print(sum(z[0] == -91 for z in out), out[:4])
    Path(".local/splitfloor").write_text(repr(out))
    if out[0][0] == -91:
        z = out[0]
        Path(".local/splitwin").write_text(compact(make(z[3])[: 2 * z[4]]))
