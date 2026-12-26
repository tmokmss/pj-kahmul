import json
from pathlib import Path

from arctrace import code_log, trace
from mesahandoff import move

if __name__ == "__main__":
    hits = """if self.stage_id == 82 && self.nikumaru.tick >= 2960 && self.nikumaru.tick <= 3030 && (bullet.btype == 30 || bullet.btype == 33) {
        println!("HIT {} {} {} {} {} {} {} {}",self.nikumaru.tick,npc.npc_type,npc.x,npc.y,bullet.btype,bullet.x,bullet.y,bullet.damage);
    }
    """
    data = {}
    for cut in (0, 1):
        z = move((9141, cut, 9692, 0))
        result = trace(
            z[: 2 * (10154 - cut)],
            code_log.replace("3470", "2960").replace("3536", "3030"),
            hits,
        )
        data[cut] = result
        print(cut, [r for r in result["HIT"] if r[4] == 30], flush=True)
    Path("mesaimpact.json").write_text(json.dumps(data) + "\n")
