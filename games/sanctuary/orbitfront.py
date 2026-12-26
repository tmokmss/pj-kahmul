import os
import re

from orbitrear import Path, ThreadPoolExecutor, base, json, product, rows, run


def aim(q):
    i, j, a, b = q
    z = bytearray(base)
    for k in range(i, i + j):
        z[2 * k] = (z[2 * k] & 243) | a
        if b:
            z[2 * k] = (z[2 * k] & 127) | 128 * ((k - i) % b == 0)
            z[2 * k + 1] = (z[2 * k + 1] & 127) | (z[2 * k] & 128)
    return bytes(z)


def test(q):
    v = aim(q)
    r = next(rows(run(v[: 2 * 14747], False)))
    if r[16] >= 400:
        a = list(rows(run(v[: 2 * 14748]).split("@ 14700 ", 1)[1]))
        p = next(r for r in a if r[16] >= 400)
        return [p[0], q, p[:19]]
    if r[7]:
        hp = [int(x) for x in re.findall(r"\|342,\d+,\d+,(\d+),\d+", r[-1])]
        if len(hp) == 8 and hp[4] < 900:
            return [99999, q, hp]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(product(range(14562, 14597), [1, 2, 3, 4, 6, 9, 12], [0, 4, 8], [0, 2]))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] < 14748 for r in out), out[:1])
    Path("orbitfront-search.json").write_text(json.dumps(out) + "\n")
