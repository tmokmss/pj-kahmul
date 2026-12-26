from keymap import keyboard
from orbitfront import Path, ThreadPoolExecutor, aim, json, product, rows, run
from select_run import compact

base = aim((14589, 1, 0, 0))


def shift(q):
    cut, j, k, l = q
    z = bytearray(base)
    for i in range(15310, 15384):
        x = z[2 * i]
        if i < 15333:
            x = (x & 191) | 64 * (i >= j)
        elif i >= 15348:
            x = (x & 252) | int(i >= k)
        if i >= 15374:
            x = (x & 191) | 64 * (i < l)
        z[2 * i] = x
        z[2 * i + 1] = (z[2 * i + 1] & 191) | (x & 64)
    return bytes(z[: 2 * cut] + z[2 * (cut + 2) :])


def test(q):
    z = shift(q)
    r = next(rows(run(z, False)))
    if r[1] == 91 or r[2] > 5890 and r[15] < 250:
        return [-r[1], r[2] if r[1] == 91 else r[15], q, r[:19]]


if __name__ == "__main__":
    jobs = list(
        product(
            [14990, 15050, 15300, 15319],
            range(15314, 15321),
            range(15349, 15359),
            range(15376, 15385),
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("orbitshift-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91 and out[0][1] < 5897:
        v = shift(out[0][2])
        assert keyboard(v) == v
        Path("orbitshift.txt").write_text(compact(v))
