import os


def solve(rows, R, C):
    W = C + 2
    n = (R + 2) * W
    g = bytearray(b"#" * n)
    s = e = -1
    for r in range(R):
        row = rows[r]
        base = (r + 1) * W + 1
        g[base:base + C] = row
        i = row.find(83)
        if i >= 0:
            s = base + i
        i = row.find(69)
        if i >= 0:
            e = base + i
    g[s] = 35
    frontier = [s]
    d = 0
    while frontier:
        d += 1
        nxt = []
        ap = nxt.append
        for u in frontier:
            v = u - W
            if g[v] != 35:
                if v == e:
                    return d
                g[v] = 35
                ap(v)
            v = u + W
            if g[v] != 35:
                if v == e:
                    return d
                g[v] = 35
                ap(v)
            v = u - 1
            if g[v] != 35:
                if v == e:
                    return d
                g[v] = 35
                ap(v)
            v = u + 1
            if g[v] != 35:
                if v == e:
                    return d
                g[v] = 35
                ap(v)
        frontier = nxt
    return -1


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    toks = data.split()
    it = iter(toks)
    t = int(next(it))
    out = []
    for _ in range(t):
        R = int(next(it))
        C = int(next(it))
        rows = [next(it) for _ in range(R)]
        out.append(str(solve(rows, R, C)))
    stem = name[:-3] if name.endswith(".in") else name.rsplit(".", 1)[0]
    with open("/output/" + stem + ".out", "wb") as f:
        f.write(("\n".join(out) + "\n").encode())


main()
