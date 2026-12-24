import json
import tempfile
from profile import build

from run import Path, encode, os, root, rows, run

os.environ["HAZARDS"] = "1"
old = encode(Path("best.txt").read_text())[: 2953 * 2]
new = encode(Path("sanctuary.txt").read_text())[: 3289 * 2]
result = {}
for name, keys, case in [("legacy", old, "B"), ("corrected", new, "F")]:
    for quake in [True, False]:
        profile = build(case)
        profile[540 + 1341 // 8] |= 1 << (1341 % 8)
        with tempfile.TemporaryDirectory(dir=".local") as tmp:
            p = Path(tmp).resolve()
            (p / "data").symlink_to(root.parent)
            (p / "user").mkdir()
            if not quake:
                profile[540 + 1341 // 8] &= ~(1 << (1341 % 8))
            (p / "user/Profile.dat").write_bytes(profile)
            a = list(rows(run(keys, base=p / "data")))
            r = next((r for r in a if r[1] == 82 or r[7] == 0), a[-1])
            result[f"{name}_{quake}"] = [
                r[0],
                r[1],
                r[2],
                r[7],
                max(z[-1].count("|279,") for z in a),
            ]
            assert any("|294," in z[-1] for z in a) == quake
            assert (result[f"{name}_{quake}"][-1] > 0) == quake
print(result)
Path("controls.json").write_text(json.dumps(result, indent=2) + "\n")
