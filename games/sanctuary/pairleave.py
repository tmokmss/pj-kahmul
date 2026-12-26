from paireye import (
    Path,
    ThreadPoolExecutor,
    burst,
    json,
    keyboard,
    pair,
    product,
    rows,
    run,
)

candidates = {}
for _, q, p, e in json.loads(Path("paireye.json").read_text()):
    candidates.setdefault(p[3], q)


def leave(q):
    x, delay, n = q
    z = candidates[x]
    k = 17126 + 2 * z[1]
    v = burst(z)[: 2 * k] + bytes.fromhex("0100") * delay + pair[2 * 17127 :]
    v = bytearray(v)
    for i in range(k + delay, k + delay + 6):
        v[2 * i] = (v[2 * i] & 191) + 64 * (i < k + delay + n)
        v[2 * i + 1] = (v[2 * i + 1] & 191) + 64 * (i < k + delay + n)
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = leave(q)
    a = list(rows(run(v + bytes(20))))
    r = next((p[:19] for p in a if p[2] == 5378), None)
    return [-a[-1][1], a[-1][2], q, r, a[-1][:17]]


if __name__ == "__main__":
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, product(candidates, range(3), range(1, 7))))
    print(
        len(out), sum(bool(t[3]) for t in out), sum(t[0] == -91 for t in out), out[:1]
    )
    Path("pairleave.json").write_text(json.dumps(out) + "\n")
