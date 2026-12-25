import json
import os
import random
import re
import sys
import tempfile
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from profile import build

from inputspace import base
from keymap import keyboard
from run import encode, root, rows, run
from select_run import compact


def views(r):
    event = r[-1].split("|")[0].strip().split(",")[0]
    enemies = tuple(sorted(set(re.findall(r"\|(\d+),", r[-1]))))
    return (
        (r[1], r[3] // 8192, r[4] // 8192),
        (r[1], r[5] // 256, r[6] // 256, r[8] // 10, r[10] & 15),
        (r[1], r[7], r[9] // 10, *r[11:15]),
        (r[1], event, r[15] // 20, r[16], enemies),
    )


def segment(g):
    data = bytearray()
    for _ in range(g.randint(1, 4)):
        key = g.choice(["", "l", "r", "u", "d", "lu", "ru", "ld", "rd", "lr", "ud"])
        key += g.choice(["", "j", "j", "t", "jt"])
        key += g.choice(["", "", "", "p", "q", "k", g.choice("mieob")])
        key += g.choice(["", "s", "f"])
        data += encode((key or ".") + str(g.choice([1, 2, 3, 5, 8, 13, 21, 34])))
    if g.randrange(5) == 0:
        data += encode(g.choice(["i .3 j .", "d .", "i . r . j .", "k60", "j . j8"]))
    return bytes(data)


def isolated(keys):
    with tempfile.TemporaryDirectory(dir=".local") as tmp:
        folder = Path(tmp).resolve()
        (folder / "data").symlink_to(root.parent)
        user = folder / "user"
        user.mkdir()
        profile = user / "Profile.dat"
        initial = build("G")
        profile.write_bytes(initial)
        log = run(keys, base=folder / "data")
        return log, profile.read_bytes() != initial


def extend(pair):
    prefix, action = pair
    log, written = isolated(prefix + action)
    trail = [r for r in rows(log) if r[0] > len(prefix) // 2]
    return trail, "SAVE " in log, written


def search(start, batches, mode):
    g = random.Random(start + 12345)
    root = mode(base[: 2 * start])
    paths = [root]
    sources = [defaultdict(list) for _ in range(4)]
    counts = Counter()

    def add(r, i):
        for index, key in zip(sources, views(r), strict=True):
            index[key].append(i)

    initial = list(rows(isolated(root)[0]))[-1]
    assert initial[0] == start and initial[7] > 0
    add(initial, 0)

    def parent():
        if g.randrange(5) == 0:
            return g.randrange(len(paths))
        index = g.choice(sources)
        return g.choice(index[g.choice(list(index))])

    with (
        ThreadPoolExecutor(6) as pool,
        Path(f".local/history-{mode.__name__}-{start}.jsonl").open("w") as f,
    ):
        for _ in range(batches):
            cases = [(parent(), mode(segment(g))) for _ in range(48)]
            for (p, action), (trail, saved, written) in zip(
                cases, pool.map(extend, [(paths[p], k) for p, k in cases]), strict=True
            ):
                if not trail:
                    continue
                last = trail[-1]
                counts["deaths"] += int(not last[7])
                counts["saves"] += saved
                counts["trials"] += 1
                counts["profile_writes"] += int(written)
                counts["furthest_update"] = max(counts["furthest_update"], last[0])
                keep = {len(trail) - 1, g.randrange(len(trail))}
                keep.update(
                    i
                    for i in range(1, len(trail))
                    if views(trail[i])[3] != views(trail[i - 1])[3]
                )
                children = []
                for i in sorted(keep):
                    r = trail[i]
                    if r[7] and r[1] != 91:
                        add(r, len(paths))
                        children.append([len(paths), i + 1])
                        paths.append(paths[p] + action[: 2 * (i + 1)])
                print(
                    json.dumps([p, compact(action).strip(), children, last, written]),
                    file=f,
                )
    assert counts["trials"] == batches * 48
    return dict(
        mode=mode.__name__,
        start=start,
        **counts,
        histories=len(paths),
        groups=[len(x) for x in sources],
        stages=sorted({k[0] for k in sources[0]}),
    )


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    data = []
    for mode in (bytes, keyboard):
        for start in [0, 613, 3177]:
            data.append(search(start, int(sys.argv[1]), mode))
            print(data[-1], flush=True)
    Path("histories.json").write_text(json.dumps(data, indent=2) + "\n")
