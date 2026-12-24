from quickaim import aim, cases, compact
from quickeyes import Path, ThreadPoolExecutor, rows, run
from run import encode


def align(c):
    t, n, j, k = c
    z = cases[0]
    b = aim((z, 10812, 10810, 27))
    i = t + z[2] - 6738
    b[2 * i : 2 * (i + n)] = encode(f"r{n}")
    if j:
        b[2 * (i + n + k) : 2 * (i + n + k + j)] = encode(f"l{j}")
    return b + bytes(180)


def test(c):
    r = next(rows(run(align(c), False)))
    if r[1] == 91:
        return r[2], -r[7], c


if __name__ == "__main__":
    trials = [
        (t, n, j, k)
        for t in (11050, 11125)
        for n in range(7, 26)
        for j in range(12)
        for k in (0, 4)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, trials)))
    print(len(out), out[:3])
    Path(".local/recenter").write_text(repr(out))
    if out:
        b = align(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("recenter.txt").write_text(compact(b[: 2 * t]))
