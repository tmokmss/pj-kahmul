from collections import Counter

from orbithits import Path, json, observation_engine, run
from pressreverse import reverse

if __name__ == "__main__":
    result = {}
    with observation_engine() as observer:
        for c in ([], [9912], [9918], [9912, 9918], [9942]):
            keys = reverse(c)
            expected = run.run(keys)
            original = run.exe
            try:
                run.exe = observer
                log = run.run(keys)
            finally:
                run.exe = original
            assert (
                "".join(l for l in log.splitlines(True) if not l.startswith("HIT "))
                == expected
            )
            hits = [
                list(map(int, l.split()[1:]))
                for l in log.splitlines()
                if l.startswith("HIT ")
            ]
            totals = Counter()
            for t, part, kind, damage in hits:
                if 3543 <= t <= 3586:
                    totals[kind] += damage
            result[str(c)] = [totals, hits]
            print(c, totals)
    Path("pressreversedamage.json").write_text(json.dumps(result) + "\n")
