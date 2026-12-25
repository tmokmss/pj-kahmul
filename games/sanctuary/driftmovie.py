import json
from pathlib import Path
from tempfile import NamedTemporaryFile

from adaptive import live, pilot
from driftexit import prefix
from movie import env, record
from run import rows, run

seed = 183020
env["SEED"] = str(seed)
for n in ("before", "after"):
    if n == "before":
        s, r = live(prefix, pilot, 2200, seed)
    else:
        d = next(
            x for x in json.loads(Path("driftheal.json").read_text()) if x[0] == seed
        )
        s = prefix + d[-1]
        r = d[3]
    with NamedTemporaryFile("w", dir=".", suffix=".txt") as f:
        f.write(s)
        f.flush()
        name = Path(f.name).name
        keys, out = record(name)
        for ext in (".mp4", ".movie.trace", ".movieerr"):
            Path(".local", name + ext).replace(Path(".local", "heal-" + n + ext))
        a = list(rows(out))
        assert a == list(rows(run(keys, seed=seed))) and a[-1][:8] == r[:8]
        print(n, len(a), a[-1][:8])
