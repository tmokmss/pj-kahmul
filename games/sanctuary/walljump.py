from wallendcheck import Path, ThreadPoolExecutor, json, keyboard, new, rows, run
from wallswap import times


def jump(q):
    a, b = q
    v = bytearray(new)
    for i in times:
        if i >= 12751:
            break
        for k in [2 * i, 2 * i + 1]:
            v[k] = v[k] & 191 | 64 * (a <= i < b)
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = jump(q)
    r = next(rows(run(v[: 2 * 13068], False)))
    if r[7] < 22:
        return
    return [r[15], q, r[:17]]


if __name__ == "__main__":
    jobs = [(a, b) for a in times if a <= 12747 for b in times if a < b <= 12751]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("walljump.json").write_text(json.dumps(out) + "\n")
