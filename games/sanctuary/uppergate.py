import struct

from data import root, script
from upperreach import Path, flood, grid, json, rows, run, selected, tiles


def gate():
    stage = script(root / "Hell3.tsc")
    events = [
        r
        for r in struct.iter_unpack("<6H", (root / "Hell3.pxe").read_bytes()[8:])
        if r[3] == 291
    ]
    ((x, _y, _flag, _event, kind, flags),) = events
    assert kind == 46 and flags & 0x1000 and flags & 0x100
    table = (root.parent / "npc.tbl").read_bytes()
    j = len(table) // 24 * 16 + kind * 4
    width = table[j + 2]
    terrain = bytearray(grid)
    for row in (3, 4):
        terrain[160 * row + 103] = 0
    closed = flood(3, 3, terrain)
    for row in range(3, 7):
        token = f"<CMP0095:{row:04}:0028"
        assert (
            stage.count(token) == 1 and token in stage.split("#0291")[1].split("#")[0]
        )
        assert tiles[terrain[160 * row + 95]] == 65 and tiles[28] == 64
        terrain[160 * row + 95] = 28
    opened = flood(3, 3, terrain)
    a = list(rows(run(selected)))
    r = next(r for r in a if r[-1].startswith("Running(291,"))
    return {
        "event": events,
        "touch_x_exclusive": [x * 16 - 2 - width, x * 16 + 2 + width],
        "recorded": r[:10],
        "closed_exits": sum(u <= 3014 for u, v in closed),
        "open_exits": sum(u <= 3014 for u, v in opened),
    }


if __name__ == "__main__":
    result = gate()
    print(result)
    Path("uppergate.json").write_text(json.dumps(result) + "\n")
