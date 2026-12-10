"""Minimum spanning tree solver for the MST Blitz bounty.

Reads the single graph file in /input, writes the MST total weight (or -1
when the graph is disconnected) to /output/<same id>.out.

Method: Kruskal.  The input is parsed with C-level primitives
(bytes.split + map(int, ...)).  Edges are ordered by weight by sorting
index positions with the C timsort (comparing plain ints, never tuples,
so heavy weight ties cost nothing extra), and the union-find loop is
inlined over a single parent array holding negative sizes at roots,
with path halving, so the hot path stays in tight Python loops with
only list indexing.  All weights are exact Python ints (never float,
never truncated), so answers past 2**63 stay exact.
"""

import os


def _write(out_dir, name, ans):
    """Write the answer file directly (open + chmod 0644, no tempfile)."""
    os.makedirs(out_dir, exist_ok=True)
    if name.endswith(".in"):
        out_name = name[:-3] + ".out"
    else:
        out_name = name + ".out"
    path = os.path.join(out_dir, out_name)
    with open(path, "wb") as fh:
        fh.write(str(ans).encode("ascii") + b"\n")
    os.chmod(path, 0o644)


def _solve():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    names = [x for x in os.listdir(in_dir) if not x.startswith(".")]
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        raw = fh.read()

    nums = list(map(int, raw.split()))
    n = nums[0]
    m = nums[1]

    if n == 1:
        ans = 0
    elif m < n - 1:
        # Fewer edges than a tree needs (loops included) -> disconnected.
        ans = -1
    else:
        us = nums[2::3]
        vs = nums[3::3]
        # Fast path: a vertex that appears in no edge at all can never
        # join a spanning tree, so the graph is disconnected.  The set
        # operations run in C and cost ~8 ms; when they fire they skip
        # the whole sort + union-find.  (A vertex seen only via loops
        # still counts as seen here; the full Kruskal below then
        # correctly returns -1 for it.)
        seen = set(us)
        seen.update(vs)
        if len(seen) < n:
            ans = -1
            _write(out_dir, name, ans)
            return
        ws = nums[4::3]
        # Order edge indices by weight; comparing plain ints keeps
        # tie-heavy inputs (weights 1/2/3) as cheap as distinct ones.
        order = sorted(range(m), key=ws.__getitem__)

        # Single parent array: par[x] < 0 means x is a root and -par[x]
        # is the component size; otherwise par[x] is the parent.
        par = [-1] * n
        total = 0
        taken = 0
        need = n - 1

        for i in order:
            u = us[i]
            v = vs[i]
            w = ws[i]
            # Find u's root with path halving.
            ru = u
            p = par[ru]
            while p >= 0:
                g = par[p]
                if g >= 0:
                    par[ru] = g
                ru = p
                p = par[ru]
            # Find v's root with path halving.
            rv = v
            p = par[rv]
            while p >= 0:
                g = par[p]
                if g >= 0:
                    par[rv] = g
                rv = p
                p = par[rv]
            if ru != rv:
                # Union by size: the more negative par[] is the bigger
                # component; attach the smaller root under the bigger.
                if par[ru] > par[rv]:
                    ru, rv = rv, ru
                par[ru] += par[rv]
                par[rv] = ru
                total += w
                taken += 1
                if taken == need:
                    break

        ans = total if taken == need else -1

    _write(out_dir, name, ans)


if __name__ == "__main__":
    _solve()
