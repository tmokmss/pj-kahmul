from blastpair import Path, ThreadPoolExecutor, test

if __name__ == "__main__":
    cases = [
        (i, j, k, t)
        for i in range(6090, 6099)
        for j in (4, 6, 8)
        for k in (2, 3, 4)
        for t in range(6109, 6134, 2)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), out[:3], sum(z[0] <= 968 for z in out))
    Path(".local/triple").write_text(repr(out))
