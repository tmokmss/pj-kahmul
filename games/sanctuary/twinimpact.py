from arctrace import code_log, trace
from trimlimit import v
from twinburst import Path, json, shots

if __name__ == "__main__":
    hits = """if self.stage_id == 82 && self.nikumaru.tick >= 3040 && self.nikumaru.tick <= 3120 && (bullet.btype == 30 || bullet.btype == 33) {
        println!("HIT {} {} {} {} {} {} {} {}",self.nikumaru.tick,npc.npc_type,npc.x,npc.y,bullet.btype,bullet.x,bullet.y,bullet.damage);
    }
    """
    data = {}
    for k, b in [("base", v), ("early", shots((54, 12, 6, 6)))]:
        data[k] = trace(
            b[: 2 * 9260],
            code_log.replace("3470", "3040").replace("3536", "3120"),
            hits,
        )
        print(k, data[k]["HIT"][:3], flush=True)
    Path("twinimpact.json").write_text(json.dumps(data) + "\n")
