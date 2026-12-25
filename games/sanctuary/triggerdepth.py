import json
import struct

from data import root
from mesacheck import Path, best, rows, run
from seamreach import grid, tiles


def check():
    (event,) = [
        r
        for r in struct.iter_unpack("<6H", (root / "Hell3.pxe").read_bytes()[8:])
        if r[3] == 290
    ]
    x, y, _, _, k, f = event
    tbl = (root.parent / "npc.tbl").read_bytes()
    n = len(tbl) // 24
    assert (x, y, k) == (111, 12, 46) and f & 0x1000
    assert (f | struct.unpack_from("<H", tbl, k * 2)[0]) & 8 == 0 and tbl[
        7 * n + k
    ] == 2
    assert list(tbl[n * 16 + 4 * k : n * 16 + 4 * k + 4]) == [6] * 4
    assert tiles[grid[11 * 160 + x]] == 65
    # NPC移動、プレイヤー接触、NPC地形補正の順。天井側に最大限寄せてからさらに1更新上昇。
    ceiling = (11 * 16 + 8 + 6) * 512
    threshold = ceiling - 1535 - 8 * 512
    assert y * 16 * 512 >= ceiling
    stage = [r for r in rows(run(best)) if r[1] == 82]
    observed = next(r for r in stage if r[-1].startswith("Running(290,"))
    band = [r for r in stage if abs(r[3] - x * 16 * 512) < 8 * 512 and r[2] < 2136]
    return {
        "event": event,
        "exclusive_y": threshold / 512,
        "upper_max": max(r[4] for r in band) / 512,
        "observed": observed[:10],
    }


if __name__ == "__main__":
    result = check()
    print(result)
    Path("triggerdepth.json").write_text(json.dumps(result) + "\n")
