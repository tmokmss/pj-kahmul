from movie import record
from run import rows, run

if __name__ == "__main__":
    keys, trace = record("risecheck.txt")
    video = list(rows(trace))
    assert len(video) == len(keys) // 2 + 1
    assert video == list(rows(run(keys)))
    print(len(video) - 1, video[-1][:3])
