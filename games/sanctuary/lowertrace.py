from arctrace import code_log, trace
from lowermissile import Path, chosen, encode, json, keyboard

if __name__ == "__main__":
    bullets = (
        code_log.replace("3470", "1832")
        .replace("3536", "1927")
        .replace("== 30", "== 29")
        .replace("== 33", "== 32")
        .replace("ARC {}", "ARC {} {}")
        .replace("self.nikumaru.tick,i", "b.flags.0,self.nikumaru.tick,i")
    )
    hits = """if self.stage_id == 82 && self.nikumaru.tick >= 1832 && self.nikumaru.tick <= 1927 {
                        println!("HIT {} {} {} {} {} {}",self.nikumaru.tick,npc.npc_type,bullet.btype,bullet.x,bullet.y,bullet.damage);
                    }
                    """
    data = trace(
        chosen[: 2 * 7019] + keyboard(encode("l37 dj lq l44 lf90")), bullets, hits
    )
    Path("lowertrace.json").write_text(json.dumps(data) + "\n")
    print(data["HIT"][:5], data["ARC"][:6])
