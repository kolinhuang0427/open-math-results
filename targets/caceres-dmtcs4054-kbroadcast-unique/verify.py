"""Pure-integer verification script for caceres-dmtcs4054-kbroadcast-unique.

Finite computational sanity checks only (zero floats, division, modulo,
exponentiation, bitwise ops, or math imports). Not a formal proof in Lean 4.
"""

import ast
from collections import deque


def build_path(n):
    adj = [[] for _ in range(n)]
    for i in range(n - 1):
        adj[i].append(i + 1)
        adj[i + 1].append(i)
    return adj


def build_Tk(k):
    """Tree T_k from Proposition 11 (p. 15): path u_0..u_{2k} with leaves at
    0, 2k, and odd 0-indexed positions 1, 3, ..., 2k-1 (even 1-indexed)."""
    core = 2 * k + 1
    leaf_hosts = [0] + list(range(1, 2 * k, 2)) + [2 * k]
    n = core + len(leaf_hosts)
    adj = [[] for _ in range(n)]
    for i in range(core - 1):
        adj[i].append(i + 1)
        adj[i + 1].append(i)
    for idx, h in enumerate(leaf_hosts):
        leaf = core + idx
        adj[h].append(leaf)
        adj[leaf].append(h)
    return adj, leaf_hosts


