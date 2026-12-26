import re

from exitcheck import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    new,
    os,
    product,
    rows,
    run,
)


def fire(q):
    swap, t, j = q
    v = bytearray(new)
    for i in range(10828, 10846):
        f = (i < swap and new[2 * i] & 128) or (128 if i in (t, j) else 0)
        v[2 * i] = new[2 * i] & 127 | f
        v[2 * i + 1] = new[2 * i + 1] & 126 | f | int(i in (swap, 10845))
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = fire(q)
    r = next(rows(run(v[: 2 * 11096], False)))
    if not re.search(r"\|322,864,184,\d+,2\b", r[-1]):
        return
    p = next(rows(run(v[: 2 * 11116], False)))
    return [-p[12], q, r[:15], p[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    assert fire((10838, 10841, 10845)) == new
    jobs = [
        q
        for q in product(range(10828, 10840), range(10830, 10841), range(10834, 10845))
        if q[0] < q[1] and q[1] + 4 <= q[2]
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -3 for r in out), out[:1])
    Path("exitfuse.json").write_text(json.dumps(out) + "\n")
