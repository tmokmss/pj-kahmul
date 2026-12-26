from flatrock import Path, ThreadPoolExecutor, base, encode, json, rise, rows, run


def splice(q):
    c, n = q
    v = rise(c)
    return v + encode("r") * (n - len(v) // 2) + base[2 * 4503 :]


def test(q):
    v = splice(q)
    r = next(rows(run(v, False)))
    return [-r[1], r[2], q, r[:15]]


if __name__ == "__main__":
    cases = json.loads(Path("flatrock-search.json").read_text())
    jobs = [(c, r[0] + j) for t, x, c, r in cases for j in range(7) if t + j < 1269]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("rocksplice-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        from keymap import keyboard
        from select_run import compact

        v = splice(out[0][2])
        assert keyboard(v) == v
        Path("rocksplice.txt").write_text(compact(v))
