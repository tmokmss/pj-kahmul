from coverburst import Path, ThreadPoolExecutor, json, keyboard, new, os, rows, run


def reset(v, i, mode):
    w = bytearray(v[: 2 * i])
    w += bytes([(v[2 * i] & 127) | 32, (v[2 * i + 1] & 127) | 16])
    w += bytes(2 * mode) + bytes([128, 128])
    w += v[2 * i + 2 :]
    assert keyboard(w) == w
    return bytes(w)


def test(seed):
    a = list(rows(run(new[: 2 * 6000], seed=seed)))
    i = next(
        (
            p[0]
            for p in a
            if p[1] == 81
            and p[9] == 128
            and p[7] > 0
            and p[0] + 1 < len(a)
            and a[p[0] + 1][2] > p[2]
            and not new[2 * p[0] - 2] & 32
        ),
        None,
    )
    if i is None:
        return [seed]
    v = new[: 2 * i] + bytes([66, 64]) * 4
    out = [seed, a[i][:11]]
    simultaneous = v[: 2 * i] + bytes([226, 208, 0, 0, 128, 128]) + v[2 * i + 2 :]
    assert keyboard(simultaneous) == simultaneous
    for w in [v, reset(v, i, 0), reset(v, i, 1), reset(v, i, 3), simultaneous]:
        b = list(rows(run(w, seed=seed)))
        out.append(next(p[:11] for p in b[i:] if p[2] == a[i][2] + 2))
    return out


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(5) as pool:
        out = list(pool.map(test, [12345, *range(372001, 372065)]))
    print(out[0], sum(len(r) == 7 for r in out))
    Path("coverexit.json").write_text(json.dumps(out) + "\n")
