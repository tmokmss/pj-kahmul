import re

from firstgate import Path, ThreadPoolExecutor, encode, rows, run

base = encode(Path("dropxp.txt").read_text())


def shift(i):
    d = "l" if i < 0 else "r"
    return (
        base[:19408]
        + encode(d + str(abs(i)) if i else "")
        + bytes(2 * (292 - abs(i)))
        + base[19992:]
    )


def test(i):
    r = next(rows(run(shift(i)[:21928], False)))
    return (
        r[16],
        len(re.findall(r"\|342,-?\d+,-?\d+,\d+,21", r[-1])),
        r[7],
        i,
        r[17] // 512,
        r[15],
    )


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = list(pool.map(test, range(-200, 41)))
    Path(".local/shiftboss").write_text(repr(out))
    print([v for v in out if v[0] >= 400][:10], sorted(out, reverse=True)[:3])
