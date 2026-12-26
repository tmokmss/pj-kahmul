from flarerest import (
    Path,
    ThreadPoolExecutor,
    cases,
    compact,
    json,
    moves,
    rest,
    rows,
    run,
)


def halt(q):
    n, job = q
    v = bytearray(rest(job))
    for i in range(10981 - n, 10981):
        v[2 * i] = (v[2 * i] & 252) | 2
    return bytes(v)


def test(q):
    v = halt(q)
    r = next(rows(run(v[:22734], False)))
    if r[16] != 501:
        return
    e = next(rows(run(v, False)))
    return [-e[1], e[2], q, r[:17], e[:17]]


if __name__ == "__main__":
    jobs = []
    for _, _, q, r, e in cases:
        if q[2] != 19:
            continue
        for n in range(1, 5):
            a = next(rows(run(halt((n, (q, 0, "")))[:21962], False)))
            if a[16] == 101:
                jobs.extend((n, (q, p, seq)) for p, seq in moves(a))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("flarehalt-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("flarehalt.txt").write_text(compact(halt(out[0][2])))
