from quickeyes import Path, ThreadPoolExecutor, ast, foe, leave, rows, run
from select_run import compact

cases = sorted(
    z[-1]
    for z in ast.literal_eval(Path(".local/quickeyes").read_text())
    if z[0] == -313 and z[1] == 1
)


def aim(c):
    z, t, j, k = c
    b = leave(z)
    off = z[2] - 6738
    for x in range(10800, 10900):
        b[2 * (x + off) + 1] = 0
    b[2 * (t + off) + 1] = 1
    for x in range(j, j + k):
        i = 2 * (x + off)
        b[i] = (b[i] & ~12) | 4
    return b


def test(c):
    b = aim(c)
    r = next(rows(run(b, False)))
    if r[1] == 91:
        return r[2], -r[7], c
    z = next(rows(run(b[: 2 * (c[0][2] + 10875 - 6738)], False)))
    return 10000 + sum(q[3] - 899 for q in foe(z, 3)), r[15], c


if __name__ == "__main__":
    trials = [
        (cases[0], t, j, k)
        for t in range(10812, 10881, 4)
        for j in range(10810, 10857, 4)
        for k in (0, 12, 27, 40)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, trials))
    print(
        len(out),
        sum(z[0] < 10000 for z in out),
        sum(z[0] == 10000 for z in out),
        out[:2],
    )
    Path(".local/quickaim").write_text(repr(out))
    if out[0][0] < 10000:
        b = aim(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("quickaim.txt").write_text(compact(b[: 2 * t]))
