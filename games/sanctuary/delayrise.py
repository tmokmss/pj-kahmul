from delayedturn import (
    Path,
    ThreadPoolExecutor,
    base,
    encode,
    json,
    keyboard,
    product,
    rows,
    run,
    turn,
)


def jump(q):
    c, release, h, w, key = q
    return turn(c)[: 2 * release] + keyboard(encode(f"r {key}{h} r{w} rj24"))


def test(q):
    b = jump(q)
    r = next(rows(run(b[: 2 * 620], False)))
    if r[2] >= 190 or r[3] < 184 * 512:
        return
    a = next((r for r in rows(run(b)) if r[-1].startswith("Running(900")), None)
    if not a or a[2] >= 190:
        return
    last = next(rows(run(b[: 2 * a[0]] + base[2 * 621 :], False)))
    return [-last[1], last[2], q, a[:9]]


if __name__ == "__main__":
    opts = {}
    for x, c, r in json.loads(Path("delayedturn-search.json").read_text()):
        opts.setdefault((x, r[8]), c)
    jobs = list(
        product(
            opts.values(), range(592, 597), range(12, 17), range(1, 4), ["uj", "ruj"]
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("delayrise-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        from select_run import compact

        _, tick, q, r = out[0]
        v = jump(q)[: 2 * r[0]] + base[2 * 621 :]
        assert keyboard(v) == v and all(x & 3 != 3 and x & 12 != 12 for x in v[::2])
        Path("delayrise.txt").write_text(compact(v))
