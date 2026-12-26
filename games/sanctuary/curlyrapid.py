import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from curlypulsecheck import new
from keymap import keyboard
from run import rows, run


def rapid(q):
    start, end, pattern = q
    v = bytearray(new[: 2 * start])
    for i in range(start, end):
        d = int(pattern[(i - start) % len(pattern)])
        v += bytes([160 | d, 144 | (new[2 * i + 1] & 3), 0, 0, 0, 8])
    v += new[2 * end :]
    assert keyboard(v) == v
    return v


def test(q):
    v = rapid(q)
    k = len(v) - len(new)
    r = next(rows(run(v[: k + 2 * 16632], False)))
    if r[-1].startswith("WaitTicks(1000,") and r[11] == 12:
        t = r[2] + int(r[-1].split(",")[2].split(")")[0]) - 199
        if t < 4680:
            return [t, q, r[:19]]


if __name__ == "__main__":
    jobs = list(
        product(
            range(16583, 16606, 2),
            [16606, 16612, 16618, 16623],
            ["1", "2", "12", "21", "112", "122", "1112", "1222"],
        )
    )
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("curlyrapid.json").write_text(json.dumps(out) + "\n")
