import re

from lower import Path, ThreadPoolExecutor, encode, k, random, rows, run, sys, time


def test(case):
    i, cmd = case
    b = k[: 2 * i] + encode(cmd)
    r = next(rows(run(b, False)))
    if not r[7]:
        return
    gates = re.findall(r"\|322,(1648|1792),\d+,(\d+),(\d+)", r[-1])
    if len(gates) < 2:
        return
    return (
        sum(min(32, 1000 - int(h)) for x, h, m in gates),
        -r[2],
        r[7],
        r[3] // 512,
        r[4] // 512,
        i,
        cmd,
    )


def gen(g):
    i = g.randint(3726, 3756)
    n = g.randint(1, 22)
    m = g.randint(5, 28)
    cmd = (
        f"lp ljf{n} "
        + g.choice(["lf", "rf", "f"])
        + str(m)
        + " dq "
        + ("dj d djs d5 " * 10)
    )
    return i, cmd


if __name__ == "__main__":
    n, t, seed = map(int, sys.argv[1:])
    g = random.Random(seed)
    start = time.monotonic()
    top = []
    with ThreadPoolExecutor(6) as pool:
        for i in range(0, n, 64):
            top = sorted(
                top
                + list(
                    filter(
                        None, pool.map(test, [gen(g) for _ in range(min(64, n - i))])
                    )
                ),
                reverse=True,
            )[:15]
            if top:
                print(i, top[0], flush=True)
                Path(".local/pret").write_text(repr(top))
            if time.monotonic() - start > t:
                break
