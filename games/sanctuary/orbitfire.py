import random

from orbitshift import Counter, Path, ThreadPoolExecutor, rows, run, shift

b = shift(96)


def make(c):
    t, k, j, l, p, q = c
    s = bytearray(b)
    for i in range(t, t + k):
        s[2 * i] = (s[2 * i] & ~12) | l
    for i in range(10310, 10495):
        s[2 * i + 1] = 0
        if i >= j:
            s[2 * i] = (s[2 * i] & 127) | (128 if i % 2 else 0)
    s[2 * p + 1] = 1
    s[2 * q + 1] = 2
    return s


def check(c):
    r = next(rows(run(make(c)[:21114], False)))
    if not r[7]:
        return
    left = [
        int(x.split(",")[3]) - 899
        for x in r[-1].split("|")
        if x.startswith("342,") and x.strip().endswith(",21")
    ]
    return -int(r[16] in (400, 401)), len(left), sum(left), -r[7], r[16], c


if __name__ == "__main__":
    g = random.Random(533)
    cases = [
        (
            g.randint(10345, 10438),
            g.randint(5, 56),
            g.randint(10310, 10360),
            g.choice([0, 4, 8]),
            g.randint(10304, 10372),
            g.randint(10373, 10453),
        )
        for _ in range(2100)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(check, cases)))
    print(len(out), Counter(z[1] for z in out), out[:2])
    Path(".local/orbitfire").write_text(repr(out))
