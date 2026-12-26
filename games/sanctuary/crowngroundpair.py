import json
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownalignseed import best
from run import rows, run


def groundpair(q):
    fire, gap, lead = q
    v = bytearray(best)
    for i in range(min(9348, fire - lead), 9361):
        f = 128 * (i in (fire, fire + gap))
        v[2 * i] = (v[2 * i] & 115) | f
        v[2 * i + 1] = (v[2 * i + 1] & 124) | f | (i == fire - lead)
    return bytes(v)


def test(q):
    v = groundpair(q)
    r = next(rows(run(v[:18790], False)))
    m = re.search(r"\|322,864,184,(\d+),(\d+)", r[-1])
    if not m:
        return
    hp = int(m[1])
    if hp == 1000:
        return
    tick = (
        next(
            (
                s[2]
                for s in rows(run(v[:18790]).split("@ 9340 ", 1)[1])
                if re.search(r"\|322,864,184,\d+,2\b", s[-1])
            ),
            9999,
        )
        if hp <= 968
        else 9999
    )
    return [tick, hp, q, r[:15]]


if __name__ == "__main__":
    assert groundpair((9352, 4, 4)) == best
    jobs = list(product(range(9329, 9353), range(4, 9), range(1, 6)))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("crowngroundpair.json").write_text(json.dumps(out) + "\n")
