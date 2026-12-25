import random

from run import encode
from skyfirst import burst
from skyphase import Path, ThreadPoolExecutor, base, compact, rows, run

src = burst((9355, 9439, 1))[: 2 * 9448]


def join(c):
    n, i, j = c
    b = src + encode(f"l{n} .{346 - n}") + base[2 * 9814 :]
    b[2 * 10059 + 1] = b[2 * 10092 + 1] = 0
    b[2 * i + 1] = 1
    b[2 * j + 1] = 2
    return b


def test(c):
    b = join(c)
    r = next(rows(run(b[: 2 * 10170], False)))
    if r[16] >= 220 and r[4] < 240 * 512:
        z = next(rows(run(b[: 2 * 10733], False)))
        if z[7] and z[16] >= 400:
            q = next(rows(run(b, False)))
            return -int(q[1] == 91), q[2] if q[1] == 91 else -q[2], -z[7], c
        return 1, -z[7], -r[7], c


if __name__ == "__main__":
    g = random.Random(911)
    cases = [
        (g.randint(39, 49), g.randint(10040, 10066), g.randint(10083, 10124))
        for _ in range(1040)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), sum(z[0] <= 0 for z in out), out[:3])
    Path(".local/skychain").write_text(repr(out))
    if out and out[0][0] < 0:
        b = join(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("skychain.txt").write_text(compact(b[: 2 * t]))
