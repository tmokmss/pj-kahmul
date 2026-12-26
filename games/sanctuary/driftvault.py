from driftrock import (
    Path,
    ThreadPoolExecutor,
    encode,
    json,
    jump,
    keyboard,
    product,
    rows,
    run,
)


def vault(q):
    n, j, f, b = q
    v = jump((n, j, f, b))
    return v[: 2 * 6065] + keyboard(encode("rjis . e rjo")) + v[2 * 6067 :]


def test(q):
    v = vault(q)
    assert keyboard(v) == v
    a = list(rows(run(v[: 2 * 6816]).split("@ 6062 ", 1)[1]))
    e = next((r for r in a if r[1] == 82), None)
    return [e[2] if e else 9999, -e[7] if e else 0, q, (e or a[-1])[:15], a[14][:11]]


if __name__ == "__main__":
    jobs = list(product([0, 1, 2], range(6069, 6081), range(8), [6322, 6325]))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(
        len(out),
        sum(r[0] < 1566 and r[1] == -40 for r in out),
        [r for r in out if r[1] == -40][:1],
    )
    Path("driftvault-search.json").write_text(json.dumps(out) + "\n")
