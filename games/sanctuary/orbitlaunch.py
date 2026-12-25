from orbitland import Counter, Path, ThreadPoolExecutor, ast, drop, encode, rows, run
from select_run import compact
from stonecheck import win


def make(c):
    z, i, j = c
    b = bytearray(drop(z[-1])[: 2 * 10960] + win[2 * 10992 :] + encode("f140"))
    for n in range(10960, 11132):
        b[2 * n] = (b[2 * n] & ~3) | (
            1 if n < 11037 + i or n >= 11108 else 2 if n < 11072 + j else 0
        )
    return b


def test(c):
    r = next(rows(run(make(c), False)))
    return -int(r[1] == 91), r[2] if r[1] == 91 else r[15], -r[7], r[16], c


if __name__ == "__main__":
    options = [
        z
        for z in ast.literal_eval(Path(".local/orbitland").read_text())
        if z[0] <= -5 and z[1] < 25
    ]
    cases = [
        (z, i, j)
        for z in options
        for i, j in [(0, 0), (0, 4), (0, -4), (4, 0), (-4, 0), (2, 6), (-2, -6)]
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), Counter(z[3] for z in out), out[:2])
    Path(".local/orbitlaunch").write_text(repr(out))
    if out[0][0] < 0 and out[0][1] < 6893:
        b = make(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("orbitlaunch.txt").write_text(compact(b[: 2 * t]))
