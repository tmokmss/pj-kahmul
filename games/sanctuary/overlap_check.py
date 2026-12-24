import json
from concurrent.futures import ThreadPoolExecutor

from overlap import Path, route, rows, run, src

case = (4, 2, 46, 5544, "lf", 37)


def test(seed):
    a = route(case)[: 2 * 5717]
    trace = list(rows(run(a, seed=seed)))
    both = next(
        (
            r[:10]
            for r in trace
            if "|322,864,184,968,2" in r[-1] and "|322,672,200,968,2" in r[-1]
        ),
        None,
    )
    return seed, both, trace[-1][:15]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = list(pool.map(test, [12345, *range(99130, 99146)]))
    print(out[0], sum(bool(r[1]) for r in out))
    print(
        next(
            r[:15]
            for r in rows(run(src))
            if r[1] == 82 and r[-1].startswith("Running(901, 0)")
        )
    )
    Path("overlap-check.json").write_text(json.dumps(out) + "\n")
