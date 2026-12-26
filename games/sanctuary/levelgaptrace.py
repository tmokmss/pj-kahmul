from arctrace import code_log, trace
from levelgap import Path, fire, json

if __name__ == "__main__":
    bullets = (
        code_log.replace("3470", "2660")
        .replace("3536", "2760")
        .replace("== 30", "== 29")
        .replace("== 33", "== 32")
    )
    hits = """if self.stage_id==82 && bullet.btype==29 && self.nikumaru.tick>=2660 && self.nikumaru.tick<=2760 {
        println!("HIT {} {} {} {} {} {}",self.nikumaru.tick,npc.npc_type,npc.x,npc.y,bullet.x,bullet.y);
    }
    """
    log = trace(fire((8819, 8841))[:17800], bullets, hits)
    Path("levelgaptrace.json").write_text(json.dumps(log) + "\n")
    print(log["HIT"], [r for r in log["ARC"] if r[2] == 29])
