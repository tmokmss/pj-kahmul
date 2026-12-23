"""通常入力の開始時刻を変え、各区間をタイトルから再生する。"""

import json
from concurrent.futures import ThreadPoolExecutor
from itertools import groupby, product

from replay import base, play


def expand(name):
    blocks = json.loads((base / "routes" / f"{name}.json").read_text())
    return [b["held"] for b in blocks for _ in range(b["ticks"])]


route = expand("route")
finish = expand("finish")


def trial(label, frames):
    blocks = [
        {"ticks": len(list(group)), "held": keys} for keys, group in groupby(frames)
    ]
    return play(label, blocks)


def door(params):
    level, wait, jump, dash, neutral = params
    entry = {4: 1681, 5: 2033}[level]
    frames = finish[: entry - 1] + [[]] * wait
    if neutral:
        frames[entry - 11 : entry - 1] = [[]] * 10
    for t in range(min(0, jump), 35):
        held = ["move_right"]
        if t >= 0:
            held.append("interact")
        if t >= jump:
            held.append("jump")
        if t >= dash:
            held.append("dash")
        frames.append(held)
    rows = trial(f"door-{level}-{wait}-{jump}-{dash}-{neutral}", frames)
    before = rows[entry + wait - 1]
    end = rows[-1]
    assert before["level"] == f"level{level}" and before["active"]
    item = "level4_key1" if level == 4 else "punch"
    field = "keys" if level == 4 else "powers"
    assert item not in before[field]
    return (
        end["level"] == f"level{level - 3}"
        and item in end[field]
        and end["deaths"] == before["deaths"]
    )


def spikes(pair):
    frames = route[:395]
    for tick, offset in zip((312, 337), pair):
        start = tick - 1
        frames[start : start + 4] = [["move_left"]] * 4
        frames[start + offset : start + offset + 4] = route[start : start + 4]
    rows = trial(f"spikes-{pair[0]}-{pair[1]}", frames)
    assert rows[307]["level"] == "level2" and rows[307]["deaths"] == 0
    end = rows[-1]
    return end["deaths"] == 0 and end["powers"] == ["dash"]


def wall(offset):
    frames = route[:1791]
    frames[1698] = ["move_right"]
    frames[1698 + offset] = ["move_right", "dash"]
    rows = trial(f"wall-{offset}", frames)
    assert rows[1692]["level"] == "level2" and rows[1692]["state"] == 3
    return rows[-1]["level"] == "level5" and rows[-1]["deaths"] == rows[1642]["deaths"]


def rhythm(pair):
    hold, gap = pair
    frames = route[:377]
    frames[311:] = [["move_left"]] * (len(frames) - 311)
    frames[311 : 311 + hold] = [["move_left", "jump"]] * hold
    frames[311 + gap : 315 + gap] = [["move_left", "jump"]] * 4
    rows = trial(f"rhythm-{hold}-{gap}", frames)
    assert rows[312]["state"] == 1 and rows[312]["level"] == "level2"
    end = rows[-1]
    return end["level"] == "level2" and end["deaths"] == 0 and end["angle"] < -81


with ThreadPoolExecutor(3) as pool:
    for level, wait, jump in product((4, 5), (60,), range(-3, 4)):
        delays = list(range(1, 13))
        outcomes = pool.map(door, [(level, wait, jump, d, False) for d in delays])
        print(
            level, wait, jump, [d for d, ok in zip(delays, outcomes) if ok], flush=True
        )
    pairs = list(product(range(-3, 4), repeat=2))
    print(
        "spikes", [p for p, ok in zip(pairs, pool.map(spikes, pairs)) if ok], flush=True
    )
    offsets = range(-5, 6)
    print(
        "wall", [d for d, ok in zip(offsets, pool.map(wall, offsets)) if ok], flush=True
    )

    for wait in (31, 45, 90):
        delays = [2, 3, 6, 9, 10]
        outcomes = pool.map(door, [(4, wait, 0, d, False) for d in delays])
        print("repeat", wait, [d for d, ok in zip(delays, outcomes) if ok], flush=True)

    for wait in (32, 33, 48, 49):
        delays = list(range(1, 11))
        outcomes = pool.map(door, [(4, wait, 0, d, True) for d in delays])
        print("neutral", wait, [d for d, ok in zip(delays, outcomes) if ok], flush=True)

    for wait, jump in product((36, 37), (-2, -1, 0, 1, 2)):
        delays = [4, 5, 6, 7]
        outcomes = pool.map(door, [(4, wait, jump, jump + d, True) for d in delays])
        print(
            "stagger",
            wait,
            jump,
            [d for d, ok in zip(delays, outcomes) if ok],
            flush=True,
        )
    for hold, center in enumerate([17, 20, 23, 25], 1):
        gaps = range(center - 2, center + 3)
        outcomes = pool.map(rhythm, [(hold, gap) for gap in gaps])
        print("rhythm", hold, [g for g, ok in zip(gaps, outcomes) if ok], flush=True)

# 第4面で鍵を取り逃した後、同じ扉から入り直す。
frames = finish[:1670] + [[]] * 42
jump = ["move_right", "interact", "jump"]
dash = jump + ["dash"]
frames += [jump] + [dash] * 31 + [[]] * 33
frames += [["interact"]] * 4 + [[]] * 60 + [jump] * 5 + [dash] * 31
rows = trial("retry-key", frames)
assert rows[1744]["level"] == "level1" and "level4_key1" not in rows[1744]["keys"]
assert rows[1809]["level"] == "level4"
assert rows[1873]["level"] == "level1" and "level4_key1" in rows[1873]["keys"]
assert rows[1873]["deaths"] == rows[1680]["deaths"]
print("retry", 1874 - 1681)
