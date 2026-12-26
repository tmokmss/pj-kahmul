from trimlimit import compact
from twinland import Path, ThreadPoolExecutor, json, land, product, rows, run, v

starts = []
for k in [0, 1, 8]:
    b = land((k, 9226, 9236, 2))[: 2 * 9458] + v[9248 * 2 :]
    starts.append(b)


def aim(c):
    k, t, n, d = c
    b = bytearray(starts[k])
    for i in range(t + 210, t + 210 + n):
        if d == 0:
            b[i * 2] &= 127
            b[i * 2 + 1] &= 127
        else:
            b[i * 2] = b[i * 2] & 243 | d
    return b


def test(c):
    b = aim(c)
    r = next(rows(run(b[: 2 * 10222], False)))
    if r[7] != 34 or r[3] > 176 * 512:
        return
    p = next(rows(run(b, False)))
    return [-p[1], p[2], c, r[:19], p[:15]]


if __name__ == "__main__":
    jobs = list(product(range(3), range(9580, 9802, 4), [2, 6, 12, 22, 40], [0, 4, 8]))
    with ThreadPoolExecutor(7) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("twinfall-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("twinfall.txt").write_text(compact(aim(out[0][2])))
