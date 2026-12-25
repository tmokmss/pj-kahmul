import json
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from inputspace import base
from keymap import keyboard
from run import encode, rows, run
from select_run import compact


def probe(mask):
    key = keyboard(mask.to_bytes(2, "little"))
    a = list(rows(run(prefix + key + keyboard(encode("s .12")))))
    return key, tuple(a[614]), tuple(a[-1])


if __name__ == "__main__":
    prefix = keyboard(base[:1226])
    masks = [(i & 1023) | ((i & 1024) << 1) | ((i & 2048) << 2) for i in range(4096)]
    groups = defaultdict(list)
    seen = set()
    with ThreadPoolExecutor(6) as pool:
        for k, r, e in pool.map(probe, masks):
            seen.add(k)
            groups[r].append((k, e))
    assert len(seen) == 4096
    diff = sum(len({e for _, e in options}) > 1 for options in groups.values())
    capsule = sum(
        len({"|253,272,400," in e[-1] for _, e in options}) > 1
        for options in groups.values()
    )
    x, y = probe(2), probe(8194)
    assert (
        x[1] == y[1] and "|253,272,400," in x[2][-1] and "|253,272,400," not in y[2][-1]
    )
    results = {
        "masks": len(seen),
        "states": len(groups),
        "different": diff,
        "capsule": capsule,
        "same": x[1],
        "branches": [[compact(z[0]).strip(), z[2]] for z in [x, y]],
    }
    print(len(seen), len(groups), diff, capsule)
    Path("keyspace.json").write_text(json.dumps(results, indent=2) + "\n")
