import json
from collections import Counter
from pathlib import Path

import run
from orbithits import observation_engine
from presscycle import change
from presspaircheck import pair

if __name__ == "__main__":
    result = []
    with observation_engine() as observer:
        original = run.exe
        for q in ([], pair[:1], pair[1:], pair, pair + [(10717, 136)]):
            z = change(q)[:21970]
            expected = run.run(z)
            try:
                run.exe = observer
                log = run.run(z)
            finally:
                run.exe = original
            assert (
                "".join(l for l in log.splitlines(True) if not l.startswith("HIT "))
                == expected
            )
            hits = [
                list(map(int, l.split()[1:]))
                for l in log.splitlines()
                if l.startswith("HIT ") and 3332 <= int(l.split()[1]) <= 3465
            ]
            totals = Counter()
            for t, part, kind, damage in hits:
                totals[kind] += damage
            result.append([q, totals, hits])
            print(q, totals)
    Path("presschainhits.json").write_text(json.dumps(result) + "\n")
