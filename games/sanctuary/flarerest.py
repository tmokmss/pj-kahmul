from flareland import Path, ThreadPoolExecutor, compact, json, keyboard, land, rows, run

cases = json.loads(Path("flareland-search.json").read_text())


def moves(r):
    x, v = r[3], r[5]
    states = {(x, v): ""}
    for i in range(9):
        layer = {}
        for (p, u), seq in states.items():
            for d in (0, 1, 2):
                w = u + (85 if d == 2 else -85 if d == 1 and u > -812 else 0)
                w = max(0, w - 51) if w > 0 else min(0, w + 51)
                pos = p + (w if abs(w) > 51 else 0)
                layer.setdefault((pos, w), seq + str(d))
        states = layer
    options = {}
    for (p, u), seq in states.items():
        while abs(u) > 51:
            u -= 51 if u > 0 else -51
            if abs(u) > 51:
                p += u
        if abs(p - 81774) < 90:
            options.setdefault(p, seq)
    return list(options.items())


def rest(q):
    params, _p, seq = q
    v = bytearray(land(params))
    for i, d in enumerate(seq, 11000 - params[2]):
        v[2 * i] = (v[2 * i] & 252) | int(d)
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = rest(q)
    r = next(rows(run(v[: 2 * (11386 - q[0][2])], False)))
    if r[16] != 501:
        return
    e = next(rows(run(v, False)))
    return [-e[1], e[2], q, r[:17], e[:17]]


if __name__ == "__main__":
    jobs = [
        (q, p, seq) for _, _, q, r, _e in cases if q[2] >= 18 for p, seq in moves(r)
    ]
    print(len(jobs), flush=True)
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("flarerest-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("flarerest.txt").write_text(compact(rest(out[0][2])))
