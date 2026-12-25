import re

from skyphase import Path, ThreadPoolExecutor, base, rows, run


def burst(c):
    i, j, k = c
    b = bytearray(base[: 2 * 9468])
    for n in range(i, j, 4 * k):
        b[2 * n + 1] = 1
        b[2 * n + 5] = 2
    return b


def test(c):
    b = burst(c)
    r = next(rows(run(b[: 2 * 9445], False)))
    m = re.search(r"340,-?\d+,-?\d+,(\d+),", r[-1])
    if m and int(m[1]) < 196:
        return int(m[1]), -r[7], c


if __name__ == "__main__":
    cases = [
        (i, j, k)
        for i in range(9335, 9411, 2)
        for j in range(max(i + 4, 9375), 9444, 8)
        for k in (1, 2, 3)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:3])
    Path(".local/skyfirst").write_text(repr(out))
