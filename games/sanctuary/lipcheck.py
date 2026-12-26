from exitcheck import adjust, counted, encode, folder, menu, os, replay
from shaftlip import Path, ThreadPoolExecutor, fast, json, lip, product, rows, run

step = encode(Path("lipstep.txt").read_text())
winner = encode(Path("lipend.txt").read_text())


def compare(s):
    out = []
    for n, v in enumerate((fast, step, winner)):
        a = list(rows(run(v, seed=s)))
        out.append(
            [
                a[1550 - n][:15],
                next((p[:15] for p in a if p[1] == 81), None),
                a[-1][:17],
            ]
        )
    return [s, out]


def control(q):
    w = lip(q)
    a = list(rows(run(w)))
    o = (len(w) - len(fast)) // 2
    return [
        q,
        [a[i + o][:15] for i in [750, 770, 782, 825, 1550] if i + o < len(a)],
        a[-1][:17],
    ]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    assert step == lip((742, 745, 2)) and winner == lip((743, 744, 2))
    story = []
    for n, v in enumerate((step, winner), 1):
        a = list(rows(run(v)))
        b = replay(menu(adjust(v)), (folder / "door.dat").read_bytes())
        assert counted(a) == counted(b) and b[-1][1:3] == [91, 5768 - n]
        story.append(b[-1][:17])
    print(story, flush=True)
    controls = [control(q) for q in product((742, 743), (744, 746), [2])]
    with ThreadPoolExecutor(4) as pool:
        seeds = list(pool.map(compare, range(375001, 375065)))
    Path("lipcheck.json").write_text(
        json.dumps(
            {"story": story, "controls": controls, "seeds": seeds},
            separators=(",", ":"),
        )
        + "\n"
    )
