import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, rows, run
from select_run import compact

keys = encode(Path("press.txt").read_text())


def test(case):
    i, delay, shots, reps = case
    seq = keys[: 2 * i] + encode(
        f"uf{delay} " + ("us u " * shots + "p us q ") * reps + "uf370"
    )
    r = next((r for r in rows(run(seq)) if r[16] == 501), None)
    if not r or r[0] >= 7321 or r[11] != 12:
        return
    d = r[0]
    b = seq[: 2 * (d + 10)] + keys[2 * 7331 : 2 * 7720]
    t = next((r[0] for r in rows(run(b)) if r[1] == 85), None)
    if not t:
        return
    b = b[: 2 * t] + keys[2 * 7584 :]
    z = next(rows(run(b, False)))
    return t, d, case, z[1], z[2], z[7], b


if __name__ == "__main__":
    n, limit, seed = map(int, sys.argv[1:])
    g = random.Random(seed)
    begin = time.monotonic()
    with ThreadPoolExecutor(6) as pool:
        best = 8584
        for j in range(0, n, 36):
            batch = [
                (
                    g.randint(6986, 6998),
                    g.randint(1, 46),
                    g.randint(4, 7),
                    g.randint(12, 18),
                )
                for _ in range(min(36, n - j))
            ]
            ans = sorted(filter(None, pool.map(test, batch)))
            if ans:
                print(j, ans[0][:-1], flush=True)
            for t, d, c, m, v, h, b in ans:
                if m == 91 and v < best:
                    best = v
                    print("best", j, v, c, d, t, h, flush=True)
                    Path(".local/volley" + str(v)).write_text(compact(b))
            if time.monotonic() - begin > limit:
                break
