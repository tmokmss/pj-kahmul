from collections import Counter

import firstaim
import firstfinish
from elbowshelfcheck import chosen, encode, keyboard
from firstfinish import (
    Path,
    ThreadPoolExecutor,
    aim,
    change,
    equip,
    finish,
    firstswarm,
    json,
    product,
    rows,
    run,
)


def test(c):
    t, a, z = c
    first = change((12900, t, 42))
    for i in range(a, a + 2):
        first[2 * i] = first[2 * i] & 243 | 8
    for i in range(z, z + 4):
        first[2 * i] = first[2 * i] & 115 | 4
        first[2 * i + 1] &= 127
        if (i - z) % 2 == 0:
            first[2 * i] |= 128
            first[2 * i + 1] |= 128
    assert keyboard(first) == first
    return [c, next(rows(run(first + bytes(100), False)))[:10]]


def compare(s):
    return [next(rows(run(v, False, seed=s)))[:10] for v in (chosen, current)]


if __name__ == "__main__":
    firstswarm.bases = {12900: equip(12900)}
    firstaim.versions = {42: change((12900, 13000, 42))}
    firstfinish.versions = {0: aim((42, 13864, 2, 8))}
    current = encode(Path("firstfinish.txt").read_text())
    assert current == keyboard(current) == finish((0, 14250, 4))[: len(current)]
    with ThreadPoolExecutor(6) as pool:
        timing = list(
            pool.map(
                test,
                product(range(12998, 13003), range(13862, 13867), range(14248, 14253)),
            )
        )
        seeds = dict(
            zip(range(246001, 246065), pool.map(compare, range(246001, 246065)))
        )
    print(
        Counter(r[2] for c, r in timing if r[1] == 91),
        Counter((a[1], b[1]) for a, b in seeds.values()),
    )
    Path("firstfinishcheck.json").write_text(
        json.dumps({"timing": timing, "seeds": seeds}) + "\n"
    )
