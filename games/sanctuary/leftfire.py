from random import Random

from splitend import Path, ThreadPoolExecutor, compact, encode, keys, rows, run


def build(c):
    i, j, n, t, k = c
    b = keys[: 2 * i] + encode(f"rf{j} lf{n} f150")
    return b[: 2 * t] + encode(f"rf{k} lf2 f115 .220")


def test(c):
    r = next(rows(run(build(c), False)))
    return -r[1], r[2] if r[1] == 91 else r[15], -r[7], c, r[0]


if __name__ == "__main__":
    g = Random(931)
    cases = [
        (
            g.randint(11620, 11665),
            g.randint(1, 10),
            g.randint(1, 6),
            g.randint(11715, 11745),
            g.randint(1, 22),
        )
        for _ in range(1800)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(sum(z[0] == -91 for z in out), out[:4])
    Path(".local/leftfire").write_text(repr(out))
    if out[0][0] == -91:
        z = out[0]
        b = build(z[3])
        stop = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path(".local/leftwin").write_text(compact(b[: 2 * stop]))
