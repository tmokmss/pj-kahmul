from pulseface import Path, ThreadPoolExecutor, best, json, keyboard, rows, run


def sync(q):
    j, k, n = q
    z = bytearray(best)
    z[2 * 14462 + 1] = 0
    z[2 * j + 1] |= 2
    v = z[: 2 * k] + z[2 * (k + n) :]
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    r = next(rows(run(sync(q), False)))
    return [-r[1], r[2], q, r[:19]]


if __name__ == "__main__":
    jobs = [(j, k, n) for j, n in [(14466, 3), (14469, 5)] for k in range(14479, 14733)]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(sum(r[0] == -91 for r in out), out[:1], max(out, key=lambda r: r[1]))
    Path("pulsesync-search.json").write_text(json.dumps(out) + "\n")
