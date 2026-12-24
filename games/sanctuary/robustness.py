import itertools
import json
import random

from evaluate import compare
from tracking import Path, commands, reference

rng = random.Random(3107)
cuts = [
    0,
    85,
    1563,
    3264,
    5165,
    7191,
    7808,
    8418,
    9003,
    10674,
    11426,
    11676,
    13084,
    13671,
]
result = []
for lo, hi in itertools.pairwise(cuts):
    choices = [
        i for i in range(lo, hi - 2) if reference[i][22] & 2 and commands[i] != "."
    ]
    if choices:
        result.append(compare(12345, (rng.choice(choices), 3)))
        Path("robustness.json").write_text(json.dumps(result, indent=2) + "\n")
