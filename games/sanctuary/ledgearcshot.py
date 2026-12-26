import os
import re

from ledgefast import fast
from ledgestone import Path, ThreadPoolExecutor, json, keyboard, product, rows, run


def shoot(q):
    lift, turn, fire, mask = q
    v = bytearray(fast[: 2 * 8915])
    for k in range(8915, 8952):
        x = (
            1
            + 64 * (k not in (lift - 1, turn))
            + 4 * (lift <= k < turn and k not in (fire, fire + 4))
            + 128 * ((k < lift) or k in (fire, fire + 4))
        )
        y = (x & 192) + 2 * (k == fire - 1) + (k == fire + 5)
        if (mask & 1 and k == lift - 1) or (mask & 2 and k == turn):
            v[-2] |= 32
            v[-1] |= 16
            v += bytes([0, 8])
        else:
            v += bytes([x, y])
    v += fast[2 * 8952 :]
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = shoot(q)
    a = list(rows(run(v[: 2 * 9206]).split("@ 8955 ", 1)[1]))
    p = next((r for r in a if re.search(r"\|322,1648,56,\d+,2\b", r[-1])), None)
    if p:
        return [p[2], q, p[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    assert shoot((8923, 8940, 8940, 0)) == fast
    jobs = [
        q
        for q in product(
            range(8918, 8929), range(8935, 8945), range(8935, 8943), range(4)
        )
        if (not q[-1] & 2 or q[1] not in (q[2] - 1, q[2], q[2] + 4))
        and abs(q[1] - q[2]) <= 3
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:3])
    Path("ledgearcshot.json").write_text(json.dumps(out) + "\n")
