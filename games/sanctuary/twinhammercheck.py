from collections import Counter

from hammerstart import base
from keymap import keyboard
from trimlimit import v
from twinhammer import Path, ThreadPoolExecutor, json, modify, opts, product, rows, run


def compare(seed):
    return [next(rows(run(b, False, seed=seed)))[:10] for b in (v, base)]


def test(c):
    t, f, g = c
    b = bytearray(base)
    for i in range(9189, 9208):
        for j in (2 * i, 2 * i + 1):
            b[j] = b[j] & 127 | (128 if i in (t, f, g, 9207) else 0)
    assert keyboard(b) == b
    return [c, next(rows(run(b, False)))[:10]]


if __name__ == "__main__":
    assert base == modify((15, -1, 0))
    print(opts[15])
    winners = [
        c
        for hp, _, c, _ in json.loads(Path("twinhammer-search.json").read_text())
        if hp == 0
    ]
    with ThreadPoolExecutor(5) as pool:
        timing = list(
            pool.map(
                test, product(range(9189, 9194), range(9195, 9200), range(9203, 9208))
            )
        )
        seeds = dict(
            zip(range(253001, 253065), pool.map(compare, range(253001, 253065)))
        )
    end = [[c, next(rows(run(modify(c), False)))[:10]] for c in winners]
    print(
        Counter(r[2] for c, r in timing if r[1] == 91),
        Counter((p[1], q[1]) for p, q in seeds.values()),
        end,
    )
    Path("twinhammercheck.json").write_text(
        json.dumps({"timing": timing, "seeds": seeds, "winners": end}) + "\n"
    )
