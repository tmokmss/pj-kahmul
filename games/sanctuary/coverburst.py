import os

from covercheck import Path, ThreadPoolExecutor, json, keyboard, new, product, rows, run


def burst(q):
    start, end, pattern = q
    v = bytearray(new[: 2 * start])
    for i in range(start, end):
        d = new[2 * i] & 15
        if pattern != "keep":
            d = (d & 3) | int(pattern[(i - start) % len(pattern)])
        v += bytes([160 | d, 144 | (new[2 * i + 1] & 3), 0, 0, 0, 8])
    v += new[2 * end :]
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = burst(q)
    r = next(rows(run(v[: len(v) - 2 * (18028 - 16000)], False)))
    if not r[-1].startswith("WaitTicks(900,"):
        return
    t = r[2] + int(r[-1].split(",")[2].split(")")[0]) - 299
    return [t, q, r[:17]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        q
        for q in product(
            range(15912, 15959, 2),
            [15922, 15932, 15939, 15945, 15950, 15956, 15963],
            ["keep", "0", "4", "04", "40", "440"],
        )
        if q[0] < q[1]
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("coverburst.json").write_text(json.dumps(out) + "\n")
