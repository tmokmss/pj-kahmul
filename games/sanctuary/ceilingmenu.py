from ceilingdoor import Path, ThreadPoolExecutor, compact, encode, rows, run, src


def menu(c):
    t, k, m = c
    return src[: 2 * t] + encode(f"rji . e rj{k} r{m} d") + src[14622:]


def test(c):
    b = menu(c)
    r = next(rows(run(b, False)))
    if r[1] == 91:
        return r[2], c


if __name__ == "__main__":
    cases = [
        (t, k, m) for t in range(7212, 7217) for k in range(41, 48) for m in range(1, 7)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:3])
    Path(".local/ceilingmenu").write_text(repr(out))
    if out:
        Path("ceilingmenu.txt").write_text(compact(menu(out[0][-1])))
