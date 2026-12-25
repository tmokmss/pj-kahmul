from firstcarry import Path, ThreadPoolExecutor, carry, json, rows, run
from firstsync import keyboard, product
from select_run import compact


def equip(end):
    b = carry([12832, end, 5, 0])
    b[2 * 12941 + 1] |= 2
    return b


def change(c):
    end, start, n = c
    b = bases[end].copy()
    for i in range(n):
        t = 2 * (start + i)
        b[t] |= 4
        if i % 2 == 0:
            b[t] |= 128
            b[t + 1] |= 128
    assert keyboard(b) == b
    return b


def test(c):
    p = next(rows(run(change(c), False)))
    return [-p[1], -p[0], c, p[:19]]


if __name__ == "__main__":
    bases = {end: equip(end) for end in (12900, 12904)}
    jobs = list(product(bases, range(12970, 13241, 15), range(0, 92, 2)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(x[0] == -91 for x in out), out[:2])
    Path("firstswarm-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        Path("firstswarm.txt").write_text(compact(change(out[0][2])))
