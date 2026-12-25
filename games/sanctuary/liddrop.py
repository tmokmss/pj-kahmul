import random

from lidbat import Counter, Path, ThreadPoolExecutor, json, rows, run, wait
from select_run import compact


def test(c):
    b = wait(c)
    p = next(rows(run(b[: 2 * 9812], False)))
    if p[9] != 84 or p[7] < 15 or p[14] < 13:
        return
    q = next(rows(run(b + bytes(200), False)))
    return -q[1], q[2], p[7], p[14], q[15], c


if __name__ == "__main__":
    g = random.Random(12345)
    cases = [
        (
            g.randrange(6, 55),
            g.randrange(6, 100),
            g.randrange(94, 170),
            g.randrange(10, 112),
        )
        for _ in range(3500)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter((r[0], r[2], r[3]) for r in out), out[:3])
    Path("liddrop-cases.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        b = wait(out[0][-1]) + bytes(200)
        t = next(p[0] for p in rows(run(b)) if p[1] == 91)
        Path("liddrop.txt").write_text(compact(b[: 2 * t]))
