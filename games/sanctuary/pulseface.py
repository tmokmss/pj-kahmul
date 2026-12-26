from ridgecovercheck import (
    Path,
    ThreadPoolExecutor,
    best,
    encode,
    json,
    keyboard,
    product,
    rows,
    run,
)


def burst(q):
    start, back, pattern = q
    v = bytearray(best[: 2 * start])
    for i in range(start, 14486):
        d = pattern[(i - start) % len(pattern)].replace("-", "")
        v += keyboard(encode(d + "is" + ("q" if i == back else "") + " . e"))
    return bytes(v)


def test(q):
    v = burst(q)
    a = list(rows(run(v).split("@ 14400 ", 1)[1]))
    hit = next((r for r in a if r[24] and r[16] in (221, 222)), None)
    return [(hit[2] if hit else 9999), q, (hit or a[-1])[:19]]


if __name__ == "__main__":
    jobs = list(
        product(
            [14408, 14409, 14410, 14411],
            range(14455, 14470, 2),
            ["r", "l", "lr", "rl", "rrl", "llr", "-", "r-l-", "u", "d"],
        )
    )
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(out[:2], sum(r[0] < 4731 for r in out))
    Path("pulseface-search.json").write_text(json.dumps(out) + "\n")
