from itertools import product

from trimroute import Path, ThreadPoolExecutor, json, rows, run, selected


def attack(c):
    start, turn, phase, release = c
    v = bytearray(selected[: 13711 * 2])
    for i in range(13620, 13711):
        fire = i >= start and (i - start) % 2 == 0
        v[2 * i] = (1 if fire and (i - start + phase) % turn == 0 else 2) + 128 * fire
        v[2 * i + 1] = 128 * fire + int(i == start) + 2 * int(i == start + release)
    return v


def test(c):
    v = attack(c)
    r = next(rows(run(v, False)))
    if r[16] not in (221, 222) or r[7] != 21:
        return
    a = list(rows(run(v).split("@ 13655 ", 1)[1]))
    t = next(p[0] for p in a if p[16] in (221, 222))
    if t >= 13711:
        return
    b = v[: 2 * t] + selected[2 * 13711 :]
    p = next(rows(run(b, False)))
    return [-p[1], p[2], t, c, p[:16]]


if __name__ == "__main__":
    jobs = list(
        product(range(13622, 13639), [4, 6, 8, 10], [0, 2, 4], range(48, 63, 2))
    )
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:2])
    Path("secondchain-search.json").write_text(json.dumps(out) + "\n")
