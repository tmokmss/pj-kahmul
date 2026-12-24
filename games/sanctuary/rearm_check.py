import itertools
import json
from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, rows, run

keys = encode(Path("rearm.txt").read_text())


def trial(case):
    seed, delay, jump, aim = case
    b = bytearray(keys)
    if delay:
        b[2 * 11654 + 1] &= ~2
        b[2 * (11654 + delay) + 1] |= 2
    if jump:
        for j in range(min(0, jump), max(0, jump)):
            b[2 * (11878 + j)] ^= 65
    if aim:
        for j in range(min(0, aim), max(0, aim)):
            b[2 * (11884 + j)] ^= 64
    z = next(rows(run(b + bytes(200), False, seed=seed)))
    return seed, delay, jump, aim, z[1], z[2], z[7]


if __name__ == "__main__":
    cases = [(12345, *case) for case in itertools.product(range(-2, 3), repeat=3)]
    cases += [(s, 0, 0, 0) for s in range(125001, 125129)]
    with ThreadPoolExecutor(6) as pool:
        data = list(pool.map(trial, cases))
    for batch in (data[:125], data[125:]):
        print({m: sum(r[4] == m for r in batch) for m in {r[4] for r in batch}})
    print(min(r[5] for r in data if r[4] == 91))
    Path("rearm-check.json").write_text(json.dumps(data) + "\n")
