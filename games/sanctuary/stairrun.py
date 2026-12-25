import random

from pressdoor import Path, ThreadPoolExecutor, a, encode, rows, run


def sprint(c):
    i, j, k, l, m = c
    return encode(f"r{i} rj{j} r rj{k} r{l} rj{m} r rj50 r80")


def test(c):
    start, case = c
    b = a[: 2 * start] + sprint(case)[:220]
    r = next(rows(run(b, False)))
    return -r[3], r[4] // 512, r[2], r[10], case


if __name__ == "__main__":
    g = random.Random(9173)
    cases = [
        (
            g.randint(1, 12),
            g.randint(9, 18),
            g.randint(19, 48),
            g.randint(1, 13),
            g.randint(9, 19),
        )
        for _ in range(1650)
    ]
    with ThreadPoolExecutor(6) as pool:
        for t, x in [(7451, 329), (7829, 555)]:
            out = sorted(pool.map(test, [(t, c) for c in cases]))
            print(t, sum(-z[0] >= x * 512 for z in out), out[:2], flush=True)
            Path(f".local/stair{t}").write_text(repr(out))
