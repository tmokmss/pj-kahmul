import random

from rockgap import Path, ThreadPoolExecutor, base, encode, rows, run


def route(c):
    i, j, k, m = c
    return base[:4496] + encode(f"rjf{i} r ujf{j} r rjf{k} rf{m} rjf12 r rjf26")


def test(c):
    r = next(rows(run(route(c)[: 2 * 2345], False)))
    if r[7] >= 40:
        return -r[3], r[2], r[4] // 512, r[7], c


if __name__ == "__main__":
    g = random.Random(641)
    cases = [
        (g.randint(1, 25), g.randint(2, 13), g.randint(20, 48), g.randint(1, 18))
        for _ in range(1460)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), sum(-z[0] >= 1512 * 512 for z in out), out[:2])
    Path(".local/rockup").write_text(repr(out))
