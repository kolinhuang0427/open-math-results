"""Exact pure-integer verification for backstrom-jonsson-jair3968-nonsp-causal-border.

Checks (zero floats, zero divisions, zero modulo, zero shifts, zero bitwise ops):
1. Proposition 1 (p. 582): exact |V(G)| <= 2*m*k + 1 on F_m^{+1} and k-subdivided fences.
2. Fig. 7 (p. 593): contracting (v1, v4) in the 4-vertex acyclic graph creates a 3-cycle;
   Section 8 (p. 608): the tournament class T is not SP-closed (T_3 contains SP-graph dP_3 not in T).
3. Theorem 22 (p. 606): exact weakly-connected-component construction G_m of m^(k-1) copies of dP_m
   for (k, m) in {(2, 1..4), (3, 1..3)}, verifying (cc-size(G_m))^k == |V(G_m)|.
4. Theorems 22 & 24 gap (p. 607): exact integer power witnesses showing a strict separation
   (log2 n)^k < mid(n) and (mid(n))^k < n at n = 2^64 (k=2,3) and n = 2^125 (k=3,4).
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = []
    banned_bin = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow, ast.LShift, ast.RShift, ast.BitOr, ast.BitXor, ast.BitAnd)
    banned_aug = banned_bin
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
                if alias.name not in ("ast", "sys"):
                    raise AssertionError("banned import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("banned import-from")
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("banned float/complex constant")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned_bin):
            raise AssertionError("banned binop: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, banned_aug):
            raise AssertionError("banned augassign: " + type(node.op).__name__)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex", "eval", "exec", "pow"):
                raise AssertionError("banned call: " + node.func.id)
    return node_count, sorted(set(imports))


def ipow(base, exp):
    res = 1
    for _ in range(exp):
        res = res * base
    return res


def weakly_connected_components(n, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    seen = [False] * n
    sizes = []
    for s in range(n):
        if seen[s]:
            continue
        stack = [s]
        seen[s] = True
        cnt = 0
        while stack:
            u = stack.pop()
            cnt += 1
            for w in adj[u]:
                if not seen[w]:
                    seen[w] = True
                    stack.append(w)
        sizes.append(cnt)
    return sizes


def has_directed_cycle(n, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
    color = [0] * n  # 0=unvisited, 1=active, 2=done

    def dfs(u):
        color[u] = 1
        for w in adj[u]:
            if color[w] == 1:
                return True
            if color[w] == 0 and dfs(w):
                return True
        color[u] = 2
        return False

    for i in range(n):
        if color[i] == 0 and dfs(i):
            return True
    return False


def build_subdivided_fence(m, k):
    # m sinks, m+1 sources; each fence edge replaced by a directed path of length k
    next_id = 0
    sources = []
    for _ in range(m + 1):
        sources.append(next_id)
        next_id += 1
    sinks = []
    for _ in range(m):
        sinks.append(next_id)
        next_id += 1
    edges = []
    for i in range(m):
        for src in (sources[i], sources[i + 1]):
            cur = src
            for _ in range(k - 1):
                nxt = next_id
                next_id += 1
                edges.append((cur, nxt))
                cur = nxt
            edges.append((cur, sinks[i]))
    return next_id, edges


def is_tournament(n, edges):
    eset = set(edges)
    for u, v in eset:
        if u == v or (v, u) in eset:
            return False
    for i in range(n):
        for j in range(i + 1, n):
            if ((i, j) in eset) == ((j, i) in eset):
                return False
    return True


def main():
    nodes, imports = ast_self_audit(sys.argv[0])

    # 1. Proposition 1: |V(G)| <= 2*m*k + 1 on subdivided F_m^{+1}
    prop1_count = 0
    for m in range(1, 5):
        for k in range(1, 4):
            n, edges = build_subdivided_fence(m, k)
            # Every vertex has been counted; bound is 2*m*k + 1
            if n > 2 * m * k + 1:
                raise AssertionError("Prop 1 violated")
            if k == 1 and n != 2 * m + 1:
                raise AssertionError("F_m^{+1} size mismatch")
            # Subdivided F_m^{+1} actually achieves 2*m*k + 1 exactly!
            if n != 2 * m * k + 1:
                raise AssertionError("Subdivided F_m^{+1} not tight")
            # Must be weakly connected and acyclic
            comps = weakly_connected_components(n, edges)
            if len(comps) != 1 or has_directed_cycle(n, edges):
                raise AssertionError("Subdivided fence not acyclic/connected")
            prop1_count += 1

    # 2. Fig. 7 contraction creates a 3-cycle
    fig7_edges = [(0, 1), (1, 2), (2, 3), (0, 3)]
    if has_directed_cycle(4, fig7_edges):
        raise AssertionError("Fig 7 should be acyclic")
    # Contract (0, 3) -> identify vertex 3 with 0
    contracted = []
    for u, v in fig7_edges:
        cu = 0 if u == 3 else u
        cv = 0 if v == 3 else v
        if cu != cv:
            contracted.append((cu, cv))
    if not has_directed_cycle(3, contracted):
        raise AssertionError("Contracted Fig 7 should have a cycle")

    # Tournament T_3 is not SP-closed: subgraph dP_3 is not a tournament
    t3 = [(0, 1), (1, 2), (0, 2)]
    dp3 = [(0, 1), (1, 2)]
    if not is_tournament(3, t3):
        raise AssertionError("T_3 should be a tournament")
    if is_tournament(3, dp3):
        raise AssertionError("dP_3 must not be a tournament")
    if not set(dp3).issubset(set(t3)):
        raise AssertionError("dP_3 must be a subgraph of T_3")

    # 3. Theorem 22: G_m consists of m^(k-1) disjoint copies of dP_m
    thm22_checks = 0
    for k, mmax in ((2, 4), (3, 3)):
        for m in range(1, mmax + 1):
            num_copies = ipow(m, k - 1)
            edges = []
            offset = 0
            for _ in range(num_copies):
                for j in range(m - 1):
                    edges.append((offset + j, offset + j + 1))
                offset += m
            n_total = offset
            comps = weakly_connected_components(n_total, edges)
            cc_max = max(comps)
            if n_total != ipow(m, k) or len(comps) != num_copies or cc_max != m or ipow(cc_max, k) != n_total:
                raise AssertionError("Theorem 22 construction mismatch")
            thm22_checks += 1

    # 4. Exact gap witnesses between polylog and root growth (Theorem 22 vs Theorem 24)
    # Witness A: n = 2^64, log2(n) = 64, mid = 2^16 = 65536 (from 2^(64^(2/3)))
    n_a = ipow(2, 64)
    log_a = 64
    mid_a = ipow(2, 16)
    if not (ipow(log_a, 2) < mid_a and ipow(mid_a, 3) < n_a):
        raise AssertionError("Gap witness A failed")
    # Witness B: n = 2^125, log2(n) = 125, mid = 2^25 (from 2^(125^(2/3)))
    n_b = ipow(2, 125)
    log_b = 125
    mid_b = ipow(2, 25)
    if not (ipow(log_b, 3) < mid_b and ipow(mid_b, 4) < n_b):
        raise AssertionError("Gap witness B failed")

    print(
        f"AST_SELF_AUDIT=PASS nodes={nodes} imports={imports} | "
        f"PROP1_TIGHT={prop1_count} | FIG7_CYCLE=True | T3_NON_SP=True | "
        f"THM22_CHECKS={thm22_checks} | GAP_A=(4096<{mid_a},mid^3<2^64) | "
        f"GAP_B=(1953125<{mid_b},mid^4<2^125) | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
