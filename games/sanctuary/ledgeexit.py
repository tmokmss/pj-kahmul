from keymap import keyboard
from ledgefly import Path, ThreadPoolExecutor, fly, json, rows, run, winner
from select_run import compact


def exit_keys(c):
    k, t = c
    b = fly(k)
    return b[: 2 * t] + winner[2 * 10617 :]


def test(c):
    b = exit_keys(c)
    r = next(rows(run(b, False)))
    return [-r[1], r[2], c, r[:17]]


if __name__ == "__main__":
    jobs = []
    for _, _, k, d, _, _ in json.loads(Path("ledgefly-search.json").read_text()):
        b = fly(k)
        p = next((p for p in rows(run(b)) if p[1] == 82 and p[16] == 501), None)
        if p and p[2] < 3554:
            jobs.extend((k, p[0] + dt) for dt in range(-2, 5))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("ledgeexit-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        b = exit_keys(out[0][2])
        assert keyboard(b) == b
        Path("ledgeexit.txt").write_text(compact(b))
