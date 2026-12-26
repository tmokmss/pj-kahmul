from ridgeledge import (
    Path,
    ThreadPoolExecutor,
    encode,
    json,
    keyboard,
    ledge,
    product,
    rows,
    run,
    setup,
)


def glide(v, k, q):
    start, hold, attack = q
    return v[: 2 * (k + start)] + keyboard(encode(f"l lj{attack}{hold} l{attack}70"))


def test(q):
    w = glide(v, k, q)
    assert keyboard(w) == w
    a = list(rows(run(w, seed=316003).split(f"@ {k + 300} ", 1)[1]))
    r = min(a, key=lambda r: r[3] if r[7] > 0 else 999999)
    return [r[3] // 512, -r[7], q, r[:15], a[-1][:15]]


if __name__ == "__main__":
    z, k = setup(316003)
    v = ledge(z, k, (14, 1, 195, 7))
    jobs = list(product(range(322, 365), [25, 50], ["", "f"]))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(r[0] < 448 for r in out), out[:2])
    Path("ridgeglide-search.json").write_text(json.dumps(out) + "\n")
