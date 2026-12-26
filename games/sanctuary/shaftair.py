import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from shaftcatch import catch, encode, keyboard, rows, run


def fall(q):
    n, shot, boost, length = q
    v = bytearray(catch((762, 768, 776, n))[: 2 * 790])
    for i in range(790, 826):
        k = "r" if i < boost + length else "l"
        if boost <= i < boost + length:
            k += "jo"
        if i == shot:
            k += "sb"
        v += encode(k)
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    e = next(rows(run(fall(q), False)))
    return [-e[12], -e[13], -e[4], q, e[:15]]


if __name__ == "__main__":
    jobs = list(
        product(range(2, 5), range(790, 802), range(790, 804), [1, 3, 6, 9, 12])
    )
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(
        len(out),
        sum(r[0] == -2 for r in out),
        sum(r[0] == -2 and r[2] <= -480 * 512 for r in out),
        out[:1],
    )
    Path("shaftair-search.json").write_text(
        json.dumps([r for r in out if r[0] == -2] or out[:1]) + "\n"
    )
