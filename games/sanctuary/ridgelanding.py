import re

from ridgeglide import (
    Path,
    ThreadPoolExecutor,
    encode,
    glide,
    json,
    keyboard,
    ledge,
    product,
    rows,
    run,
    setup,
)


def land(z, k, q):
    shot, gap = q
    w = glide(ledge(z, k, (14, 1, 195, 7)), k, (346, 50, ""))
    v = bytearray(w[: 2 * (k + 410)] + keyboard(encode("lf580")))
    for i in [shot, shot + gap]:
        v[2 * (k + i)] |= 128
        v[2 * (k + i) + 1] |= 128
    assert keyboard(v) == v
    return bytes(v)


def score(w, k, s):
    a = list(rows(run(w, seed=s).split(f"@ {k + 300} ", 1)[1]))
    hits = [
        next((r[2] for r in a if re.search(rf"\|322,{x},184,\d+,2\b", r[-1])), 9999)
        for x in (368, 336)
    ]
    r = min(a, key=lambda r: r[3] if r[7] > 0 else 999999)
    return [*hits, r[3] // 512, r[:15], a[-1][:15]]


def test(q):
    return score(land(z, k, q), k, 316003) + [q]


if __name__ == "__main__":
    z, k = setup(316003)
    jobs = list(product(range(350, 402), [4, 6, 8]))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(
        len(out), sum(r[2] < 448 for r in out), sum(r[1] < 9999 for r in out), out[:1]
    )
    Path("ridgelanding-search.json").write_text(json.dumps(out) + "\n")
