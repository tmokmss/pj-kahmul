import json
from pathlib import Path

from detach import encode, keyboard, off, on, rope, rows, run


def advance(w):
    a = list(rows(run(w + encode("r80"))))
    floor = next((r for r in a[len(w) // 2 :] if r[10] & 8 and r[4] >= 200 * 512), None)
    if floor is None:
        return None
    return floor, w + encode("r") * (floor[0] - len(w) // 2)


def fly(w, n):
    return (
        w
        + keyboard(encode("rj r"))
        + keyboard(encode("rj")) * (n - 1)
        + keyboard(encode("rji"))
        + off
        + encode("r")
        + keyboard(encode("ri"))
        + on
    )


def search(pair):
    w = start
    for n in (*pair, 50, 50, 50, 50):
        begin = len(w) // 2
        w = fly(w, n)
        a = list(rows(run(w + encode("r80"))))
        for r in a[begin + 1 :]:
            if r[7] < 40 or r[2] >= 1335:
                return None
            if r[3] >= 1200 * 512:
                return [pair, r[:11]]
            if r[0] >= len(w) // 2 and r[10] & 8 and r[4] >= 200 * 512:
                w += encode("r") * (r[0] - len(w) // 2)
                break
        else:
            return None


if __name__ == "__main__":
    from concurrent.futures import ThreadPoolExecutor
    from itertools import product

    w = (
        rope(1163, 5, 1)[: 2 * (1587 + 202)]
        + keyboard(encode("rji"))
        + off
        + encode("r")
        + keyboard(encode("ri"))
        + on
    )
    data = []
    for _ in range(18):
        result = advance(w)
        if result is None:
            break
        r, w = result
        if len(data) == 2:
            start = w
        data.append(r[:11])
        print(r[:11])
        if r[3] > 1200 * 512:
            break
        w = fly(w, 50)
    with ThreadPoolExecutor(5) as pool:
        hits = [x for x in pool.map(search, product(range(10, 51, 2), repeat=2)) if x]
    print(len(hits), sorted(hits, key=lambda x: x[1][2])[:3])
    Path("detachfall.json").write_text(
        json.dumps({"landings": data, "hits": hits}) + "\n"
    )
