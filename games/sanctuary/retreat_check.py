import json
from concurrent.futures import ThreadPoolExecutor

from pulse import Path, compact, encode, keys, rows, run

early = encode(Path(".local/pulse").read_text())


def replay(n):
    data = early[: 2 * (6221 - n)] + keys[2 * 6221 :]
    r = next(rows(run(data, False)))
    if r[1] == 91:
        Path(".local/retreat" + str(n)).write_text(compact(data))
    return n, r[:10]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        results = list(pool.map(replay, range(47)))
    print(max(results, key=lambda v: v[1][1]), sum(z[1] == 91 for n, z in results))
    Path("retreat-check.json").write_text(json.dumps(results) + "\n")
