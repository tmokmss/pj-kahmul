from twinfall import Path, ThreadPoolExecutor, compact, json, product, rows, run, starts


def chest(c):
    k, l, r, t, n = c
    b = bytearray(starts[k])
    for i in range(9984, 10035):
        b[2 * i] = b[2 * i] & 252 | (2 if l <= i < r else 1)
        if t <= i < t + n:
            b[2 * i] &= 127
            b[2 * i + 1] &= 127
    return b


def test(c):
    b = chest(c)
    r = next(rows(run(b[:20060], False)))
    if r[7] != 34 or r[2] != 3249:
        return
    p = next(rows(run(b, False)))
    return [-p[1], p[2], c, r[:15], p[:15]]


if __name__ == "__main__":
    jobs = list(
        product(
            [0, 1],
            range(9994, 10005),
            range(10006, 10019),
            [9986, 9996, 10002, 10006],
            [6, 12, 22],
        )
    )
    with ThreadPoolExecutor(7) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("twinchest-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("twinchest.txt").write_text(compact(chest(out[0][2])))
