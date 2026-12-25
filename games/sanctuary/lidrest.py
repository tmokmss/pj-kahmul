from itertools import product

from lidfinish import Path, ThreadPoolExecutor, compact, json, rows, run, wait

cases = json.loads(Path("lidfinish-cases.json").read_text())


def rest(c):
    i, t, n = c
    b = wait(cases[i][-1]) + bytes(200)
    for j in range(t, t + n):
        b[j * 2] &= 127
        b[j * 2 + 1] &= 127
    return b


def test(c):
    p = next(rows(run(rest(c), False)))
    return -p[1], p[2], p[15], c


if __name__ == "__main__":
    tests = list(
        product(
            [0, 2, 4, 6, 15, 23, 25, 27, 33], range(10460, 10590, 10), range(2, 60, 4)
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, tests))
    print(len(out), sum(x[0] == -91 for x in out), out[:3])
    Path(".local/lidrest").write_text(json.dumps(out))
    if out[0][0] == -91:
        b = rest(out[0][-1])
        t = next(p[0] for p in rows(run(b)) if p[1] == 91)
        Path("lidrest.txt").write_text(compact(b[: 2 * t]))
