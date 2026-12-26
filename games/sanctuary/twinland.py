from detach import off, on
from trimlimit import v
from twindive import encode, keyboard
from twinfinishfire import (
    Path,
    ThreadPoolExecutor,
    finish,
    json,
    product,
    rows,
    run,
)

opts = [
    r[2]
    for r in json.loads(Path("twinfinishfire-search.json").read_text())
    if r[0] <= 968
]


def land(c):
    k, i, j, n = c
    a = finish(opts[k])
    b = (
        a[: 2 * i]
        + keyboard(bytes([a[2 * i] | 32, a[2 * i + 1]]))
        + off
        + keyboard(encode("l li"))
        + on
    )
    for h in range(i + 3, 9247):
        u = h >= j and h != j + n
        b += keyboard(bytes([(a[2 * h] & 128) | 1 | (64 if u else 0), 0]))
    return b


def test(c):
    b = land(c)
    r = next(rows(run(b, False)))
    if "901," not in r[-1] or r[7] != 39:
        return
    a = list(rows(run(b).split("@ 9430 ", 1)[1]))
    q = next((x for x in a if x[-1].startswith("Running(901,")), None)
    if not q:
        return
    p = next(rows(run(b[: q[0] * 2] + v[9248 * 2 :], False)))
    return [-p[1], p[2], c, q[:15], p[:15]]


if __name__ == "__main__":
    jobs = list(product([0, 1, 8], range(9221, 9227), range(9231, 9243), range(1, 6)))
    with ThreadPoolExecutor(7) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("twinland-search.json").write_text(json.dumps(out) + "\n")
