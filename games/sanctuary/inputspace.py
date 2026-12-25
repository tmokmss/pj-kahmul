import json
import struct
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from adaptive import pack, unpack
from run import encode, rows, run
from select_run import compact
from verify import inspect

base = encode(Path("rockrise.txt").read_text())


def forks(seed):
    groups = defaultdict(list)
    ends = set()
    old = set()

    def branch(mask):
        raw = struct.pack("<H", mask)
        a = list(rows(run(base[:1226] + raw + encode("s .12"), seed=seed)))
        return mask, tuple(a[614]), tuple(a[-1])

    masks = [i & 15 | (i & 240) << 2 | (i & 256) << 5 for i in range(512)]
    with ThreadPoolExecutor(6) as pool:
        for mask, start, end in pool.map(branch, masks):
            groups[start].append((mask, end))
            ends.add(end)
            if mask < 8192:
                old.add(end)
    divergent = [v for v in groups.values() if len({e for _, e in v}) > 1]
    pair = next(v for v in groups.values() if any(m == 2 for m, _ in v))
    witness = [
        (compact(struct.pack("<H", m)).strip(), e) for m, e in pair if m in [2, 8194]
    ]
    assert len(witness) == 2 and witness[0][1] != witness[1][1]
    return {
        "seed": seed,
        "first": len(groups),
        "divergent": len(divergent),
        "ends": len(ends),
        "legacy": len(old),
        "witness": witness,
    }


if __name__ == "__main__":
    raw = struct.pack("<65536H", *range(65536))
    assert encode(compact(raw)) == encode(pack(unpack(raw))) == raw
    runs = []
    for v in [
        base,
        bytes(x | 16 if i % 2 else x for i, x in enumerate(base[:282])) + base[430:],
    ]:
        for i in range(3):
            entry = inspect(run(v), v)
            if i:
                assert entry == runs[-1]
            else:
                runs.append(entry)
    print([(r["ticks"], r["updates"]) for r in runs])
    tests = [forks(seed) for seed in [12345, 218001, 218002]]
    for test in tests:
        print({k: v for k, v in test.items() if k != "witness"})
    Path("inputspace.json").write_text(
        json.dumps({"forks": tests, "intro": runs}, indent=2) + "\n"
    )
