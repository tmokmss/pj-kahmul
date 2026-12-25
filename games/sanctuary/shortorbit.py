from pressreversecheck import (
    Path,
    ThreadPoolExecutor,
    encode,
    json,
    keyboard,
    rows,
    run,
)

base = encode(Path("balloslast.txt").read_text())


def shift(n):
    v = bytearray(base)
    for t in range(13188, 13188 + n):
        v[2 * t] = v[2 * t] & 252 | 1
    return v


def test(n):
    v = shift(n)
    assert keyboard(v) == v
    a = list(rows(run(v[: 2 * 13976]).split("@ 13265 ", 1)[1]))
    spawn = a[2]
    killed = next((r[:19] for r in a if r[16] == 222), None)
    start = next((r[:19] for r in a if r[16] == 311), None)
    climb = next((r[:19] for r in a if r[16] == 312), None)
    last = a[-1]
    eyes = [int(s.split(",")[3]) for s in last[-1].split("|") if s.startswith("342,")]
    return [n, spawn[17], killed, start, climb, last[:19], eyes]


if __name__ == "__main__":
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(test, range(60)))
    print(
        len(out),
        sum(bool(r[3]) for r in out),
        [
            (r[0], round(r[1] / 512, 1), r[2][0], r[4][0] if r[4] else None)
            for r in out
            if r[3]
        ][-12:],
    )
    Path("leftorbit-search.json").write_text(json.dumps(out) + "\n")
