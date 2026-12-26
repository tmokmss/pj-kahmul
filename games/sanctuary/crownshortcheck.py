import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from crownfourcheck import encode, keyboard, record
from crownpausecheck import wing
from crownshort import candidate, rows, run

short = candidate(836352)


def test(s):
    return [next(rows(run(v, False, seed=s)))[:15] for v in (wing, record, short)]


if __name__ == "__main__":
    assert short == keyboard(short) == encode(Path("crownshort.txt").read_text())
    a, b = [list(rows(run(v))) for v in (record, short)]
    p = next(i for i, r in enumerate(b) if r[-1].startswith("WaitTicks(900,"))
    diff = next(
        (
            (x[:20], y[:20])
            for x, y in zip(a[p + 28 :], b[p:], strict=True)
            if x[1:20] != y[1:20]
        ),
        None,
    )
    seeds = range(309001, 309065)
    with ThreadPoolExecutor(4) as pool:
        data = dict(zip(seeds, pool.map(test, seeds)))
    print(p, diff, {(r[1], r[7]) for group in data.values() for r in group})
    Path("crownshortcheck.json").write_text(
        json.dumps({"start": p, "first": diff, "seeds": data}) + "\n"
    )
