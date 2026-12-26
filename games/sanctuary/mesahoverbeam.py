import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from mesahoveraim import src, test

if __name__ == "__main__":
    shots = [
        i
        for i in range(11494, 11568)
        if src[2 * i] & 128 and src[2 * i] & 12 and not src[2 * i] & 64
    ]
    beam = [(11498, 11518, 11541, 11559)]
    seen = set()
    out = []
    with ThreadPoolExecutor(4) as pool:
        for _ in range(6):
            jobs = sorted(
                {tuple(sorted(set(c) ^ {i})) for c in beam for i in shots} - seen
            )
            seen.update(jobs)
            a = sorted(filter(None, pool.map(test, [(q, 0) for q in jobs])))
            if not a:
                break
            out.extend(a)
            print(len(jobs), a[:1], flush=True)
            if not a[0][0]:
                break
            beam = [t[1][0] for t in a[:12]]
    Path("mesahoverbeam.json").write_text(json.dumps(sorted(out)) + "\n")
