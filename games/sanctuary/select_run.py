import textwrap

from run import Path, encode, rows, run, struct


def compact(keys):
    a = list(struct.unpack(f"<{len(keys) // 2}H", keys))
    tokens = []
    i = 0
    while i < len(a):
        k = a[i]
        j = i + 1
        alt = j < len(a) and k & 128 and a[j] == k - 128
        while j < len(a) and a[j] == k - (128 if alt and (j - i) % 2 else 0):
            j += 1
        mask = "".join(c for n, c in enumerate("lrudmijspq_e") if k & (1 << n)) or "."
        if alt:
            mask = mask.replace("s", "f")
        tokens.append(mask + ("" if j - i == 1 else str(j - i)))
        i = j
    s = textwrap.fill(" ".join(tokens), width=96) + "\n"
    assert encode(s) == keys
    return s


def finish(s):
    keys = encode(s)
    out = run(keys)
    if "SAVE " not in out:
        return 99999, b""
    return int(out.split("SAVE ")[1].splitlines()[0]), keys[
        : next(r[0] for r in rows(out) if r[1] == 91) * 2
    ]


if __name__ == "__main__":
    winner = encode(Path("orbit-fast.txt").read_text())
    best = finish(compact(winner))[0]
    for i, n in [(9017, 56), (7617, 7), (2246, 18)]:
        score, k = finish(compact(winner[: i * 2] + winner[(i + n) * 2 :]))
        print(i, score)
        if score < best:
            best = score
            winner = k
    assert winner == encode(Path("best.txt").read_text())
