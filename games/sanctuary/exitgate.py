import re

from coverexit import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    new,
    os,
    reset,
    rows,
    run,
)
from exitmesa import dive

cases = json.loads(Path("exitmesa.json").read_text())


def route(k):
    _, _, _, q, p, _ = cases[k]
    i = p[0]
    v = dive(q)[: 2 * i] + new[2 * 11105 :]
    if v[2 * i - 2] & 64:
        v = reset(v, i - 1, 0)
    assert keyboard(v) == v
    return v


def trial(k):
    v = route(k)
    a = list(rows(run(v)))
    off = (len(v) - len(new)) // 2
    gate = next(
        (p[2] for p in a[11100:11220] if re.search(r"\|322,672,200,\d+,2\b", p[-1])),
        None,
    )
    if not gate:
        return
    return [
        gate,
        k,
        [a[i + off][:15] for i in (11250, 11380, 11649, 11730) if i + off < len(a)],
        a[-1][:17],
    ]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(trial, range(len(cases)))))
    print(len(out), out[:1])
    Path("exitgate.json").write_text(json.dumps(out) + "\n")
