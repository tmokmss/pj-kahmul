import ast
import random
from collections import Counter

from dualfuse import Path, ThreadPoolExecutor, encode, fire, rows, run


def cross(c):
    pair, n, j, k, u = c
    b = fire(pair)
    r = encode(f"rf{n} lf{j} ljf{k} l ljf{u}" if n else f"lf{j} ljf{k} l ljf{u}")
    return b[:10860] + r + b[2 * 5500 :]


def check(c):
    b = cross(c)
    d = 70 - sum(c[1:]) - 1
    r = next(rows(run(b[: 2 * (5625 - d)], False)))
    if "901," in r[-1][:28]:
        return r[2], -r[7], r[3] // 512, r[4] // 512, "322,368,184,968,2" in r[-1], c


if __name__ == "__main__":
    options = ast.literal_eval(Path(".local/dualfuse").read_text())
    g = random.Random(1351)
    cases = [
        (
            g.choice(options)[-1],
            g.randint(0, 10),
            g.randint(1, 28),
            g.randint(1, 15),
            g.randint(13, 34),
        )
        for _ in range(2400)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(check, cases)))
    print(len(out), sum(z[0] <= 3620 for z in out), Counter(z[4] for z in out), out[:2])
    Path(".local/fusecross").write_text(repr(out))
