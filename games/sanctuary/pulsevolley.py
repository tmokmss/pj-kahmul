from pulsewing import (
    Path,
    ThreadPoolExecutor,
    contact,
    encode,
    json,
    keyboard,
    product,
    rows,
    run,
    salvo,
)


def volley(v, k, q):
    offset, gap, count = q
    z = bytearray(salvo(v, k, (8, offset, 0)))
    for i in range(1, count):
        j = k + 169 + i * gap
        z[2 * j - 1] |= 1
        z[2 * j + 1] |= 2
    return bytes(z) + keyboard(encode("rf260"))


def test(q):
    v, k = inputs
    w = volley(v, k, q)
    a = list(rows(run(w, seed=s).split(f"@ {k + 150} ", 1)[1]))
    r = next((r for r in a if r[24] and r[16] in (221, 222)), None)
    return [
        r[2] if r else 9999,
        min(p[15] for p in a),
        q,
        (r or a[-1])[:19],
        a[-1][:19],
    ]


if __name__ == "__main__":
    data = {}
    with ThreadPoolExecutor(4) as pool:
        for s in (323001, 323055, 323083, 323098, 323126):
            inputs = contact(s)
            out = sorted(
                pool.map(test, product(range(2), range(4, 19, 2), range(2, 8)))
            )
            print(s, sum(r[0] < 9999 for r in out), out[0][:3], flush=True)
            data[s] = out
    Path("pulsevolley-search.json").write_text(json.dumps(data) + "\n")
