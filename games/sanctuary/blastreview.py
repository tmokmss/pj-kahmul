import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from blastcause import fast
from run import rows, run


def test(d):
    v = fast[: 2 * (10392 - d)] + fast[20784:] + bytes(500)
    a = list(rows(run(v)))
    final = next((r[0] for r in a if r[16] == 421 and r[1] == 87), None)
    return d, final, a[-1][:8]


if __name__ == "__main__":
    with ThreadPoolExecutor(5) as pool:
        waits = list(pool.map(test, range(181)))
    print(
        Counter(x[1] for x in waits), Counter(x[2][2] for x in waits if x[2][1] == 91)
    )
    chest = []
    for v in [fast, fast[:11380] + fast[11584:]]:
        a = list(rows(run(v)))
        r = next(x for x in a[5800:] if x[11] == 10)
        chest.append([r[:17], a[-1][:17]])
    print(chest)
    Path("blastreview.json").write_text(
        json.dumps({"waits": waits, "chest": chest}) + "\n"
    )
