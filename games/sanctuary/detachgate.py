import itertools
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from detach import encode, keyboard, off, on, rope, rows, run
from detachfall import advance, fly
from select_run import compact

v = rope(1163, 5, 1)
w = v[:3578] + keyboard(encode("rji")) + off + encode("r") + keyboard(encode("ri")) + on
for n in (50, 50, 10, 48, 50, 50):
    r, w = advance(w)
    print(r[:11])
    w = fly(w, n)
    if len(w) // 2 >= 3426:
        break
w = w[:6852]
assert w == keyboard(w)


def check(s):
    a = list(rows(run(w, seed=s)))
    r = a[-1]
    return [
        r[:11],
        r[-1][:20],
        sum(
            1
            for p, q in itertools.pairwise(a)
            if q[1] == p[1] == 81 and q[3] - p[3] > 1535
        ),
    ]


if __name__ == "__main__":
    print(check(12345))
    Path("detachgate.txt").write_text(compact(w))
    with ThreadPoolExecutor(5) as pool:
        samples = {
            s: x
            for s, x in zip(
                range(234001, 234065), pool.map(check, range(234001, 234065))
            )
        }
    print(sum(a[0][3] >= 614400 and a[0][7] >= 40 for a in samples.values()))
    Path("detachgate.json").write_text(
        json.dumps({"fixed": check(12345), "seeds": samples}) + "\n"
    )
