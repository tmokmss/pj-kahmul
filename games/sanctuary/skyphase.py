from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, rows, run
from select_run import compact

base = (
    encode(Path("skyjump.txt").read_text())
    + encode(Path("preweapon.txt").read_text())[13170:]
)


def change(c):
    i, j, k = c
    b = bytearray(base)
    for t in (10079, 10112, 10700):
        b[2 * t + 1] = 0
    for t, w in ((i, 1), (j, 2), (k, 1)):
        b[2 * t + 1] = w
    return b


def test(c):
    b = change(c)
    r = next(rows(run(b[:20380], False)))
    if r[16] >= 220 and r[4] < 240 * 512:
        z = next(rows(run(b, False)))
        return -int(z[1] == 91), z[2] if z[1] == 91 else -z[2], z[1], r[15], c


if __name__ == "__main__":
    cases = [
        (i, j, k)
        for i in range(10063, 10090, 2)
        for j in range(10104, 10146, 2)
        for k in (10445, 10514, 10642, 10700)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), sum(z[0] < 0 for z in out), out[:2])
    Path(".local/skyphase").write_text(repr(out))
    if out and out[0][0] < 0:
        b = change(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("skyphase.txt").write_text(compact(b[: 2 * t]))
