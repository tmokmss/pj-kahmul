from detachbat import Path, ThreadPoolExecutor, b, compact, json, product, rows, run


def change(c):
    start, length, aim = c
    v = b.copy()
    for j in range(start, start + length):
        i = 2 * (11606 + j)
        if aim < 0:
            v[i] &= 127
            v[i + 1] &= 127
        else:
            v[i] = v[i] & 243 | aim
    return v


def test(c):
    v = change(c)
    p = next(rows(run(v, False)))
    if p[1] == 91 or p[2] > 5434:
        return [-p[1], p[2], c]


if __name__ == "__main__":
    jobs = list(product(range(1130, 1205), [1, 3, 6, 9, 12], [-1, 0, 4, 8]))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(x[0] == -91 for x in out), out[:3])
    Path("batspawn-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("batspawn.txt").write_text(compact(change(out[0][-1])))
