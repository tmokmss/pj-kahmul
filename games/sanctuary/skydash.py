import random

from lower import Path, ThreadPoolExecutor, encode, rows, run

base = encode(Path("preweapon.txt").read_text())


def move(c):
    i, j, k, t, l = c
    b = base[: 2 * i] + encode(f"rjf{j} luf{k} ujf{t} u ujf50 ruf{l}")
    return b


def test(c):
    r = next(rows(run(move(c), False)))
    if r[7] and any(
        q.startswith("322,336,184,") and q.strip().endswith(",2")
        for q in r[-1].split("|")
    ):
        return (
            abs(r[3] // 512 - 512) + abs(r[4] // 512 - 16),
            r[3] // 512,
            r[4] // 512,
            r[2],
            r[7],
            c,
        )


if __name__ == "__main__":
    g = random.Random(172)
    cases = [
        (
            g.randint(5992, 5999),
            g.randint(3, 15),
            g.randint(16, 35),
            g.randint(1, 11),
            g.randint(14, 34),
        )
        for _ in range(1200)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(
        len(out),
        sum(abs(z[1] - 512) <= 8 and z[2] <= 24 and z[3] < 3890 for z in out),
        out[:2],
    )
    Path(".local/skydash").write_text(repr(out))
