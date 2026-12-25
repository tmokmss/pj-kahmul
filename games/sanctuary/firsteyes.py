import firstswarm
from firstswarm import Path, ThreadPoolExecutor, change, equip, json, rows, run


def test(c):
    b = change(c)
    p = next(rows(run(b[: 2 * 13999], False)))
    eyes = [int(s.split(",")[3]) for s in p[-1].split("|") if s.startswith("342,")]
    if len(eyes) != 8:
        return
    return [sum(max(0, v - 899) for v in eyes), c, p[:19], eyes]


if __name__ == "__main__":
    firstswarm.bases = {end: equip(end) for end in (12900, 12904)}
    jobs = [
        r[2]
        for r in json.loads(Path("firstswarm-search.json").read_text())
        if r[3][0] >= 13999
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("firsteyes-search.json").write_text(json.dumps(out) + "\n")
