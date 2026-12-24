import sys

from firstpass import search

if __name__ == "__main__":
    search(*map(int, sys.argv[1:]), fine=True)
