from coverrock import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    new,
    os,
    reset,
    rows,
    run,
)


def trial(i):
    w = reset(new, i, 0)[: 2 * (i + 2)] + bytes([72, 64]) * (5169 - i)
    a = list(rows(run(w)))
    p = next((p for p in a[i + 3 :] if p[10] & 8), None)
    if not p:
        return
    t = p[0]
    w = reset(w[: 2 * t] + bytes([66, 64]) * 52, t - 1, 0)
    w = reset(w, t + 1, 0)
    assert keyboard(w) == w
    b = list(rows(run(w)))
    r = b[-1]
    assert r[2] == p[2] + 52
    return [i, p[:11], r[:11], r[3] + 1535 * (1157 - r[2])]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(5) as pool:
        out = list(filter(None, pool.map(trial, range(5121, 5167))))
    print(len(out), max(out, key=lambda r: r[3]))
    Path("coverdive.json").write_text(json.dumps(out) + "\n")
