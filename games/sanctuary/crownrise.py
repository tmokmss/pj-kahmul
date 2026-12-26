from crownbat import Path, ThreadPoolExecutor, adjust, json, product, rows, run
from keymap import keyboard
from select_run import compact

sources = json.loads(Path("crownbat-search.json").read_text())


def rise(c):
    k, i, n, d = c
    _, _, params, p, _ = sources[k]
    b, _ = adjust(params)
    j = p[0] + i
    for t in range(j, j + n):
        b[2 * t] = b[2 * t] & 176 | d
        b[2 * t + 1] &= 191
    b[2 * (j + n)] = b[2 * (j + n)] & 240 | 68
    b[2 * (j + n) + 1] |= 64
    return b


def test(c):
    b = rise(c)
    r = next(rows(run(b, False)))
    return [-r[1], r[2], c, r[:19]]


if __name__ == "__main__":
    jobs = list(product(range(len(sources)), range(-5, 20), range(1, 5), [0, 1, 2]))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("crownrise-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        b = rise(out[0][2])
        assert keyboard(b) == b
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("crownrise.txt").write_text(compact(b[: 2 * t]))
