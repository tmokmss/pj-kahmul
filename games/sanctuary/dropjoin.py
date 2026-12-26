from dropcheck import new
from dropturn import Path, json, keyboard, rows, run, turn
from select_run import compact


def join(q):
    v = turn(q)
    a = list(rows(run(v[: 2 * 13350])))
    k = next((r[0] for r in a if r[1] == 85), None)
    if not k:
        return None
    w = v[: 2 * k] + new[2 * 13321 :]
    assert keyboard(w) == w
    return w


if __name__ == "__main__":
    out = []
    for _, _, q, r in json.loads(Path("dropturn.json").read_text()):
        if r[7] != 22:
            continue
        w = join(q)
        a = list(rows(run(w)))
        out.append(
            [q, [p[:17] for p, b in zip(a[1:], a) if p[0] > 13100 and p[1] != b[1]]]
        )
        assert out[-1][1][-1][1:3] == [91, 5777]
        if len(out) == 1:
            Path("wallpass.txt").write_text(compact(w[: 2 * out[-1][1][-1][0]]))
    Path("dropjoin.json").write_text(json.dumps(out) + "\n")
    print(len(out), out[0][1][-1][:3])
