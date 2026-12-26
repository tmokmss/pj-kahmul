from coverexit import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    os,
    rows,
    run,
)
from exitjoin import shots
from exitshot import cases, shoot


def wait(q):
    k, lead, n = q
    v = shoot(shots[k])
    delay = 2580 - cases[shots[k][0]][2]
    o = len(v) // 2 - 18028
    w = (
        v[: 2 * (11220 + o)]
        + bytes([1, 0, 129, 128]) * n
        + bytes([1, 0]) * (delay - 2 * n)
        + v[2 * (11220 + o) : 2 * (11290 + o)]
        + v[2 * (11290 + o + lead) :]
    )
    assert keyboard(w) == w
    return w


def test(q):
    w = wait(q)
    r = next(rows(run(w, False)))
    return [r[1] != 91, r[2], q, r[:17]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        (k, 3, n) for k, q in enumerate(shots) for n in [0, 1] if cases[q[0]][2] <= 2577
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(jobs), sum(not r[0] for r in out), out[:1])
    Path("exitwait.json").write_text(json.dumps(out) + "\n")
