import os


def solve_maze(lines, i):
    parts = lines[i].split()
    i += 1
    R = int(parts[0])
    C = int(parts[1])
    W = C + 2
    wall = b"#" * W
    grid = bytearray(wall)
    start = -1
    goal = -1
    for r in range(R):
        row = lines[i]
        i += 1
        s = row.find(b"S")
        if s >= 0:
            start = (r + 1) * W + s + 1
        e = row.find(b"E")
        if e >= 0:
            goal = (r + 1) * W + e + 1
        grid += b"#" + row + b"#"
    grid += wall
    # Bounded probe from the goal, marked with a different byte (36):
    # when the goal sits in a small closed pocket the probe exhausts it
    # and settles the maze at once, and when the start is near the goal
    # it returns the exact distance. When the probe settles nothing its
    # marks are simply open cells for the main search below.
    grid[goal] = 36
    pf = [goal]
    pd = 0
    seen = 1
    while pf and seen <= 768:
        pd += 1
        nxt = []
        ap = nxt.append
        for cell in pf:
            n = cell - W
            if grid[n] != 35 and grid[n] != 36:
                if n == start:
                    return pd, i
                grid[n] = 36
                ap(n)
                seen += 1
            n = cell + W
            if grid[n] != 35 and grid[n] != 36:
                if n == start:
                    return pd, i
                grid[n] = 36
                ap(n)
                seen += 1
            n = cell - 1
            if grid[n] != 35 and grid[n] != 36:
                if n == start:
                    return pd, i
                grid[n] = 36
                ap(n)
                seen += 1
            n = cell + 1
            if grid[n] != 35 and grid[n] != 36:
                if n == start:
                    return pd, i
                grid[n] = 36
                ap(n)
                seen += 1
        pf = nxt
    if not pf:
        return -1, i
    # main search: layer-by-layer BFS from the start over the flat
    # padded grid; visited cells are overwritten with '#' so a
    # neighbour check is a single byte compare
    grid[start] = 35
    frontier = [start]
    dist = 0
    while frontier:
        dist += 1
        nxt = []
        ap = nxt.append
        for cell in frontier:
            n = cell - W
            if grid[n] != 35:
                if n == goal:
                    return dist, i
                grid[n] = 35
                ap(n)
            n = cell + W
            if grid[n] != 35:
                if n == goal:
                    return dist, i
                grid[n] = 35
                ap(n)
            n = cell - 1
            if grid[n] != 35:
                if n == goal:
                    return dist, i
                grid[n] = 35
                ap(n)
            n = cell + 1
            if grid[n] != 35:
                if n == goal:
                    return dist, i
                grid[n] = 35
                ap(n)
        frontier = nxt
    return -1, i


def main():
    indir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(indir)[0]
    with open(os.path.join(indir, name), "rb") as f:
        data = f.read()
    lines = data.split(b"\n")
    t = int(lines[0])
    i = 1
    out = []
    for _ in range(t):
        ans, i = solve_maze(lines, i)
        out.append(str(ans))
    if name.endswith(".in"):
        oname = name[:-3] + ".out"
    else:
        oname = name + ".out"
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, oname), "w") as f:
        f.write("\n".join(out) + "\n")


main()
