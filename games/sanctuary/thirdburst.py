from itertools import product

from firstgate import Path, ThreadPoolExecutor, encode, rows, run
from select_run import compact

base = encode(Path("firstjoin.txt").read_text())


def build(c):
    i, j, n = c
    b = bytearray(base[: 2 * (4123 - n)])
    for k in range(i, len(b) // 2):
        b[k * 2] &= 127
        if (k - i) % j == 0:
            b[k * 2] |= 128
    return b + base[2 * 4123 :]


def test(c):
    r = next(rows(run(build(c)[:8180], False)))
    if "322,1584,200,968,2" in r[-1]:
        return c


def end(c):
    r = next(rows(run(build(c), False)))
    return -r[1], r[2], -r[7], c


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        hits = list(
            filter(
                None,
                pool.map(test, product(range(4039, 4061), range(2, 6), range(19, 47))),
            )
        )
        print(len(hits), hits[:2], flush=True)
        out = sorted(pool.map(end, hits))
        Path(".local/thirdburst").write_text(repr(out))
        print(len(out), out[:3])
        if out and out[0][0] == -91:
            Path(".local/burstwin").write_text(compact(build(out[0][-1])))
