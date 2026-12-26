import run
from orbithits import observation_engine
from pressfloat import Path, floating, json, product

if __name__ == "__main__":
    result = []
    with observation_engine() as observer:
        old = run.exe
        for x, n in product((13020, 13022), (1, 2, 3)):
            keys = floating((0, 13010, x, n))[: 2 * 13060]
            expected = run.run(keys)
            run.exe = observer
            try:
                raw = run.run(keys)
            finally:
                run.exe = old
            assert (
                "".join(
                    line for line in raw.splitlines(True) if not line.startswith("HIT ")
                )
                == expected
            )
            hits = [
                list(map(int, line.split()[1:]))
                for line in raw.splitlines()
                if line.startswith("HIT ") and 3373 <= int(line.split()[1]) <= 3388
            ]
            result.append([x, n, hits])
    Path("pressglidehits.json").write_text(json.dumps(result) + "\n")
