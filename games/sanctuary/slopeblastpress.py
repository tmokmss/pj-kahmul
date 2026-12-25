from mesacheck import best, keyboard
from select_run import compact
from slopeblastwall import Path, ThreadPoolExecutor, json, rows, run, wall


def pause(c):
    path, i, n = c
    v = wall(path)
    b = bytearray(v)
    g = len(b) // 2 - 14988
    for t in range(9750, 9768):
        if t % 2 == 0:
            b[2 * (t + g)] |= 128
            b[2 * (t + g) + 1] |= 128
    for t in range(i, i + n):
        b[2 * (t + g)] &= 127
        b[2 * (t + g) + 1] &= 127
    return bytes(b)


def finish(c, t):
    return pause(c)[: 2 * t] + best[2 * 10041 :]


def test(c):
    b = pause(c)
    g = len(b) // 2 - 14988
    p = next(rows(run(b[: 2 * (10049 + g)], False)))
    if p[16] != 501:
        return
    a = rows(run(b[: 2 * (10049 + g)]).split("@ 9990 ", 1)[1])
    t = next(r[0] for r in a if r[16] == 501)
    r = next(rows(run(finish(c, t), False)))
    return [-r[1], r[2], c, t, r[:15]]


if __name__ == "__main__":
    paths = [
        c
        for _, _, c, p, r in json.loads(Path("slopeblastwall-search.json").read_text())
        if r[3] // 512 == 151
    ]
    jobs = [
        (c, i, n)
        for c in paths[::2]
        for i in range(9742, 9830, 4)
        for n in (0, 4, 10, 18, 28, 42)
        if i + n < 9845
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(p[0] == -91 for p in out), out[:1])
    Path("slopeblastpress-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        v = finish(*out[0][2:4])
        assert v == keyboard(v)
        Path("slopeblastpress.txt").write_text(compact(v))
