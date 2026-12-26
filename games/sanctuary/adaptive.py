import itertools
import re
import struct

from run import KEYS, Path, encode, exe, os, root, rows, subprocess, sys


def pack(keys):
    return " ".join(
        k + (str(n) if n > 1 else "")
        for k, group in itertools.groupby(keys)
        if (n := len(list(group)))
    )


def unpack(data):
    return [
        "".join(c for j, c in enumerate(KEYS) if mask & (1 << j)) or "."
        for (mask,) in struct.iter_unpack("<H", data)
    ]


def live(prefix, choose, limit, seed=12345):
    env = dict(
        os.environ,
        CAVESTORY_DATA_DIR=str(root.parent),
        SEED=str(seed),
        FAST="1",
        LIVE="1",
        HAZARDS="1",
    )
    actions = []
    with subprocess.Popen(
        [exe, "--server-mode", "--log-level", "error"],
        env=env,
        cwd=root.parents[1],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
    ) as p:
        data = encode(prefix)
        start = len(data) // 2
        for line in p.stdout:
            if not line.startswith(b"@ "):
                continue
            r = next(rows(line.decode()))
            if not r[7]:
                p.stdin.close()
                if r[0] < start:
                    prefix = pack(unpack(data[: 2 * r[0]]))
                break
            if r[0] < start:
                p.stdin.write(data[2 * r[0] : 2 * r[0] + 2])
                p.stdin.flush()
                continue
            if len(actions) >= limit or not (k := choose(r, actions)):
                p.stdin.close()
                break
            actions.append(k)
            p.stdin.write(encode(k))
            p.stdin.flush()
        if p.wait(timeout=2):
            raise RuntimeError(p.returncode)
    return prefix + " " + pack(actions), r


def cross(r, actions, height=11, near=4, mode=0):
    if r[1] != 81:
        return
    x, y = r[3] / 8192, r[4] / 8192
    previous = actions[-1] if actions else ""
    if x > 148.8:
        move = (
            "l" if x + r[5] / 2048 > 150.35 else "r" if x + r[5] / 2048 < 149.65 else ""
        )
        return move + "d" + ("s" if "s" not in previous else "")
    if "Msg(" in r[-1] or "WaitInput" in r[-1]:
        return "s" if "s" not in previous else "."
    grounded = r[10] & 56
    jumping = actions and "j" in actions[-1]
    high = 72 < x < 95 or 134 < x < 142 or (r[10] & 4)
    danger = any(
        -1 < int(bx) / 16 - x < near and 0 < y - int(by) / 16 < 5
        for bx, by in re.findall(r"\|279,(-?\d+),(-?\d+),\d+,100", r[-1])
    )
    if grounded:
        j = not jumping
    elif not r[8]:
        j = False
    elif (
        r[5] > 1200
        and r[6] == 0
        or r[6] < 0
        and (high and y > 9.6 or (danger or mode == 1) and r[9] < 20 and y > height)
    ):
        j = True
    else:
        j = not jumping
    return (
        "r" + ("j" if j else "") + ("s" if not actions or "s" not in previous else "")
    )


def aim(r, action):
    x, y = r[3] / 512, r[4] / 512
    targets = []
    for kind, bx, by, hp, state in re.findall(
        r"\|(\d+),(-?\d+),(-?\d+),(\d+),(\d+)", r[-1]
    ):
        kind, bx, by, hp, state = map(int, (kind, bx, by, hp, state))
        if (
            kind not in (309, 310, 311, 317, 322, 342)
            or (kind == 322 and (state != 1 or hp <= 968))
            or (kind == 342 and state != 21)
        ):
            continue
        dx, dy = bx - x, by - y
        if abs(dx) > 128 or abs(dy) > 128:
            continue
        if abs(dx) < 12 and dy < -10:
            direction = "u"
        elif abs(dy) < 15 and (
            ("r" in action and dx > 0) or ("l" in action and dx < 0)
        ):
            direction = ""
        else:
            continue
        targets.append((abs(dx) + abs(dy), direction, kind, hp))
    if not targets:
        return action
    distance, direction, kind, hp = min(targets)
    if direction and "j" not in action and "d" not in action and "u" not in action:
        action += direction
    if kind == 322 and r[11] == 12 and r[12] > 1 and distance < 56 and hp > 970:
        action += "q"
    return action


def approach():
    return pack(unpack(encode(Path("sanctuary.txt").read_text())[: 1599 * 2]))


def pilot(r, actions):
    k = cross(r, actions, 13, 10, 0)
    return aim(r, k) if k and "s" in k and "j" not in k else k


if __name__ == "__main__":
    seed = int(sys.argv[1])
    s, r = live(approach() + " rf31", pilot, 2200, seed)
    print(r[:15])
    Path(".local/live" + str(seed)).write_text(s)
