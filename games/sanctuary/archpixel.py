import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from archdash import dash
from archfinish import finish, shots
from select_run import compact


def coast(q):
    n, shot = q[0]
    z = bytearray(dash((n, 8, 9403 - n), shot))
    z[2 * (9416 - n)] &= 254
    return shots(z, q)


def test(q):
    return finish(coast(q), q)


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    moves = {}
    for t, shot, _ in json.loads(Path("archrange-search.json").read_text()):
        if t <= 2666:
            moves.setdefault((t, shot[0]), (min(7, 2670 - t), shot))
    jobs = list(product(moves.values(), range(9751, 9757), range(9770, 9777)))
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    Path("archpixel-search.json").write_text(json.dumps(out) + "\n")
    print(len(jobs), len(out), sum(x[0] == -91 for x in out), out[:1])
    if out and out[0][0] == -91:
        Path("archpixel.txt").write_text(compact(coast(out[0][2])))
