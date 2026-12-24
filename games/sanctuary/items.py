import json
import struct
import tempfile
from profile import build

from run import Path, encode, root, rows, run


def inventory(items, equip, flags):
    b = build("F")
    struct.pack_into("<I", b, 44, 36 | equip)
    struct.pack_into("<" + str(len(items)) + "I", b, 216, *items)
    for f in flags:
        b[540 + f // 8] |= 1 << (f % 8)
    return b


def probe(b, k):
    with tempfile.TemporaryDirectory(dir=".local") as tmp:
        p = Path(tmp).resolve()
        (p / "data").symlink_to(root.parent)
        (p / "user").mkdir()
        (p / "user/Profile.dat").write_bytes(b)
        return list(rows(run(k, base=p / "data")))


if __name__ == "__main__":
    b = inventory([2, 22, 23, 19, 15], 2, [322])
    k = encode(Path("capsule.txt").read_text())
    maps = []
    for i in [1141, 5800, 13210]:
        a = probe(b, k[: 2 * i] + encode("m .40 f40"))
        paused = [r for r in a[i:] if r[-1].startswith("MapSystem")]
        assert len(paused) > 40 and all(r[1:20] == paused[0][1:20] for r in paused)
        maps.append([i, len(paused), paused[0][2]])
    src = encode(Path("finish.txt").read_text())
    chest = src[: 2 * 6225] + encode(
        "r rujf18 lujf32 luf6 ruf35 uf28 rj2 r ujf26 ljf25"
    )
    results = []
    for action in ["d", "s"]:
        seq = chest + encode(action + " f330 p")
        a = list(rows(run(seq)))
        r = a[-1]
        assert r[11] == 10
        results.append([action, r[0], r[2], r[14], any("Msg(402," in z[-1] for z in a)])
    assert results[0][3] == 34 and results[1][3] == 10
    Path("items.json").write_text(
        json.dumps({"map": maps, "chest": results}, indent=2) + "\n"
    )
