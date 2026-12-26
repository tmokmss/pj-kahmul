from landburst import (
    Path,
    ThreadPoolExecutor,
    burst,
    json,
    keyboard,
    os,
    product,
    rows,
    run,
)

candidates = [burst((11153, 8, 4, 128)), burst((11155, 7, 4, 128))]


def match(q):
    src, t, n = q
    v = bytearray(candidates[src])
    for i in range(t, t + n):
        v[2 * i] &= 127
        v[2 * i + 1] &= 127
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = match(q)
    r = next(rows(run(v[: 2 * 12058], False)))
    if not any(
        x.startswith("322,336,184,") and x.endswith(",2") for x in r[-1].split(" |")
    ):
        return
    b = next(rows(run(v[: 2 * 12689], False)))
    if b[3] != 84662:
        return
    p = next(rows(run(v[: 2 * 13066], False)))
    e = next(rows(run(v, False)))
    return [-e[1], e[2], q, b[:15], p[:17], e[:17]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        q
        for q in product(
            range(2),
            [11197, 11267, 11333, 11401, 11465, 11533, 11604],
            range(2, 114, 2),
        )
        if q[1] + q[2] <= 11648
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] == -91 for t in out), out[:1])
    Path("landmatch.json").write_text(json.dumps(out) + "\n")
