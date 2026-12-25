import json
import os
from collections import Counter
from pathlib import Path

from blastalign import align
from blastmargin import best
from phasebullet import bullet_engine
from run import encode

fast = encode(Path("blastshot.txt").read_text())

if __name__ == "__main__":
    result = []
    for t, first in [(5970, 216001), (6029, 217001)]:
        inputs = [v + bytes(150) for v in (best, fast)]
        with bullet_engine(inputs, t, 6030) as states:
            data = []
            for seed in range(first, first + 64):
                os.environ["BULLET_TEST"] = str(seed)
                data.append([seed, align(inputs[0], 6189), align(inputs[1], 6186)])
            print(t, states, Counter(x[0] - y[0] for _, x, y in data))
            for k in (1, 2):
                print(Counter((a[k][1][0], a[k][2][0]) for a in data))
            result.append([t, states, data])
    Path("blastcause.json").write_text(json.dumps(result) + "\n")
