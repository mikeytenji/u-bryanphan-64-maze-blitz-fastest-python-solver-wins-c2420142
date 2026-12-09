import os


def solve(rows, R, C):
    if len(rows) != R:
        raise ValueError("row count mismatch: expected %d rows, got %d" % (R, len(rows)))
    s_cnt = 0
    e_cnt = 0
    for row in rows:
        if len(row) != C:
            raise ValueError("row length mismatch: expected %d, got %d" % (C, len(row)))
        s_cnt += row.count(83)
        e_cnt += row.count(69)
    if s_cnt != 1 or e_cnt != 1:
        raise ValueError("maze must have exactly one S and one E (got %d S, %d E)" % (s_cnt, e_cnt))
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
    if list(it):
        raise ValueError("extra tokens after %d mazes" % t)
    stem = name[:-3] if name.endswith(".in") else name.rsplit(".", 1)[0]
    with open("/output/" + stem + ".out", "wb") as f:
        f.write(("\n".join(out) + "\n").encode())


main()
