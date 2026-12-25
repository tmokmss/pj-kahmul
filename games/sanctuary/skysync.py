import ast
import re

from skychain import Path, ThreadPoolExecutor, base, compact, join, random, rows, run


def sync(c):
    b = join(c)
    r = next(rows(run(b[: 2 * 10170], False)))
    m = re.search(r"WaitTicks\(1000, 23, (\d+)\)", r[-1])
    if m:
        return c, 10170 + int(m[1]) - 199


def fire(c):
    (s, t), i, j = c
    b = join(s)[: 2 * t] + base[2 * 10190 :]
    b[2 * (t + 510) + 1] = 0
    b[2 * (t + 1139) + 1] = 0
    b[2 * (t + i) + 1] = 1
    b[2 * (t + j) + 1] = 2
    return b


def test(c):
    b = fire(c)
    t = c[0][1]
    r = next(rows(run(b[: 2 * (t + 563)], False)))
    if r[7]:
        h = [int(q.split(",")[3]) for q in r[-1].split("|") if q.startswith("342,")]
        if r[16] >= 400:
            z = next(rows(run(b, False)))
            return -int(z[1] == 91), z[2] if z[1] == 91 else -z[2], -r[7], c
        if len(h) == 8:
            return 1, sum(max(x - 899, 0) for x in h), -r[7], c


if __name__ == "__main__":
    g = random.Random(178)
    starts = sorted(
        {
            z[-1]
            for z in ast.literal_eval(Path(".local/skychain").read_text())
            if z[2] <= -22
        }
    )
    with ThreadPoolExecutor(6) as pool:
        synced = list(filter(None, pool.map(sync, starts)))
        cases = [
            (g.choice(synced), i, i + g.randint(29, 110))
            for i in (g.randint(248, 458) for _ in range(1420))
        ]
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(synced), len(out), sum(z[0] <= 0 for z in out), out[:3])
    Path(".local/skysync").write_text(repr(out))
    if out and out[0][0] < 0:
        b = fire(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("skysync.txt").write_text(compact(b[: 2 * t]))
