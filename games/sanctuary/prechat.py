import re

from lower import Path, ThreadPoolExecutor, encode, rows, run

a = encode(Path("higheyes.txt").read_text())


def shoot(c):
    i, j, k = c
    b = bytearray(a[: 2 * 5680])
    b[2 * (i - 1) + 1] = 1
    for t in range(i - 1, k + 2):
        b[2 * t] &= 127
    for t in (i, j, k):
        b[2 * t] |= 128
    b[2 * (k + 1) + 1] = 2
    return b


def test(c):
    r = next(rows(run(shoot(c), False)))
    if r[7] and "900" not in r[-1][:12] and "901" in r[-1][:22]:
        hp = [int(re.search(f"322,{x},184,([0-9]+)", r[-1])[1]) for x in [336, 368]]
        return *hp, -r[7], r[3] // 512, c


if __name__ == "__main__":
    cases = [
        (i, i + d, i + d + e)
        for i in range(5607, 5647)
        for d in range(2, 15, 2)
        for e in range(2, 19, 3)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(
        len(out), sum(z[0] < 1000 for z in out), sum(z[1] <= 968 for z in out), out[:2]
    )
    Path(".local/prechat").write_text(repr(out))
