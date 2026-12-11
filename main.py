# Minimum spanning tree, exact integer weights (Kruskal).
# Reads the single graph in /input/<id>.in, writes the MST total
# (or -1 when disconnected) to /output/<id>.out. Stdlib only.
import os

def main():
    in_dir = os.environ.get("MST_INPUT_DIR", "/input")
    out_dir = os.environ.get("MST_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    # Sort edge indices by weight only (plain-int comparisons, no tuple tie-break)
    order = sorted(range(len(ws)), key=ws.__getitem__)
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for i in order:
        w = ws[i]
        u = us[i]
        v = vs[i]
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        ru = u
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        rv = v
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break
    ans = total if taken == need else -1
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write(str(ans))
        f.write("\n")

main()
