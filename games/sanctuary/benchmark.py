import json
from concurrent.futures import ThreadPoolExecutor

from adaptive import approach, cross, live, pilot, unpack
from run import Path, encode

prefix = approach() + " rf31"
fixed = encode(Path("sanctuary.txt").read_text())[: (len(encode(prefix)) + 2200 * 2)]
assert fixed.startswith(encode(prefix))
commands = unpack(fixed[len(encode(prefix)) :])
assert encode(" ".join(commands)) == fixed[len(encode(prefix)) :]


def result(r):
    return [r[1], r[2], r[7], r[0]]


def trial(seed):
    _, baseline = live(
        prefix, lambda r, a: commands[len(a)] if r[1] == 81 else None, 2200, seed
    )
    _, flight = live(prefix, lambda r, a: cross(r, a, 13, 10, 0), 2200, seed)
    _, aimed = live(prefix, pilot, 2200, seed)
    return [seed, result(baseline), result(flight), result(aimed)]


if __name__ == "__main__":
    with ThreadPoolExecutor(5) as pool:
        cases = list(pool.map(trial, range(42100, 42164)))
    for i in (1, 2, 3):
        print(
            i,
            sum(row[i][0] == 82 for row in cases),
            sum(row[i][2] == 0 for row in cases),
        )
    print("aim changes", sum(row[2] != row[3] for row in cases))
    Path("benchmark.json").write_text(
        "[\n" + ",\n".join(map(json.dumps, cases)) + "\n]\n"
    )
