from walkfinishcheck import (
    Path,
    ThreadPoolExecutor,
    finish,
    json,
    keyboard,
    product,
    rows,
    run,
)


def jump(q):
    turn, start, length, shot = q
    z = bytearray(
        finish[: 2 * 763]
        + bytes.fromhex("0100") * (turn - 763)
        + bytes.fromhex("0200") * (start - turn)
        + finish[1552:1558]
        + bytes.fromhex("4240") * length
        + finish[1566:1610]
    )
    z[2 * 763 + 1] = finish[2 * 763 + 1]
    i = len(z) // 2 - 12
    z[2 * i : 2 * i + 2] = bytes.fromhex("0200")
    z[2 * (i + shot)] |= 128
    z[2 * (i + shot) + 1] |= 128
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = jump(q)
    r = next(rows(run(z, False)))
    if r[12:14] != [2, 1]:
        return None
    return [r[2], q, r[:15]]


if __name__ == "__main__":
    assert jump((768, 776, 4, 0)) == finish[:1610]
    jobs = list(product(range(763, 771), range(770, 777), range(2, 6), range(-3, 4)))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("walkjump.json").write_text(json.dumps(out) + "\n")
