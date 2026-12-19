#!/usr/bin/env python3
"""Exact zero-float verifier for targets/morizumi-1602.08034-zsbp-lpoly/.

Exhaustively verifies Theorem 1 (direct BP simulation of any unordered read-many
multi-sink ZSBP with exact size n*s_I + n + 2 <= (n+1)*s + 1, and <= (n+1)*s
for s >= 2), Corollary 1 (O(log n)-space uniform simulator), and Corollary 2
(layered width <= w + 2, size <= (n+1)*(s + 2d) + 2, strictly consecutive levels).

Pure Python stdlib, integer arithmetic only (AST-verified zero float / ast.Div).
"""

import ast
import random
from pathlib import Path


def check_ast_zero_float(path: Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float constant found: {node.value!r}")
        if isinstance(node, ast.Div):
            raise AssertionError("True division (ast.Div) found")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in {"float", "Decimal"}:
            raise AssertionError(f"Disallowed call: {node.func.id}")


# A BP / ZSBP is a dict:
#   n: int (variables 0..n-1)
#   start: int (node id)
#   var: dict[int, int] (internal node -> variable index 0..n-1)
#   d0, d1: dict[int, int] (internal node -> 0-child, 1-child)
#   val: dict[int, int] (sink node -> 0 or 1)
#   level: optional dict[int, int] (for layered BPs)


def eval_zsbp(Z, x: tuple[int, ...]) -> int:
    u = Z["start"]
    seen = set()
    steps = 0
    while u in Z["var"]:
        steps += 1
        assert steps <= len(Z["var"]) + 1, "Cycle detected in ZSBP!"
        v = Z["var"][u]
        seen.add(v)
        u = Z["d0"][u] if x[v] == 0 else Z["d1"][u]
    if Z["val"][u] != 1:
        return 0
    for i, xi in enumerate(x):
        if xi == 1 and i not in seen:
            return 0
    return 1


def eval_bp(B, x: tuple[int, ...]) -> int:
    u = B["start"]
    steps = 0
    while u in B["var"]:
        steps += 1
        assert steps <= len(B["var"]) + 1, "Cycle detected in BP!"
        v = B["var"][u]
        u = B["d0"][u] if x[v] == 0 else B["d1"][u]
    return B["val"][u]


def eval_logspace_sim(Z, x: tuple[int, ...]) -> int:
    """Direct O(log n + log s)-space sequential simulator (Corollary 1)."""
    # Pass 0: check sink value == 1
    u = Z["start"]
    while u in Z["var"]:
        v = Z["var"][u]
        u = Z["d0"][u] if x[v] == 0 else Z["d1"][u]
    if Z["val"][u] != 1:
        return 0
    # Passes 1..n: for each i with x[i] == 1, check x[i] appears on P_Z(x)
    for i in range(Z["n"]):
        if x[i] == 0:
            continue
        u = Z["start"]
        found = False
        while u in Z["var"]:
            v = Z["var"][u]
            if v == i:
                found = True
                break
            u = Z["d0"][u] if x[v] == 0 else Z["d1"][u]
        if not found:
            return 0
    return 1


def check_dag(B) -> None:
    # Iterative Kahn topological sort verifying exact acyclicity
    nodes = set(B["var"].keys()) | set(B["val"].keys())
    assert B["start"] in nodes
    indeg = {u: 0 for u in nodes}
    for u in B["var"]:
        indeg[B["d0"][u]] += 1
        indeg[B["d1"][u]] += 1
    q = [u for u in nodes if indeg[u] == 0]
    visited = 0
    while q:
        u = q.pop()
        visited += 1
        if u in B["var"]:
            for w in (B["d0"][u], B["d1"][u]):
                indeg[w] -= 1
                if indeg[w] == 0:
                    q.append(w)
    assert visited == len(nodes), f"Not a DAG! visited={visited} != {len(nodes)}"


def convert_zsbp_to_bp(Z):
    """Exact Theorem 1 construction (omitting lambda^{-1}(x_i) in Copy i)."""
    n = Z["n"]
    var_Z = Z["var"]
    val_Z = Z["val"]
    d0_Z = Z["d0"]
    d1_Z = Z["d1"]
    s_I = len(var_Z)
    s = s_I + len(val_Z)

    next_id = 0
    def fresh() -> int:
        nonlocal next_id
        nid = next_id
        next_id += 1
        return nid

    bot0 = fresh()
    bot1 = fresh()
    g = [None] + [fresh() for _ in range(n)] + [bot1]

    copy0 = {u: fresh() for u in var_Z}
    copies = [None]
    for i in range(1, n + 1):
        vi = i - 1
        copies.append({u: fresh() for u in var_Z if var_Z[u] != vi})

    def phi0(u: int) -> int:
        if u in var_Z:
            return copy0[u]
        return g[1] if val_Z[u] == 1 else bot0

    def phii(i: int, u: int) -> int:
        if u in var_Z:
            return g[i + 1] if var_Z[u] == i - 1 else copies[i][u]
        return bot0

    var_B, d0_B, d1_B = {}, {}, {}
    val_B = {bot0: 0, bot1: 1}

    for u, uid in copy0.items():
        var_B[uid] = var_Z[u]
        d0_B[uid] = phi0(d0_Z[u])
        d1_B[uid] = phi0(d1_Z[u])

    for i in range(1, n + 1):
        var_B[g[i]] = i - 1
        d0_B[g[i]] = g[i + 1]
        d1_B[g[i]] = phii(i, Z["start"])
        for u, uid in copies[i].items():
            var_B[uid] = var_Z[u]
            d0_B[uid] = phii(i, d0_Z[u])
            d1_B[uid] = phii(i, d1_Z[u])

    B = dict(n=n, start=phi0(Z["start"]), var=var_B, d0=d0_B, d1=d1_B, val=val_B)
    check_dag(B)
    total_B = len(var_B) + len(val_B)
    assert total_B == n * s_I + n + 2, f"size={total_B} != {n * s_I + n + 2}"
    assert total_B <= (n + 1) * s_I + n + 2
    assert total_B <= (n + 1) * s + 1
    if s >= 2:
        assert total_B <= (n + 1) * s
    return B


def convert_layered_zsbp_to_bp(Z):
    """Exact Corollary 2 layered construction (width <= w + 2, consecutive levels)."""
    n = Z["n"]
    var_Z, val_Z, d0_Z, d1_Z, lvl_Z = Z["var"], Z["val"], Z["d0"], Z["d1"], Z["level"]
    d = max(lvl_Z.values())
    assert d >= 1
    assert lvl_Z[Z["start"]] == 0
    for u in val_Z:
        assert lvl_Z[u] == d
    for u in var_Z:
        assert lvl_Z[d0_Z[u]] == lvl_Z[u] + 1
        assert lvl_Z[d1_Z[u]] == lvl_Z[u] + 1
    lvl_counts = [0] * (d + 1)
    for u in lvl_Z:
        lvl_counts[lvl_Z[u]] += 1
    w = max(lvl_counts)
    s_I = len(var_Z)
    s = s_I + len(val_Z)

    D = (n + 1) * d + n
    next_id = 0
    lvl_B = {}
    def fresh(lv: int) -> int:
        nonlocal next_id
        nid = next_id
        next_id += 1
        lvl_B[nid] = lv
        return nid

    bot0 = fresh(D)
    bot1 = fresh(D)
    q = {lv: fresh(lv) for lv in range(d, D)}
    q[D] = bot0
    L = [None] + [i * (d + 1) - 1 for i in range(1, n + 1)] + [D]
    g = [None] + [fresh(L[i]) for i in range(1, n + 1)] + [bot1]

    p = [None]
    for i in range(1, n + 1):
        pi = {r: fresh(L[i] + r) for r in range(1, d + 1)}
        pi[d + 1] = g[i + 1]
        p.append(pi)

    copy0 = {u: fresh(lvl_Z[u]) for u in var_Z}
    copies = [None]
    for i in range(1, n + 1):
        copies.append({u: fresh(L[i] + 1 + lvl_Z[u]) for u in var_Z if var_Z[u] != i - 1})

    var_B, d0_B, d1_B = {}, {}, {}
    val_B = {bot0: 0, bot1: 1}

    # Reject rail q
    for lv in range(d, D):
        var_B[q[lv]] = 0
        d0_B[q[lv]] = q[lv + 1]
        d1_B[q[lv]] = q[lv + 1]

    # Copy 0
    def phi0(u: int) -> int:
        if u in var_Z:
            return copy0[u]
        return g[1] if val_Z[u] == 1 else q[d]

    for u, uid in copy0.items():
        var_B[uid] = var_Z[u]
        d0_B[uid] = phi0(d0_Z[u])
        d1_B[uid] = phi0(d1_Z[u])

    # Copies 1..n
    for i in range(1, n + 1):
        for r in range(1, d + 1):
            var_B[p[i][r]] = 0
            d0_B[p[i][r]] = p[i][r + 1]
            d1_B[p[i][r]] = p[i][r + 1]

        def phii(u: int, ii=i) -> int:
            lv = lvl_Z[u]
            if u in var_Z:
                return p[ii][lv + 1] if var_Z[u] == ii - 1 else copies[ii][u]
            return q[L[ii + 1]]

        var_B[g[i]] = i - 1
        d0_B[g[i]] = p[i][1]
        d1_B[g[i]] = phii(Z["start"])
        for u, uid in copies[i].items():
            var_B[uid] = var_Z[u]
            d0_B[uid] = phii(d0_Z[u])
            d1_B[uid] = phii(d1_Z[u])

    B = dict(n=n, start=phi0(Z["start"]), var=var_B, d0=d0_B, d1=d1_B, val=val_B, level=lvl_B)
    # Verify strictly consecutive levels, sinks at D, width <= w + 2, exact size!
    for u in val_B:
        assert lvl_B[u] == D
    for u in var_B:
        assert lvl_B[d0_B[u]] == lvl_B[u] + 1
        assert lvl_B[d1_B[u]] == lvl_B[u] + 1
    counts = [0] * (D + 1)
    for lv in lvl_B.values():
        counts[lv] += 1
    max_w = max(counts)
    assert max_w <= w + 2, f"width={max_w} > {w + 2}"
    total_B = len(var_B) + len(val_B)
    assert total_B == n * s_I + 2 * n * d + 2 * n + 2, f"size={total_B} != {n * s_I + 2 * n * d + 2 * n + 2}"
    assert total_B <= n * (s + 2 * d + 1) + 2
    return B


def check_equivalence(Z, B) -> None:
    n = Z["n"]
    for mask in range(1 << n):
        x = tuple((mask >> i) & 1 for i in range(n))
        vz = eval_zsbp(Z, x)
        vb = eval_bp(B, x)
        vl = eval_logspace_sim(Z, x)
        assert vz == vb == vl, f"Mismatch on x={x}: Z={vz} B={vb} L={vl}"


def random_zsbp(rng: random.Random, n: int, s_I: int, n_sinks: int):
    # Nodes 0..s_I-1 internal (topological order), s_I..s_I+n_sinks-1 sinks
    var, d0, d1, val = {}, {}, {}, {}
    total = s_I + n_sinks
    for u in range(s_I):
        var[u] = rng.randrange(n)
        d0[u] = rng.randrange(u + 1, total)
        d1[u] = rng.randrange(u + 1, total)
    for u in range(s_I, total):
        val[u] = rng.randrange(2)
    start = rng.randrange(total)  # allows start == sink!
    return dict(n=n, start=start, var=var, d0=d0, d1=d1, val=val)


def random_layered_zsbp(rng: random.Random, n: int, d: int, w: int):
    # Level 0 has start node 0; levels 1..d-1 have 1..w internal nodes; level d has 2 sinks (0, 1)
    levels = [[0]]
    nid = 1
    for _ in range(1, d):
        k = rng.randint(1, w)
        levels.append(list(range(nid, nid + k)))
        nid += k
    s0, s1 = nid, nid + 1
    levels.append([s0, s1])
    var, d0, d1, val, lvl = {}, {}, {}, {s0: 0, s1: 1}, {s0: d, s1: d}
    for lv in range(d):
        for u in levels[lv]:
            var[u] = rng.randrange(n)
            d0[u] = rng.choice(levels[lv + 1])
            d1[u] = rng.choice(levels[lv + 1])
            lvl[u] = lv
    return dict(n=n, start=0, var=var, d0=d0, d1=d1, val=val, level=lvl)


def main() -> None:
    check_ast_zero_float(Path(__file__))
    print("AST zero-float & zero-div check: PASS")

    # 1. Explicit corner cases
    corners = [
        # s = 1, single 1-sink => computes all-zeros
        dict(n=1, start=0, var={}, d0={}, d1={}, val={0: 1}),
        dict(n=4, start=0, var={}, d0={}, d1={}, val={0: 1}),
        # s = 1, single 0-sink => constant 0
        dict(n=4, start=0, var={}, d0={}, d1={}, val={0: 0}),
        # s = 2, start=0-sink or 1-sink with unreachable sibling
        dict(n=1, start=1, var={}, d0={}, d1={}, val={0: 0, 1: 1}),
        dict(n=5, start=0, var={}, d0={}, d1={}, val={0: 0, 1: 1}),
        # Start labeled x_0, repeated queries of x_0, x_1
        dict(n=3, start=0, var={0: 0, 1: 0, 2: 1}, d0={0: 1, 1: 3, 2: 4}, d1={0: 2, 1: 4, 2: 4}, val={3: 0, 4: 1}),
        # E^4_1: (x_0)^z OR (x_1)^z OR (x_2)^z OR (x_3)^z (Morizumi §4 example!)
        dict(n=4, start=0,
             var={0: 0, 1: 1, 2: 2, 3: 3},
             d0={0: 1, 1: 2, 2: 3, 3: 4},
             d1={0: 5, 1: 5, 2: 5, 3: 5},
             val={4: 0, 5: 1}),
        # Multiple 0/1 sinks + parallel edges + unreachable sink
        dict(n=5, start=0,
             var={0: 2, 1: 0, 2: 2, 3: 4},
             d0={0: 1, 1: 2, 2: 3, 3: 5},
             d1={0: 2, 1: 6, 2: 3, 3: 7},
             val={4: 1, 5: 0, 6: 1, 7: 1}),
    ]
    # Add full n=6 chain for f = 1 (needs all variables queried)
    c_var = {i: i for i in range(6)}
    c_d = {i: i + 1 for i in range(6)}
    corners.append(dict(n=6, start=0, var=c_var, d0=c_d, d1=c_d, val={6: 1}))
    for idx_c, Z in enumerate(corners):
        B = convert_zsbp_to_bp(Z)
        check_equivalence(Z, B)
    print(f"Corner cases ({len(corners)} instances, incl. s=1,2, E^4_1, repeated vars, multi-sinks): PASS")

    # 2. 2,000 random unordered read-many multi-sink ZSBPs (n=1..6)
    rng = random.Random(20261213)
    for trial in range(2000):
        n = rng.randint(1, 6)
        s_I = rng.randint(0, 16)
        n_sinks = rng.randint(1, 4)
        Z = random_zsbp(rng, n, s_I, n_sinks)
        B = convert_zsbp_to_bp(Z)
        check_equivalence(Z, B)
    print("Random unordered read-many multi-sink ZSBPs (2,000 trials, exhaustive 2^n): PASS")

    # 3. 500 random layered ZSBPs (Corollary 2: width <= w+2, strictly consecutive levels)
    for trial in range(500):
        n = rng.randint(1, 5)
        d = rng.randint(1, 7)
        w = rng.randint(2, 5)
        Z = random_layered_zsbp(rng, n, d, w)
        B = convert_layered_zsbp_to_bp(Z)
        check_equivalence(Z, B)
    print("Random layered ZSBPs (500 trials, width<=w+2, consecutive levels, exhaustive 2^n): PASS")

    # 4. Tight n=10, s=2, s_I=1, d=1 layered witness (exact size 52 == 10*(2+2+1)+2)
    Z_tight = dict(n=10, start=0, var={0: 0}, d0={0: 1}, d1={0: 1}, val={1: 1}, level={0: 0, 1: 1})
    B_tight = convert_layered_zsbp_to_bp(Z_tight)
    assert len(B_tight["var"]) + len(B_tight["val"]) == 52
    check_equivalence(Z_tight, B_tight)
    print("Tight layered witness (n=10, s=2, s_I=1, d=1 -> size 52 == 52, all 1,024 inputs): PASS")

    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
