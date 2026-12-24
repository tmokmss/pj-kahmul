from combat import foe
from quickexit import Path, ThreadPoolExecutor, ast, leave, rows, run


def test(z):
    b = leave(z)
    r = next(rows(run(b[: 2 * (z[2] + 10875 - 6738)], False)))
    if r[7] and r[1] == 87:
        return -r[16], len(foe(r, 3)), r[15], -r[7], r[3] // 512, r[4] // 512, r[14], z


if __name__ == "__main__":
    from collections import Counter

    cases = [
        z[-1]
        for z in ast.literal_eval(Path(".local/quickexit").read_text())
        if z[2] == 87
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(Counter(z[0] for z in out), out[:2])
    Path(".local/quickeyes").write_text(repr(out))
