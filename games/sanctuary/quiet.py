from concurrent.futures import ThreadPoolExecutor

from closeeye import Path, a, compact, delta, rows, run


def test(c):
    i, n = c
    b = bytearray(a + bytes(420))
    for k in range(i, i + n):
        b[2 * (k - delta)] &= 127
    z = next(rows(run(b, False)))
    if z[1] == 91:
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        return z[2], c, b[: 2 * t]


if __name__ == "__main__":
    cases = [(i, n) for n in (2, 4, 8, 12, 16, 24, 36) for i in range(11900, 12036)]
    with ThreadPoolExecutor(6) as pool:
        for j in range(0, len(cases), 68):
            wins = sorted(filter(None, pool.map(test, cases[j : j + 68])))
            if wins:
                print(j + 68, len(wins), wins[0][:2])
                Path(".local/pause-win").write_text(compact(wins[0][-1]))
                break
