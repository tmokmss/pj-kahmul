from pulseface import encode
from pulselast import Path, ThreadPoolExecutor, compact, json, keyboard, last, rows, run

base = last((-1, -1, 14899, 129)) + keyboard(encode("f20"))


def ending(q):
    i, d = q
    v = bytearray(base)
    v[2 * i] = (v[2 * i] & 112) | d
    v[2 * i + 1] = (v[2 * i + 1] & 127) | (d & 128)
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = ending(q)
    r = next(rows(run(v, False)))
    if r[1] == 91:
        return [r[2], q, r[:17]]


if __name__ == "__main__":
    jobs = [
        (i, d)
        for i in range(15545, 15648)
        if base[2 * i] & 128
        for d in [0, 128, 129, 130, 132, 136]
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(out), out[:1])
    Path("pulseend-search.json").write_text(json.dumps(out) + "\n")
    z = ending(out[0][1]) if out and out[0][0] < 5837 else base
    end = next(r[0] for r in rows(run(z)) if r[1] == 91)
    Path("pulsefinish.txt").write_text(compact(z[: 2 * end]))
