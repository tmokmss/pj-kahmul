import json
import os
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

import run
from landcheck import fast, new
from landmatch import candidates, match
from wallreserve import base

if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = {
        name: v[: 2 * 13068]
        for name, v in zip(
            ["landend", "wallend", "early", "pickup", "shift", "shift2"],
            [fast, new, base, match((0, 11267, 46)), *candidates],
        )
    }
    cases["coverend"] = run.encode(Path("coverend.txt").read_text())[: 2 * 13068]
    rooms = {
        name: run.encode(Path(name + ".txt").read_text())
        for name in ("coverend", "landend", "wallend", "volleyfinish")
    }
    cases.update({"room_" + name: v for name, v in rooms.items()})
    refs = {i: run.run(v) for i, v in cases.items()}
    with TemporaryDirectory(dir=".local") as tmp:
        folder = Path(tmp).resolve() / "engine"
        shutil.copytree(
            ".local/engine", folder, ignore=shutil.ignore_patterns(".git", "target")
        )
        p = folder / "src/game/npc/boss/heavy_press.rs"
        s = p.read_text()
        key = "let _ = npc_list.spawn(0x100, npc);"
        i = s.index(key, s.index("let mut npc = NPC::create(325,"))
        s = (
            s[:i]
            + """
        let bolt=npc_list.spawn(0x100,npc);
        println!("SLOTS {}",bolt.is_ok() as u8);
        """
            + s[i + len(key) :]
        )
        p.write_text(s)
        p = folder / "src/game/npc/list.rs"
        s = p.read_text()
        key = "for id in min_id..(npc_len as u16) {"
        assert s.count(key) == 1
        p.write_text(
            s.replace(
                key,
                """
        if matches!(npc.npc_type,342|346|348) {
            let free=|end:usize|self.npcs[min_id as usize..end].iter().filter(|slot|slot.0.try_borrow().is_ok_and(|n|!n.cond.alive())).count();
            println!("ROOM {} {} {} {}",npc.npc_type,min_id,free(npc_len),free(256.max(min_id as usize)));
        }
        if npc.npc_type==325 {
            let mut counts=std::collections::BTreeMap::new();
            let (mut free,mut occupied,mut borrowed)=(0,0,0);
            for slot in &self.npcs[min_id as usize..] {
                match slot.0.try_borrow() {
                    Ok(n) if n.cond.alive()=>{occupied+=1;*counts.entry(n.npc_type).or_insert(0u32)+=1;},
                    Ok(_)=>free+=1,
                    Err(_)=>borrowed+=1,
                }
            }
            println!("SPACE {} {} {} {} {:?}",free,occupied,borrowed,npc_len,counts);
        }
        """
                + key,
            )
        )
        subprocess.run(
            [
                Path.home() / ".cargo/bin/cargo",
                "build",
                "--offline",
                "--locked",
                "--release",
                "--no-default-features",
                "--features",
                "exe,ogg-playback",
            ],
            cwd=folder,
            check=True,
        )
        old = run.exe
        run.exe = folder / "target/release/doukutsu-rs"
        out = {}
        logs = {}
        try:
            for i, v in cases.items():
                lines = run.run(v).splitlines(True)
                assert (
                    "".join(
                        l
                        for l in lines
                        if not l.startswith(("SPACE ", "SLOTS ", "ROOM "))
                    )
                    == refs[i]
                )
                if i.startswith("room_"):
                    logs[i[5:]] = [
                        list(map(int, line.split()[1:]))
                        for line in lines
                        if line.startswith("ROOM ")
                    ]
                    assert sum(r[0] == 342 for r in logs[i[5:]]) == 8
                    continue
                (line,) = [l for l in lines if l.startswith("SLOTS ")]
                import ast

                _, ok = line.split()
                (space,) = [l for l in lines if l.startswith("SPACE ")]
                *space, counts = space.split(" ", 5)
                out[i] = [
                    int(ok),
                    ast.literal_eval(counts),
                    list(map(int, space[1:])),
                ]
                assert (
                    int(ok) == int(out[i][2][0] > 0)
                    and sum(out[i][1].values()) == out[i][2][1]
                )
                print(i, ok, sum(out[i][1].values()), flush=True)
        finally:
            run.exe = old
        Path("coverslots.json").write_text(json.dumps(logs) + "\n")
        Path("landslots.json").write_text(json.dumps(out, separators=(",", ":")) + "\n")
