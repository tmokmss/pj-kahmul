from flarelift import (
    Path,
    ThreadPoolExecutor,
    encode,
    json,
    keyboard,
    lift,
    os,
    rows,
    run,
    setup,
)


def floor(v, n):
    return v + keyboard(encode(("ruf" + str(n) + " " if n else "") + "uf3500"))


def test(n):
    v = floor(base, n)
    a = list(rows(run(v, seed=329030).split(f"@ {len(base) // 2} ", 1)[1]))
    win = next((r for r in a if r[16] == 400), None)
    eyes = [int(t.split(",")[3]) for t in a[-1][-1].split("|") if t.startswith("342,")]
    return [
        win[2] if win else 99999,
        sum(max(0, h - 899) for h in eyes),
        n,
        (win or a[-1])[:19],
        eyes,
    ]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    base = lift(*setup(329030), (218, 3, "r", "d"))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, range(0, 320, 3)))
    print(len(out), sum(r[0] < 99999 for r in out), out[:2])
    Path("flareloop.json").write_text(json.dumps(out) + "\n")
