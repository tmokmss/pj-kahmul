import json
from collections import Counter

import run
from orbithits import observation_engine
from pressbute import bute
from presscrossfire import Path, crossfire, keyboard, record, winner


def aim(b):
    v = bytearray(winner)
    j = 2 * 12993
    assert v[j : j + 2] == bytes([168, 146])
    v[j : j + 2] = bytes([32 + b, 18 + (b & 128)])
    assert keyboard(v) == v
    return v


if __name__ == "__main__":
    results = []
    with observation_engine() as observer:
        old = run.exe
        for v in [
            record,
            winner,
            aim(132),
            aim(0),
            crossfire(13009),
            bute((13055, 13076, 1)),
        ]:
            prefix = v[: 2 * 13080]
            expected = run.run(prefix)
            try:
                run.exe = observer
                raw = run.run(prefix)
            finally:
                run.exe = old
            assert (
                "".join(l for l in raw.splitlines(True) if not l.startswith("HIT "))
                == expected
            )
            hits = [
                list(map(int, l.split()[1:]))
                for l in raw.splitlines()
                if l.startswith("HIT ") and 3340 <= int(l.split()[1]) <= 3391
            ]
            counts = Counter()
            for t, part, k, d in hits:
                counts[k] += d
            a = list(run.rows(expected))
            result = [
                counts,
                next((r[2] for r in a[13000:] if r[16] == 501), None),
                next(r[:17] for r in a if r[2] == 3390),
                hits,
            ]
            print(result[:3])
            results.append(result)
    Path("presscrosshits.json").write_text(json.dumps(results) + "\n")
