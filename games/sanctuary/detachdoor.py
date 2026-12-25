from detachwing import (
    Path,
    ThreadPoolExecutor,
    compact,
    encode,
    json,
    keyboard,
    rows,
    run,
    v,
)

starts = {
    (j, i): encode(Path(f".local/wing{j}-{i}.txt").read_text())
    for j in (4, 5)
    for i in range(12)
}


def door(c):
    j, i, h, n = c
    b = starts[j, i]
    return b + keyboard(encode(f"rjf{h} r rjf{n} rf2 df45 ldf500"))


def test(c):
    b = door(c)
    r = next(rows(run(b, False)))
    if r[1] == 82 and r[7] >= 40:
        a = next(p for p in rows(run(b)) if p[1] == 82)
        e = next(rows(run(b[: 2 * a[0]] + v[6758:-100], False)))
        return [-e[1], e[2], a[2], a[0], c]


if __name__ == "__main__":
    data = json.loads(Path("detachwing.json").read_text())
    jobs = [
        (j, i, h, n)
        for j, i in starts
        for h in range(1, 12)
        for n in range(1, 51)
        if abs((data[j][i][0][3] // 512 + 3 * (h + n)) - 2360) < 14
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:4])
    Path("detachdoor-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        _, _, _, t, c = out[0]
        Path("detachdoor.txt").write_text(compact(door(c)[: 2 * t] + v[6758:-100]))
