from driftpass import ThreadPoolExecutor, encode, os, to_ballos, to_press
from flarecheck import Path, json, keyboard, keys, rows, run


def insert(v, k, n):
    w = (
        v[: 2 * k]
        + keys[-1][2 * 10731 : 2 * 10950]
        + encode("l") * n
        + encode("r") * 16
        + keyboard(encode("uf500"))
    )
    assert keyboard(w) == w
    return w


def scan(q):
    d, n = q
    w = insert(training, 8552 - d, n)
    a = list(rows(run(w, seed=316003)))
    p = next((r for r in a if r[1] == 82 and r[16] == 101), None)
    if p:
        for b in range(14):
            x, u = p[3], p[5]
            for i in range(30):
                u += 85 * (i < b)
                u = min(0, u + 51) if u < 0 else max(0, u - 51)
                if abs(u) > 51:
                    x += u
            if abs(x - 80821) < 280:
                return [p[2], abs(x - 80821), q, b, p[:10]]


def trial(r, selected):
    s, p = r[0], r[4][2]
    _, _, (d, n), b, start = selected
    w = insert(to_press(r), p[0] - d, n)
    k = p[0] + start[0] - 8552
    v = w[: 2 * k] + keyboard(encode("ruf" + str(b) + " uf460"))
    assert keyboard(v) == v
    a = list(rows(run(v, seed=s)))
    press = next((t[:19] for t in a if t[1] == 82 and t[16] == 101), None)
    assert press and press[0] == k
    end = next((t[:19] for t in a[k:] if t[15] == 0), None)
    onward, keys, trace = to_ballos(s, v, end) if end else (None, v, a)
    return [s, p, press, a[k + 30][:19], end, a[-1][:19], onward], keys, trace


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    training = encode(Path("ridgepress.txt").read_text())
    with ThreadPoolExecutor(4) as pool:
        out = sorted(
            filter(
                None,
                pool.map(scan, [(d, n) for d in range(32, 45) for n in range(7, 25)]),
            )
        )
    print(len(out), out[:3])

    jobs = [r for r in json.loads(Path("driftcarry.json").read_text()) if r[4][2]]
    with ThreadPoolExecutor(4) as pool:
        result = list(pool.map(lambda r: trial(r, out[0])[0], jobs))
    print(
        len(result),
        sum(bool(r[4]) for r in result),
        {(r[2][2] - r[1][2], r[3][3]) for r in result if r[2] and r[3]},
    )
    Path("flarepass.json").write_text(
        json.dumps({"search": out, "trials": result}) + "\n"
    )
