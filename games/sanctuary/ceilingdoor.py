from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, rows, run
from select_run import compact

src = encode(Path("backearly.txt").read_text())


def fly(c):
    t, j, k, h, m = c
    return src[: 2 * t] + encode(f"rj{j} r{k} rj{h} r{m} d") + src[14622:]


def test(c):
    b = fly(c)
    delta = (len(src) - len(b)) // 2
    r = next(rows(run(b[: 2 * (7344 - delta)], False)))
    if r[1] == 88:
        return r[2], delta, c


if __name__ == "__main__":
    cases = [
        (t, j, k, h, m)
        for t in range(7212, 7218)
        for j in (1, 2)
        for k in range(29, 33)
        for h in range(28, 37)
        for m in range(1, 5)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
        ends = list(pool.map(lambda z: next(rows(run(fly(z[-1]), False)))[:8], out))
    wins = sorted((r[2], z) for r, z in zip(ends, out) if r[1] == 91)
    print(len(cases), len(out), len(wins), wins[:2], out[:2])
    Path(".local/ceilingdoor").write_text(repr(wins))
    if wins:
        Path("ceilingdoor.txt").write_text(compact(fly(wins[0][-1][-1])))
