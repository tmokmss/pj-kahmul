from ledgehop import Path, ThreadPoolExecutor, hop, json, product, rows, run, winner

paths = {}
for t, c, p in json.loads(Path("ledgehop-search.json").read_text()):
    paths.setdefault(tuple(p[:10]), c)
opts = list(paths.items())


def fly(c):
    k, shift, n = c
    p, a = opts[k]
    i = p[0] + shift
    return hop(a)[: 2 * i] + winner[8214 * 2 : 2 * (8431 + n)] + winner[8466 * 2 :]


def test(c):
    b = fly(c)
    d = (len(b) - len(winner)) // 2
    r = next(rows(run(b[: 2 * (8748 + d)], False)))
    if r[7] < 40 or r[3] > 1142 * 512 or not 185 * 512 <= r[4] <= 202 * 512:
        return
    q = next(rows(run(b, False)))
    return [-q[1], q[2], c, d, r[:15], q[:15]]


if __name__ == "__main__":
    jobs = list(product(range(len(opts)), range(-4, 5), range(19, 35)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("ledgefly-search.json").write_text(json.dumps(out) + "\n")
