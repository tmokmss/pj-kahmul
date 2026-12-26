import json
from pathlib import Path
from tempfile import TemporaryDirectory

from run import encode, rows, run
from xpfield import trace

v = encode(Path("ledgefast.txt").read_text())[: 2 * 11130]
if __name__ == "__main__":
    a = list(rows(run(v)))
    with TemporaryDirectory() as tmp:
        events = trace(Path(tmp), v)
    drops = {}
    history = []
    for i, n, k, x, y, e, action, c in events:
        if k != 1 or i < 8303:
            continue
        if n not in drops or drops[n][1] != i - 1:
            drops[n] = [i, i, n, x // 512, y // 512, e, 9999]
            history.append(drops[n])
        d = drops[n]
        d[1] = i
        dist = max(abs(a[i][3] - x), abs(a[i][4] - y)) // 512
        if dist < d[6]:
            d[6:] = [dist, i, x // 512, y // 512]
    print(history)
    Path("shelfxp.json").write_text(json.dumps(history) + "\n")
