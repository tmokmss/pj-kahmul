from keymap import keyboard
from secondchain import Path, ThreadPoolExecutor, json, product, rows, run, selected
from select_run import compact
from trimroute import trim


def link(c):
    shift, release, k, aim = c
    v = bytearray(selected[: 2 * 13711])
    v[2 * 13690 + 1] = 0
    v[2 * release + 1] |= 2
    for i in range(13631, 13711, 2):
        if i >= 13635 + shift:
            v[2 * i + 1] &= 254
            v[2 * i] = 129 if (i - 13635 - shift) % 4 == 0 else 130
        if i == k:
            v[2 * i] = 128 + aim
    v[2 * 13635 + 1] &= 254
    v[2 * (13635 + shift) + 1] |= 1
    return v


def combine(c, t):
    b = link(c)[: 2 * t] + selected[2 * 13711 :] + bytes(100)
    return trim(trim(b, 10996, 2), 9894, 4)


def test(c):
    v = link(c)
    r = next(rows(run(v, False)))
    if r[16] not in (221, 222) or r[7] != 21:
        return
    a = list(rows(run(v).split("@ 13655 ", 1)[1]))
    t = next(p[0] for p in a if p[16] in (221, 222))
    if t >= 13711:
        return
    b = combine(c, t)
    p = next(rows(run(b, False)))
    return [-p[1], p[2], t, c, p[:17]]


if __name__ == "__main__":
    jobs = list(
        product(
            [-2, 0, 2], range(13686, 13697, 2), range(13631, 13710, 2), [1, 2, 4, 8]
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:2])
    Path("secondlink-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        _, _, t, c, _ = out[0]
        b = combine(c, t)
        assert keyboard(b) == b
        end = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("secondlink.txt").write_text(compact(b[: 2 * end]))
