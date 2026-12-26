import json
from pathlib import Path
from tempfile import TemporaryDirectory

from breachloot import best
from run import rows, run
from xpfield import trace

if __name__ == "__main__":
    v = best[: 2 * 9411]
    a = list(rows(run(v)))
    with TemporaryDirectory(dir=".local") as tmp:
        events = trace(Path(tmp).resolve(), v)
    xp = {}
    for i, n, k, x, y, amount, act, c in events:
        if k != 1 or not (9280 <= i <= 9411 and 980 * 512 < x < 1200 * 512):
            continue
        r = a[i]
        xp.setdefault(n, []).append([i, amount, x, y, r[3], r[4]])
    for n, items in xp.items():
        c = min(items, key=lambda t: max(abs(t[2] - t[4]), abs(t[3] - t[5])))
        print(
            n,
            items[0][0],
            items[-1][0],
            c[:2],
            [(c[j] - c[j + 2]) / 512 for j in (2, 3)],
        )
    Path("breachfield.json").write_text(json.dumps(xp) + "\n")
