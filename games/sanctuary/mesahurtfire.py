import json
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from mesahurtjet import hurt
from run import rows, run

pts = {}
for _, p, r in json.loads(Path("mesahurtjet.json").read_text()):
    if r[3] < 1125 * 512 and r[4] < 194 * 512 and r[7] == 41:
        pts.setdefault(tuple(r[3:10]), p)


def fire(q):
    p, i, gap, lead = q
    z = bytearray(hurt(p))
    for k in range(i - lead, 9363):
        f = 128 * (k in (i, i + gap))
        z[2 * k] = (z[2 * k] & 115) | f
        z[2 * k + 1] = (z[2 * k + 1] & 124) | f | (k == i - lead)
    return bytes(z)


def test(q):
    v = fire(q)
    r = next(rows(run(v[:18780], False)))
    if not re.search(r"\|322,864,184,\d+,2\b", r[-1]):
        return
    a = list(rows(run(v[: 2 * 9490]).split("@ 9360 ", 1)[1]))
    t = next(s for s in a if re.search(r"\|322,864,184,\d+,2\b", s[-1]))
    b = next((s for s in a if re.search(r"\|322,672,200,\d+,2\b", s[-1])), None)
    return [t[2], b[2] if b else 9999, q, t[:15], a[-1][:15]]


if __name__ == "__main__":
    jobs = list(product(pts.values(), range(9339, 9354), [4, 5, 6], [1, 3]))
    print(len(pts), len(jobs), flush=True)
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(out), out[:1])
    Path("mesahurtfire.json").write_text(json.dumps(out) + "\n")
