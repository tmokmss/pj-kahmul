from keymap import keyboard
from walllate import Path, ThreadPoolExecutor, json, late, new, rows, run, times


def shot(q):
    switches, t, d = q
    v = bytearray(late(switches))
    v[2 * t] = v[2 * t] & 115 | d
    v[2 * t + 1] = v[2 * t + 1] & 127 | d & 128
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = shot(q)
    r = next(rows(run(v[: 2 * 13068], False)))
    if r[7] < 22 or r[15] > 4:
        return
    return [r[15], q, r[:17]]


if __name__ == "__main__":
    jobs = [
        (q, t, d)
        for hp, q, _ in json.loads(Path("walllate.json").read_text())
        if hp <= 6
        for t in times
        if (new[2 * t] & 128 or t == 13023) and not new[2 * t] & 64
        for d in (0, 132, 136)
        if d != new[2 * t] & 140
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] == 0 for t in out), out[:1])
    Path("wallshot.json").write_text(json.dumps(out) + "\n")
