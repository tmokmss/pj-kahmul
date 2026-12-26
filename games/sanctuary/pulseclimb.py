from pulseface import (
    Path,
    ThreadPoolExecutor,
    encode,
    json,
    keyboard,
    product,
    rows,
    run,
)

base = encode(Path("ridgeballos.txt").read_text())


def climb(v, k, q):
    delay, period, offset = q
    z = v[: 2 * k] + keyboard(encode("f" + str(delay))) + v[2 * k : 2 * (k + 161)]
    for i in range(160):
        z += keyboard(
            encode(
                ("l" if (i // 2 + offset) % period == 0 else "r") + "s"
                if i % 2 == 0
                else "r"
            )
        )
    return z


def test(q):
    v = climb(base, 13018, q)
    a = list(rows(run(v, seed=317048).split("@ 13160 ", 1)[1]))
    r = next((r for r in a if r[24] and r[16] in (221, 222)), None)
    return [r[2] if r else 9999, min(p[15] for p in a), q, (r or a[-1])[:19]]


if __name__ == "__main__":
    jobs = [(d, p, o) for d, p in product(range(5, 17), range(1, 7)) for o in range(p)]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(r[0] < 9999 for r in out), out[:2])
    Path("pulseclimb-search.json").write_text(json.dumps(out) + "\n")
