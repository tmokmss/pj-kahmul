import ast
import random

from skyphase import Path, ThreadPoolExecutor, change, compact, rows, run

starts = sorted(
    {z[-1][:2] for z in ast.literal_eval(Path(".local/skyphase").read_text())}
)


def shoot(c):
    pair, i, j = c
    b = change((*pair, i))
    b[2 * 11329 + 1] = 0
    b[2 * j + 1] = 2
    return b


def test(c):
    b = shoot(c)
    r = next(rows(run(b[: 2 * 10753], False)))
    if r[7]:
        h = [int(q.split(",")[3]) for q in r[-1].split("|") if q.startswith("342,")]
        if r[16] >= 400:
            z = next(rows(run(b, False)))
            return -int(z[1] == 91), z[2] if z[1] == 91 else -z[2], -r[7], c
        if len(h) == 8:
            return 1, sum(max(x - 899, 0) for x in h), -r[7], c


if __name__ == "__main__":
    g = random.Random(737)
    cases = [
        (g.choice(starts), i, i + g.randint(25, 170))
        for i in (g.randint(10439, 10635) for _ in range(1350))
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), sum(z[0] <= 0 for z in out), out[:3])
    Path(".local/skyeyes").write_text(repr(out))
    if out and out[0][0] < 0:
        b = shoot(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("skyeyes.txt").write_text(compact(b[: 2 * t]))
