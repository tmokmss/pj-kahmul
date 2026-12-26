from pulseclimb import Path, ThreadPoolExecutor, climb, encode, json, keyboard
from pulsefinishcheck import new, route
from select_run import compact


def test(s):
    def fight(v, b):
        r = next((r for r in b if r[1] == 87 and r[16] == 101), None)
        if r is None:
            return v
        k = r[0] - 8
        w = climb(v, k, (8, 2, 0)) + keyboard(encode("uf350"))
        assert keyboard(w) == w
        if s == 317048:
            Path("pulseclimb.txt").write_text(compact(w))
        return w

    return route(s, new, fight)


if __name__ == "__main__":
    cases = [317048, 319003, 319006, 319016, 319020, 319044, 320024]
    with ThreadPoolExecutor(4) as pool:
        data = list(pool.map(test, cases))
        print([(r[0], r[-1][7], r[-1][15:17]) for r in data], flush=True)
        fresh = list(pool.map(test, range(322001, 322065)))
    print([(r[0], r[-1][7], r[-1][15:17]) for r in fresh if len(r) == 8])
    Path("pulseclimbcheck.json").write_text(json.dumps(data + fresh) + "\n")
