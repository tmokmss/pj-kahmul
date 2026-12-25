import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from bypassledge import test

if __name__ == "__main__":
    cases = [
        (i, j, 0, l, t - i - j - l)
        for i, j, l, t in product(
            range(1097, 1106), range(1, 4), range(18, 31), range(1136, 1154)
        )
        if 1 <= t - i - j - l <= 23
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:2])
    Path(".local/bypassfine").write_text(json.dumps(out))
