import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from curlyfall import burst, fall, fast, keyboard, rows, run


def pulse(q):
    v = fall(1646, 0)
    for d in q:
        v += bytes([2, 0]) * d + burst(0)
    return v + bytes([2, 0]) * (52 - sum(q) - 3 * len(q)) + fast[3850:]


def route(q, left):
    v = bytearray(pulse(q))
    if left:
        v[len(v) - len(fast) + 4276] ^= 3
    assert keyboard(v) == v
    return bytes(v)


def test(job):
    q, left = job
    v = route(q, left)
    k = len(v) - len(fast) + 4472
    r = next(rows(run(v[:k], False)))
    if r[1] == 81:
        return [q, left, r[:11], next(rows(run(v, False)))[:16]]


if __name__ == "__main__":
    jobs = []
    for n in range(4, 10):
        for d in range(1, 10):
            for end in range(11):
                t = 52 - 3 * n - d * (n - 1) - end
                if 0 <= t <= 12:
                    jobs.append([d] * (n - 1) + [t])
    with ThreadPoolExecutor(5) as pool:
        out = list(
            filter(None, pool.map(test, [(q, left) for q in jobs for left in (0, 1)]))
        )
    print(2 * len(jobs), len(out), sum(r[3][1] == 91 for r in out), out[:1])
    Path("curlypulse-search.json").write_text(json.dumps(out) + "\n")