def all_pairs_dist(adj):
    n = len(adj)
    dist = []
    for s in range(n):
        d = [-1] * n
        d[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            du = d[u]
            for w in adj[u]:
                if d[w] == -1:
                    d[w] = du + 1
                    q.append(w)
        assert all(x >= 0 for x in d), "graph not connected"
        dist.append(d)
    return dist


def radius_and_diameter(dist):
    eccs = [max(row) for row in dist]
    return min(eccs), max(eccs), eccs


def is_dominating_kbroadcast(dist, f, k):
    n = len(dist)
    assert len(f) == n
    for v in f:
        assert 0 <= v <= k
    for u in range(n):
        ok = False
        for v in range(n):
            fv = f[v]
            if fv >= 1 and dist[u][v] <= fv:
                ok = True
                break
        if not ok:
            return False
    return True


def has_dominating_kbroadcast_at_most(dist, k, budget):
    """Exhaustive DFS over all f: V -> {0..k} with sum(f) <= budget."""
    n = len(dist)
    cover = []
    for v in range(n):
        row = [[]]
        for r in range(1, k + 1):
            row.append([u for u in range(n) if dist[u][v] <= r])
        cover.append(row)

    covered = [0] * n

    def dfs(start_v, rem_budget, uncov):
        if uncov == 0:
            return True
        if rem_budget == 0:
            return False
        for v in range(start_v, n):
            max_r = rem_budget if rem_budget < k else k
            for r in range(1, max_r + 1):
                newly = []
                for u in cover[v][r]:
                    if covered[u] == 0:
                        covered[u] = 1
                        newly.append(u)
                if newly:
                    if dfs(v + 1, rem_budget - r, uncov - len(newly)):
                        return True
                    for u in newly:
                        covered[u] = 0
        return False

    return dfs(0, budget, n)


def is_twin_free(adj):
    supports = set()
    for nbrs in adj:
        if len(nbrs) == 1:
            s = nbrs[0]
            if s in supports:
                return False
            supports.add(s)
    return True


def ceil_div(num, den):
    """Smallest integer q >= 0 with q * den >= num (pure +, -, *)."""
    assert num >= 0 and den > 0
    q = 0
    while q * den < num:
        q += 1
    return q


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    banned_binops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitXor,
        ast.BitAnd,
    )
    banned_calls = {
        "float",
        "complex",
        "Decimal",
        "Fraction",
        "pow",
        "divmod",
        "round",
        "eval",
        "exec",
        "compile",
        "__import__",
    }
    banned_imports = {"math", "cmath", "fractions", "decimal", "numpy", "scipy", "sympy"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"banned constant {node.value!r} at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, banned_binops):
            raise AssertionError(f"banned binop {type(node.op).__name__} at line {node.lineno}")
        if isinstance(node, ast.AugAssign) and isinstance(node.op, banned_binops):
            raise AssertionError(f"banned augassign {type(node.op).__name__} at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in banned_calls:
            raise AssertionError(f"banned call {node.func.id} at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_imports:
                    raise AssertionError(f"banned import {alias.name}")
        if isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in banned_imports:
                raise AssertionError(f"banned import-from {node.module}")


def main():
    # 1. Exact integer equality without ceiling for t = 1..50
    for t in range(1, 51):
        k = 3 * t + 1
        n = 6 * t + 4
        val = 2 * t + 2
        assert k >= 4
        assert n == 2 * k + 2
        assert (k + 2) * n == 3 * (k + 1) * val
        assert 3 * (val - 1) < n <= 3 * val
    print("CHECK1_EXACT_IDENTITY_OK t=1..50")

    # 2. Explicit BFS radius, diameter, twin-free, and dominating k-broadcast for t = 1..10
    for t in range(1, 11):
        k = 3 * t + 1
        n = 6 * t + 4
        val = 2 * t + 2
        adj = build_path(n)
        dist = all_pairs_dist(adj)
        rad, diam, eccs = radius_and_diameter(dist)
        assert rad == k + 1 and rad > k
        assert diam == 2 * k + 1 and diam > k
        assert eccs[k] == k + 1 and eccs[k + 1] == k + 1
        assert is_twin_free(adj)
        assert max(len(nbrs) for nbrs in adj) == 2

        f = [0] * n
        for j in range(2 * t + 1):
            f[3 * j + 1] = 1
        f[n - 1] = 1
        assert sum(f) == val
        assert is_dominating_kbroadcast(dist, f, k)
        if t == 1:
            # Also verify the alternative weight-4 4-broadcast f(v_3)=f(v_8)=2 on P_10
            f_alt = [0] * n
            f_alt[2] = 2
            f_alt[7] = 2
            assert sum(f_alt) == 4
            assert is_dominating_kbroadcast(dist, f_alt, k)
    print("CHECK2_PATH_CONSTRUCTIONS_OK t=1..10")

    # 3. Exhaustive non-existence below optimal cost on P_10 (k=4) and P_16 (k=7)
    for t in (1, 2):
        k = 3 * t + 1
        n = 6 * t + 4
        val = 2 * t + 2
        dist = all_pairs_dist(build_path(n))
        assert not has_dominating_kbroadcast_at_most(dist, k, val - 1)
    print("CHECK3_EXHAUSTIVE_LOWER_BOUND_OK P10(k=4,cost<=3) P16(k=7,cost<=5)")

    # 4. Proposition 11 trees T_k (k=3,4,5) distinctness and exact gamma_{B_3}(T_3)=5
    for k in (3, 4, 5):
        adj, supports = build_Tk(k)
        n_tk = len(adj)
        assert n_tk == 3 * k + 3
        dist = all_pairs_dist(adj)
        rad, _, _ = radius_and_diameter(dist)
        assert rad == k + 1 and rad > k
        assert max(len(nbrs) for nbrs in adj) == 3
        assert (k + 2) * n_tk == 3 * (k + 1) * (k + 2)
        f = [0] * n_tk
        for s in supports:
            f[s] = 1
        assert sum(f) == k + 2
        assert is_dominating_kbroadcast(dist, f, k)
        if k == 3:
            assert not has_dominating_kbroadcast_at_most(dist, 3, 4)
    print("CHECK4_TK_AND_DISTINCTNESS_OK k=3,4,5 (exhaustive gamma_B3(T3)=5)")

    # 5. Exact path classification over k=3..20, n=2k+2..2k+30
    k_mod1 = set(3 * t + 1 for t in range(1, 10))
    hits = []
    for k in range(3, 21):
        for n in range(2 * k + 2, 2 * k + 31):
            gb = ceil_div(n, 3)
            ub = ceil_div((k + 2) * n, 3 * (k + 1))
            assert gb <= ub
            if gb == ub:
                hits.append((k, n))
                assert n == 2 * k + 2 and k in k_mod1
            else:
                assert not (n == 2 * k + 2 and k in k_mod1)
    assert hits == [(4, 10), (7, 16), (10, 22), (13, 28), (16, 34), (19, 40)]
    print(f"CHECK5_PATH_CLASSIFICATION_OK hits={hits}")

    # 6. AST self-audit
    ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
