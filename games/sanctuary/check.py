import hashlib
import time
from pathlib import Path

from run import encode, rows, run

s = encode(Path("sanctuary.txt").read_text())[: 4888 * 2]
for i in range(3):
    t = time.monotonic()
    a = list(rows(run(s)))
    if i == 0:
        ref = a
    print(
        i,
        len(a),
        hashlib.sha256(str(a).encode()).hexdigest(),
        round(time.monotonic() - t, 4),
    )
    assert ref == a, next((x, y) for x, y in zip(ref, a) if x != y)
