import hashlib
import itertools
import json
import re

from adaptive import aim, live, pack, pilot, unpack
from run import Path, encode, os, root, rows, run
from verify import inspect

os.environ["HAZARDS"] = "1"
keys = encode(Path("sanctuary.txt").read_text())
plan = unpack(keys)
assert encode(pack(plan)) == keys
changed = []


def choose(r, a):
    i = r[0]
    if r[1] == 81 and i >= 1630:
        return pilot(r, a[1630:])
    if 5619 <= i < 5888:
        k = plan[i].replace("u", "") or "."
        if "s" in k and "j" not in k:
            adjusted = aim(r, k)
            if k != adjusted:
                changed.append(i)
            return adjusted
    return plan[i]


s, r = live("", choose, len(plan))
assert encode(s) == keys
trace = run(keys)
info = inspect(trace, keys)
a = list(rows(trace))
assert info["ticks"] == 10367
assert all("|294," in r[-1] for r in a if r[1] == 81)
assert any("|279," in r[-1] for r in a if r[1] == 81)


def hits(a):
    return [
        [r[0], r[7]]
        for prev, r in itertools.pairwise(a)
        if r[1] == 81 and r[7] < prev[7]
    ]


def blocks(a):
    return max(r[-1].count("|279,") for r in a if r[1] == 81)


gates = {}
for r in a:
    if r[1] != 82:
        continue
    for x, y, hp in re.findall(r"\|322,(\d+),(\d+),(\d+),2(?: |$)", r[-1]):
        gates.setdefault(x + "," + y, [r[0], r[2], int(hp)])
control = plan.copy()
for i in changed:
    control[i] = control[i].replace("u", "")
b = list(rows(run(encode(pack(control[:6150])))))
result = {
    "profile_sha256": hashlib.sha256(
        (root.parents[1] / "user/Profile.dat").read_bytes()
    ).hexdigest(),
    "input_sha256": info["input_sha256"],
    "ticks": info["ticks"],
    "max_blocks": blocks(a),
    "hits": hits(a),
    "gates": gates,
    "aimed": changed,
    "with_aim": a[6150][2:10],
    "without_aim": b[6150][2:10],
}
print(result)
Path("evidence.json").write_text(json.dumps(result, indent=2) + "\n")
