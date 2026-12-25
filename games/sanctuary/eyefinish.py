from eyebat import Path, ThreadPoolExecutor, bat, rows, run
from run import encode
from select_run import compact


def finish(c):
    p, q, t, k, l = c
    b = bat((5, 10039, 99, 8))[:22232] + encode("rf200 .300")
    for n in range(t, t + k):
        b[2 * n] = (b[2 * n] & ~3) | int(n < t + l)
    b[2 * p + 1] = 1
    b[2 * q + 1] = 2
    return b


def test(c):
    r = next(rows(run(finish(c), False)))
    if r[1] == 91:
        return r[2], -r[7], c


if __name__ == "__main__":
    cases = [
        (p, q, t, 100, l)
        for p in range(11116, 11143, 2)
        for q in range(11146, 11178, 2)
        for t in [11142, 11143, 11144]
        for l in (1, 2)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:2])
    Path(".local/eyefinish").write_text(repr(out))
    if out and out[0][0] < 6868:
        b = finish(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("eyefinish.txt").write_text(compact(b[: 2 * t]))
