import json

from highnext import Path, ThreadPoolExecutor, ast, move, re, rows, run
from midlane import a
from select_run import compact


def times(b):
    found = {}
    for r in rows(run(b)):
        if r[1] != 82:
            continue
        for x in (1648, 1792):
            if x not in found and re.search(f"322,{x},[0-9]+,[0-9]+,2", r[-1]):
                found[x] = r[0]
        if len(found) == 2:
            return found[1648], found[1792], -r[7]


def check(c):
    result = times(move(c))
    if result:
        return max(result[:2]), result, c


if __name__ == "__main__":
    cases = [
        z[-1]
        for z in ast.literal_eval(Path(".local/highnext").read_text())
        if z[0] == -2
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(check, cases)))
    print(times(a), len(out), out[:2])
    Path("highcheck.json").write_text(
        json.dumps({"standard": times(a), "best": out[:10], "both": len(out)}) + "\n"
    )
    Path("highcheck.txt").write_text(compact(move(out[0][-1])))
