from entryjoin import Path, ThreadPoolExecutor, ast, compact, enter, join, rows, run


def walk():
    states = {(0, 0): b""}
    for t in range(38):
        step = {}
        for (x, v), seq in states.items():
            for k in (2, 0):
                w = max(0, v + (85 if k and v < 812 else 0) - 51)
                y = x + (w if w > 51 else 0)
                if y + (37 - t) * 834 >= 206336 - 185858:
                    step.setdefault((y, w), seq + bytes([k]))
        states = step
    return {206336 - x: s for (x, v), s in states.items() if v == 782}


def build(c):
    z, t, s = c
    b = bytearray(join(z, t))
    for j, key in enumerate(s):
        b[2 * (t + j)] = key | (b[2 * (t + j)] & 128)
    return b


def test(z):
    b = enter(z)
    t = (
        next(
            r[0]
            for r in rows(run(b))
            if r[1] == 87 and r[0] > 8300 and r[-1].startswith("Ended")
        )
        - 1
    )
    c = z, t, patterns[z[1]]
    b = build(c)
    q = next(rows(run(b[: 2 * (t + 38)], False)))
    r = next(rows(run(b, False)))
    return -int(r[1] == 91), r[2] if r[1] == 91 else -r[2], q[3], q[5], c


patterns = walk()
if __name__ == "__main__":
    cases = [
        z
        for z in ast.literal_eval(Path(".local/ballentry").read_text())
        if z[1] in patterns and z[0] < 153
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(patterns), len(out), sum(z[0] < 0 for z in out), out[:1])
    Path(".local/entrymatch").write_text(repr(out))
    if out and out[0][0] < 0:
        b = build(out[0][-1])
        n = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("entrymatch.txt").write_text(compact(b[: 2 * n]))
