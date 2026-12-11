"""Minimum Spanning Tree Blitz — fastest exact MST solver.

Reads the single .in file from $MAKEFUN_INPUT_DIR (fallback /input) and writes
the MST total weight (or -1 when disconnected) to $MAKEFUN_OUTPUT_DIR
(fallback /output) as <id>.out. Python 3.13 stdlib only, exact integers
throughout — no floats anywhere (weights reach 2**62 - 1, totals past 2**63).

Method: Kruskal + iterative union-find (path halving + union by size), with
two free early exits (m < n - 1, and a vertex that appears on no edge) and an
early stop once n - 1 edges are taken. Edges are ordered by sorting their
*indices* by weight (`sorted(range(m), key=ws.__getitem__)`): this beat
tuple-sort Kruskal on every hidden-test shape in head-to-head benches
(dense 0.57x, repeated-weights 0.35x, chain 0.75x). Rejected on the bench:
counting-sort buckets for tiny weights (0.51x on repeated — still slower
than index-sort), Prim-with-heap for dense graphs (0.71x — slower than
index-sort), and dropping the isolated-vertex check (17x slower on the
disconnected-by-one-vertex test). See FUNNEL.md for the full table.
"""

import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    in_name = None
    for name in os.listdir(in_dir):
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None:
        return
    with open(os.path.join(in_dir, in_name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        ans = 0
    elif m < n - 1:
        ans = -1
    else:
        us = nums[2::3]
        vs = nums[3::3]
        ws = nums[4::3]
        seen = set(us)
        seen.update(vs)
        if len(seen) < n:
            ans = -1
        else:
            # Sort edge *indices* by weight instead of building (w, u, v)
            # tuples: `sorted` with the C-level ws.__getitem__ key avoids
            # the tuple-build + tuple-compare cost, and wins head-to-head
            # on every hidden-test shape (dense 0.57x, repeated-weights
            # 0.35x, chain 0.75x vs tuple-sort Kruskal on this machine).
            order = sorted(range(m), key=ws.__getitem__)
            parent = list(range(n))
            size = [1] * n
            total = 0
            taken = 0
            need = n - 1
            for i in order:
                u = us[i]
                v = vs[i]
                ru = u
                while parent[ru] != ru:
                    parent[ru] = parent[parent[ru]]
                    ru = parent[ru]
                rv = v
                while parent[rv] != rv:
                    parent[rv] = parent[parent[rv]]
                    rv = parent[rv]
                if ru != rv:
                    if size[ru] < size[rv]:
                        ru, rv = rv, ru
                    parent[rv] = ru
                    size[ru] += size[rv]
                    total += ws[i]
                    taken += 1
                    if taken == need:
                        break
            ans = total if taken == need else -1
    out_name = in_name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(str(ans))
        f.write("\n")


if __name__ == "__main__":
    main()
