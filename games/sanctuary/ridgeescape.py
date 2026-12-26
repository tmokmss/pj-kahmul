import itertools

from ridgecovercheck import best
from ridgepresscheck import (
    Path,
    ThreadPoolExecutor,
    compact,
    encode,
    json,
    keyboard,
    prepare,
    rows,
    run,
)


def escape(s, move):
    d, inputs = prepare(s)
    if inputs is None:
        return d
    w = inputs[2] + keyboard(encode("uf460"))
    a = list(rows(run(w, seed=s)))
    start = next((r for r in a if r[16] == 101 and r[1] == 82), None)
    if not start:
        return d
    end = next((r for r in a if r[0] > start[0] and r[15] == 0), None)
    if not end:
        return d + [start[:19]]
    v = w[: 2 * (end[0] + 1)] + best[2 * 10954 :]
    v = move(v, end[0] + 1)
    assert keyboard(v) == v
    b = list(rows(run(v, seed=s)))
    assert b[end[0]] == end
    if s == 317048 and __name__ == "__main__":
        Path("ridgeescape.txt").write_text(compact(v))
    return d + [
        start[:19],
        end[:19],
        [[r[1], r[2], r[7]] for p, r in itertools.pairwise(b) if r[1] != p[1]],
        b[-1][:19],
    ]


if __name__ == "__main__":

    def baseline(s):
        return escape(s, lambda v, k: v)

    print(baseline(317048)[-2:], flush=True)
    with ThreadPoolExecutor(4) as pool:
        data = list(pool.map(baseline, range(318001, 318065)))
    print(sum(len(r) >= 5 for r in data), [r[-2] for r in data if len(r) == 8])
    Path("ridgeescape.json").write_text(json.dumps(data) + "\n")
