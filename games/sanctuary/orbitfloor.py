from itertools import product

from shortorbit import Path, ThreadPoolExecutor, encode, json, keyboard, rows, run

prefix = encode(Path("orbitphase.txt").read_text())
transition = next(r for r in rows(run(prefix)) if r[16] == 400)
start = transition[0]
target = transition[17] + 154


def walk(c):
    side, l, r = c
    n = 398 - l - r - 1
    return prefix[: 2 * start] + keyboard(
        encode(f"q {side}{l} {'r' if side == 'l' else 'l'}{r} .{n - 20} p .19")
    )


def test(c):
    b = walk(c)
    p = next(rows(run(b, False)))
    if p[7] < 4 or p[4] != 304 * 512 or p[5] != 0 or p[11] != 12:
        return
    return [abs(p[3] - target), c, p[:19]]


if __name__ == "__main__":
    jobs = [
        (s, l, l + d)
        for s, l, d in product(["l", "r"], range(74, 147, 2), range(-12, 76, 3))
        if 2 * l + d < 374
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(start, target, len(jobs), len(out), out[:3])
    Path("orbitfloor-search.json").write_text(json.dumps(out) + "\n")
