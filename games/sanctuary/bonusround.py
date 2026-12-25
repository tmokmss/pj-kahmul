from eyeammo import Path, ThreadPoolExecutor, a, rows, run
from select_run import compact


def shoot(b, c):
    i, j = c
    b = bytearray(b)
    b[2 * i + 1] = 1
    b[2 * j + 1] = 2
    return b


def test(c):
    b = shoot(a, c)
    r = next(rows(run(b, False)))
    if r[1] == 91:
        return r[2], -r[7], c


if __name__ == "__main__":
    cases = [(t, t + j) for t in range(11280, 11454) for j in (2, 4)]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), sum(z[0] < 7063 for z in out), out[:2])
    Path(".local/bonusround").write_text(repr(out))
    if out and out[0][0] < 7063:
        b = shoot(a, out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("bonusround.txt").write_text(compact(b[: 2 * t]))
