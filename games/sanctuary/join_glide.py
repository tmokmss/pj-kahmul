import ast
import hashlib
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from data import root
from glide import src
from lower import encode, rows, run
from run import exe
from select_run import compact


def replay(case):
    (t, _hp, i, s), delay = case
    b = src[: 2 * i] + encode(s + " lf180")
    a = b[: 2 * (t + delay)] + src[2 * 5217 :]
    r = next(rows(run(a, False)))
    return r[1], r[2], r[7], t, delay, a


if __name__ == "__main__":
    top = ast.literal_eval(Path(".local/glide").read_text())
    digest = hashlib.sha256(
        src
        + repr(top).encode()
        + Path(__file__).read_bytes()
        + (root.parents[1] / "user/Profile.dat").read_bytes()
        + exe.read_bytes()
    ).hexdigest()
    checkpoint = Path(".local", "join-" + digest + ".json")
    state = (
        json.loads(checkpoint.read_text())
        if checkpoint.exists()
        else {"results": [], "best": None}
    )
    results = state["results"]
    print("resume", len(results), flush=True)
    with ThreadPoolExecutor(6) as pool:
        for p in top[len(results) // 79 :]:
            for r in pool.map(replay, [(p, d) for d in range(55, 134)]):
                results.append(r[:5])
                if (
                    r[0] == 91
                    and r[2]
                    and r[1] < 8034
                    and (state["best"] is None or r[1] < state["best"][0])
                ):
                    state["best"] = [r[1], compact(r[-1])]
            temp = checkpoint.with_suffix(".tmp")
            temp.write_text(json.dumps(state))
            temp.replace(checkpoint)
            print("saved", len(results), flush=True)
    wins = sorted(tuple(r) for r in results if r[0] == 91 and r[2] and r[1] < 8034)
    print(len(results), len(wins))
    if wins:
        print(wins[0])
        Path(".local/glide-win").write_text(state["best"][1])
