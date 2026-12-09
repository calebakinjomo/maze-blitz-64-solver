import os
import sys

TR = bytes.maketrans(b".SE#", b"\x01\x01\x01\x00")


def solve_one(grid, start, end, w):
    g = grid
    g[start] = 0
    cur = [start]
    d = 0
    while cur:
        d += 1
        nxt = []
        ap = nxt.append
        for p in cur:
            q = p - 1
            if q == end:
                return d
            if g[q]:
                g[q] = 0
                ap(q)
            q = p + 1
            if q == end:
                return d
            if g[q]:
                g[q] = 0
                ap(q)
            q = p - w
            if q == end:
                return d
            if g[q]:
                g[q] = 0
                ap(q)
            q = p + w
            if q == end:
                return d
            if g[q]:
                g[q] = 0
                ap(q)
        cur = nxt
    return -1


def main():
    in_dir = sys.argv[1] if len(sys.argv) > 1 else "/input"
    out_dir = sys.argv[2] if len(sys.argv) > 2 else "/output"
    name = None
    for f in os.listdir(in_dir):
        if f.endswith(".in"):
            name = f
            break
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read().split()
    t = int(data[0])
    i = 1
    out = []
    for _ in range(t):
        r = int(data[i])
        c = int(data[i + 1])
        i += 2
        w = c + 2
        grid = bytearray(w * (r + 2))
        start = end = -1
        for rr in range(r):
            row = data[i]
            i += 1
            base = (rr + 1) * w + 1
            grid[base:base + c] = row.translate(TR)
            s = row.find(b"S")
            if s >= 0:
                start = base + s
            e = row.find(b"E")
            if e >= 0:
                end = base + e
        out.append(str(solve_one(grid, start, end, w)))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as fh:
        fh.write("\n".join(out).encode())
        fh.write(b"\n")


if __name__ == "__main__":
    main()
