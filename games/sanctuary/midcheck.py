import ast
import json

from midlane import a
from midpass import Path, ThreadPoolExecutor, route, rows, run
from select_run import compact


def crossing(b, seed=12345):
    for r in rows(run(b, seed=seed)):
        if r[1] == 82 and r[3] < 672 * 512:
            return [r[0], r[2], r[4] // 512, r[7], "322,672,200,1000,1" in r[-1]]


def check(c):
    return crossing(route(c)), c


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        results = sorted(
            pool.map(
                check,
                [z[-1] for z in ast.literal_eval(Path(".local/midpass").read_text())],
            )
        )
    best = results[0]
    b = route(best[1])
    print(crossing(a), best, len(results), sum(z[0][4] for z in results))
    Path("midcheck.json").write_text(
        json.dumps({"standard": crossing(a), "middle": results}) + "\n"
    )
    Path("midcheck.txt").write_text(compact(b))
