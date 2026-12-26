from pulseclimb import (
    Path,
    ThreadPoolExecutor,
    climb,
    encode,
    json,
    keyboard,
    product,
    rows,
    run,
)
from pulsefinishcheck import new, route


def contact(s):
    data = []

    def fight(v, b):
        r = next((r for r in b if r[1] == 87 and r[16] == 101), None)
        if r:
            data.append((v, r[0] - 8))
        return v

    route(s, new, fight)
    return data[0]


def salvo(v, k, q):
    delay, offset, missile = q
    z = bytearray(climb(v, k, (delay, 2, offset)))
    if missile >= 0:
        i = k + delay + 161 + missile
        z[2 * i - 1] |= 1
        z[2 * i + 1] |= 2
    assert keyboard(z) == z
    return bytes(z) + keyboard(encode("rf80"))


def test(q):
    w = salvo(v, k, q)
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
    s = 319006
    v, k = contact(s)
    jobs = list(product(range(5, 14), range(2), [-1, *range(0, 142, 4)]))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(r[0] < 9999 for r in out), out[:1])
    Path("pulsewing-search.json").write_text(json.dumps(out) + "\n")
