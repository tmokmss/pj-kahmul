import re
from random import Random

from firstgate import Path, ThreadPoolExecutor, encode, rows, run, src


def build(c):
    i, n, j, h, d = c
    return src[: 2 * i] + encode(f"l{n} lj{j} {d}{h} " + "dj d djs d5 " * 15)


def test(c):
    r = next(rows(run(build(c)[:7580], False)))
    z = re.search(r"322,1792,136,(\d+),(\d+)", r[-1])
    if z and r[7]:
        return -int(z[2]), int(z[1]), -r[7], r[3] // 512, r[4] // 512, c


if __name__ == "__main__":
    g = Random(491)
    cases = [
        (
            g.randint(3669, 3709),
            g.randint(1, 13),
            g.randint(10, 49),
            g.randint(1, 17),
            g.choice(["r", "rdj", "d", "df", "rd", "ld", "l"]),
        )
        for _ in range(3000)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), sum(z[0] == -2 for z in out), out[:5])
    Path(".local/underpass").write_text(repr(out))
