from arctrace import code_log, trace
from farpair import Path, fire, json

if __name__ == "__main__":
    bullets = (
        code_log.replace("3470", "2690")
        .replace("3536", "2770")
        .replace("== 30", "== 29")
        .replace("== 33", "== 32")
    )
    hits = """if self.stage_id == 82 && self.nikumaru.tick >= 2690 && self.nikumaru.tick <= 2770 {
                        println!("HIT {} {} {} {} {} {}",self.nikumaru.tick,npc.npc_type,bullet.btype,bullet.x,bullet.y,bullet.damage);
                    }
                    """
    data = trace(fire((8406, 4, 0)), bullets, hits)
    Path("fartrace.json").write_text(json.dumps(data) + "\n")
    print(data["HIT"][:5], data["ARC"][-3:])
