import os

from firstsync import Path, chosen, json, rows, run
from seamreach import grid, root, tiles


def trajectory(level):
    reach = drift = 0
    side = 2
    yield reach, drift
    for tick in range(2, [0, 20, 23, 30][level] + 1):
        if level == 1:
            reach += 3
        else:
            if tick % 5 == 2:
                side = -side
            drift += side
            reach += 1 + (tick - 1) / 4
        yield reach, drift


def check():
    table = (root.parent / "npc.tbl").read_bytes()
    bounds = table[len(table) // 24 * 16 + 322 * 4 :][:4]
    assert list(bounds) == [12] * 4
    assert all(tiles[grid[160 * y + 103]] in (5, 65) for y in range(7))
    assert all(tiles[grid[160 * 6 + x]] == 65 for x in range(103, 120))
    os.environ["HAZARDS"] = "1"
    track = [p for p in rows(run(chosen[: 2 * 7470])) if p[1] == 82]
    active = next(p for p in track if "322,1584,200,968,2" in p[-1])
    opened = next(p for p in track if "322,1648," not in p[-1] and p[2] > 1859)
    result = {
        "target": active[2] - 250,
        "open": opened[2],
        "active": active[2],
        "levels": {},
    }
    for level in (1, 2, 3):
        path = list(trajectory(level))
        drift = max(abs(y) for _, y in path)
        # 下撃ちと左撃ちのそれぞれで、軸方向の射程と横振れの最大値を同時に許す。
        down_x = 1584 + 16 + 3 + drift
        left_y = 200 - 16 - 2 - drift
        left_x = 1584 + 16 + 6 + path[-1][0]
        options = [
            p
            for p in track
            if (
                abs(p[3] / 512 - 1584) < down_x - 1584
                and abs(p[4] / 512 + 10 - 200) < 16 + path[-1][0]
            )
            or (p[3] / 512 < left_x and p[4] / 512 > left_y)
        ]
        result["levels"][level] = {
            "down_max_x_exclusive": down_x,
            "left_min_y_exclusive": left_y,
            "left_max_x_exclusive": left_x,
            "first_possible_origin": options[0][:5],
            "before_open": sum(p[2] < opened[2] for p in options),
        }
    return result


if __name__ == "__main__":
    result = check()
    print(result)
    Path("snakeangle.json").write_text(json.dumps(result) + "\n")
