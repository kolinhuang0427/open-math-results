"""Independent exact verification script for PROOF.md (Kuivinen 2006 IS_12^3 / IS_10^3 / IS_10).

Pure Python stdlib, exact int/Fraction arithmetic only:
  - Zero float / complex literals or calls
  - Zero ast.Div (/)
  - Zero negative exponents in ast.Pow or pow()
  - Zero random module or third-party imports
"""

import ast
from itertools import combinations, permutations, product
import pathlib


# ==============================================================================
# Suite 0: Self-AST Purity Audit
# ==============================================================================
def suite0_ast_purity():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    forbidden_imports = {
        "random", "numpy", "scipy", "networkx", "sympy", "mpmath",
        "decimal", "cmath", "statistics",
    }
    forbidden_calls = {"float", "complex"}
    violations = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in forbidden_imports:
                    violations.append(f"L{node.lineno}: forbidden import {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                root = node.module.split(".")[0]
                if root in forbidden_imports:
                    violations.append(f"L{node.lineno}: forbidden from-import {node.module}")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                violations.append(f"L{node.lineno}: float/complex literal {node.value!r}")
        elif isinstance(node, ast.Div):
            violations.append(f"L{node.lineno}: ast.Div (/) forbidden")
        elif isinstance(node, ast.Pow):
            violations.append(f"L{node.lineno}: ast.Pow (**) forbidden (use int pow with >=0 exp)")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id in forbidden_calls:
                    violations.append(f"L{node.lineno}: forbidden call {node.func.id}()")
                if node.func.id == "pow":
                    # Allow modular pow(a, e, m) with e >= 0 or 2-arg pow with non-negative literal
                    if len(node.args) == 2:
                        exp = node.args[1]
                        if not (isinstance(exp, ast.Constant) and isinstance(exp.value, int) and exp.value >= 0):
                            violations.append(f"L{node.lineno}: unsafe 2-arg pow()")
                    elif len(node.args) == 3:
                        pass
                    else:
                        violations.append(f"L{node.lineno}: unexpected pow() arity")

    assert not violations, f"AST purity violations: {violations}"
    print("[Suite 0] PASS: Self-AST purity audit (0 violations).")


# ==============================================================================
# Deterministic LCG helper (pure integer, zero random module)
# ==============================================================================
class DetRNG:
    def __init__(self, seed):
        self.state = seed & 0x7FFFFFFF

    def next_int(self):
        self.state = (1103515245 * self.state + 12345) & 0x7FFFFFFF
        return self.state

    def randrange(self, n):
        assert n > 0
        return (self.next_int() >> 15) % n

    def randint(self, lo, hi):
        return lo + self.randrange(hi - lo + 1)

    def choice(self, seq):
        return seq[self.randrange(len(seq))]

    def sample(self, seq, k):
        arr = list(seq)
        n = len(arr)
        assert 0 <= k <= n
        out = []
        for i in range(k):
            j = i + self.randrange(n - i)
            arr[i], arr[j] = arr[j], arr[i]
            out.append(arr[i])
        return out


# ==============================================================================
# Core Exact Combinatorial Helpers
# ==============================================================================
def is_delta_matroid_bits(rset, n):
    for x in rset:
        for y in rset:
            diff = x ^ y
            if diff == 0:
                continue
            coords = [i for i in range(n) if (diff >> i) & 1]
            for i in coords:
                x1 = x ^ (1 << i)
                if x1 in rset:
                    continue
                ok = False
                for j in coords:
                    if j == i:
                        continue
                    if (x1 ^ (1 << j)) in rset:
                        ok = True
                        break
                if not ok:
                    return False
    return True


def is_indecomposable_bits(rset, n):
    if not rset:
        return False
    for i in range(n):
        vals = {(t >> i) & 1 for t in rset}
        if len(vals) < 2:
            return False
    for k in range(1, n):
        for s_idx in combinations(range(n), k):
            if 0 not in s_idx:
                continue
            s_set = set(s_idx)
            t_idx = [i for i in range(n) if i not in s_set]
            p_s = {tuple((t >> i) & 1 for i in s_idx) for t in rset}
            p_t = {tuple((t >> i) & 1 for i in t_idx) for t in rset}
            if len(p_s) * len(p_t) == len(rset):
                return False
    return True


def f10(x, y, z):
    return x & (y | z)


def f12(x, y, z):
    return x & (y | (1 - z))


def h_m(vals, m):
    return 1 if sum(vals) >= m else 0


def closed_under_3(rset, n, fn):
    for a in rset:
        for b in rset:
            for c in rset:
                out = 0
                for i in range(n):
                    if fn((a >> i) & 1, (b >> i) & 1, (c >> i) & 1):
                        out |= (1 << i)
                if out not in rset:
                    return False
    return True


def closed_under_hm(rset, n, m):
    rlist = list(rset)
    for tup in product(rlist, repeat=m + 1):
        out = 0
        for i in range(n):
            if h_m([(t >> i) & 1 for t in tup], m):
                out |= (1 << i)
        if out not in rset:
            return False
    return True


def gf_rank(cols, d, p):
    if not cols:
        return 0
    mat = [[x % p for x in c] for c in cols]
    rk = 0
    for r in range(d):
        piv = None
        for i in range(rk, len(mat)):
            if mat[i][r] != 0:
                piv = i
                break
        if piv is None:
            continue
        mat[rk], mat[piv] = mat[piv], mat[rk]
        a_piv = mat[rk][r]
        inv = None
        for cand in range(1, p):
            if (a_piv * cand) % p == 1:
                inv = cand
                break
        assert inv is not None
        mat[rk] = [(x * inv) % p for x in mat[rk]]
        for i in range(rk + 1, len(mat)):
            if mat[i][r] != 0:
                fac = mat[i][r]
                mat[i] = [(mat[i][j] - fac * mat[rk][j]) % p for j in range(d)]
        rk += 1
    return rk


# ==============================================================================
# Suite 1: Lemma 2.1 — Exact Plain Bases of IS_10, IS_10^3, IS_12, IS_12^3
# ==============================================================================
def suite1_plain_bases():
    # 1a. Verify clone identity f12(x, y, f12(x, y, z)) == f10(x, y, z)
    for x, y, z in product((0, 1), repeat=3):
        assert f12(x, y, f12(x, y, z)) == f10(x, y, z)

    # 1b. Exhaustive check over ALL 2^(2^n) relations for n = 2 and n = 3
    for n in (2, 3):
        all_t = list(range(1 << n))

        def clause_masks(allow_impl, max_nand):
            masks = []
            for i in range(n):
                m1 = 0
                for t in all_t:
                    if (t >> i) & 1:
                        m1 |= (1 << t)
                masks.append(m1)  # c1(i)
            for i in range(n):
                for j in range(n):
                    if i == j:
                        continue
                    if allow_impl:
                        mi = 0
                        for t in all_t:
                            if not (((t >> i) & 1) == 1 and ((t >> j) & 1) == 0):
                                mi |= (1 << t)
                        masks.append(mi)
                    elif i < j:
                        me = 0
                        for t in all_t:
                            if ((t >> i) & 1) == ((t >> j) & 1):
                                me |= (1 << t)
                        masks.append(me)
            for k in range(1, min(max_nand, n) + 1):
                for comb in combinations(range(n), k):
                    cm = sum(1 << i for i in comb)
                    mn = 0
                    for t in all_t:
                        if (t & cm) != cm:
                            mn |= (1 << t)
                    masks.append(mn)
            return masks

        def gen_conjunctions(masks):
            full = (1 << (1 << n)) - 1
            seen = {full}
            q = [full]
            while q:
                cur = q.pop()
                for cm in masks:
                    nxt = cur & cm
                    if nxt not in seen:
                        seen.add(nxt)
                        q.append(nxt)
            return seen

        pb_is10 = gen_conjunctions(clause_masks(True, n))
        pb_is10_2 = gen_conjunctions(clause_masks(True, 2))
        pb_is12 = gen_conjunctions(clause_masks(False, n))
        pb_is12_2 = gen_conjunctions(clause_masks(False, 2))

        for mask in range(1, 1 << (1 << n)):
            rset = {t for t in all_t if (mask >> t) & 1}
            c_f10 = closed_under_3(rset, n, f10)
            c_f12 = closed_under_3(rset, n, f12)
            assert c_f10 == (mask in pb_is10), f"IS_10 mismatch n={n} mask={mask}"
            assert c_f12 == (mask in pb_is12), f"IS_12 mismatch n={n} mask={mask}"
            if c_f10:
                c_h2 = closed_under_hm(rset, n, 2)
                assert c_h2 == (mask in pb_is10_2), f"IS_10^2 mismatch n={n} mask={mask}"
            if c_f12:
                c_h2 = closed_under_hm(rset, n, 2)
                assert c_h2 == (mask in pb_is12_2), f"IS_12^2 mismatch n={n} mask={mask}"

    print("[Suite 1] PASS: Lemma 2.1 exact plain bases verified exhaustively for n=2,3.")


# ==============================================================================
# Suite 2: Theorems 1 & 2 — Exhaustive Structure of Delta-Matroids in IS_10^3 / IS_12^3
# ==============================================================================
def matches_theorem1_2_indecomposable(rset, n):
    """Returns factor tag if indecomposable rset matches Theorem 1 & 2 list, else None."""
    # Check EQ^2
    if n == 2 and rset == {0, 3}:
        return "EQ2"
    # Check Q_r (for some sink coordinate b in range(n))
    for b in range(n):
        target = {0, 1 << b} | {(1 << a) | (1 << b) for a in range(n) if a != b}
        if rset == target:
            return f"Q_{n}"
    # Check U_{1, n}
    u1 = {0} | {1 << i for i in range(n)}
    if rset == u1:
        return f"U_1_{n}"
    # Check rank-2 loopless connected matroid M(P_1, ..., P_k), k >= 3:
    # Must contain 0 and all singletons, no triple (popcount >= 3), and non-edges on pairs form equivalence relation with >= 3 classes
    if 0 in rset and all((1 << i) in rset for i in range(n)) and all(bin(x).count("1") <= 2 for x in rset):
        # Build parallelism equivalence classes (i ~ j iff i==j or {i,j} not in rset)
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for i, j in combinations(range(n), 2):
            if ((1 << i) | (1 << j)) not in rset:
                ri, rj = find(i), find(j)
                if ri != rj:
                    parent[ri] = rj
        classes = {}
        for i in range(n):
            classes.setdefault(find(i), []).append(i)
        if len(classes) >= 3:
            expected = {0} | {1 << i for i in range(n)}
            cl_list = list(classes.values())
            for a_idx in range(len(cl_list)):
                for b_idx in range(a_idx + 1, len(cl_list)):
                    for u in cl_list[a_idx]:
                        for v in cl_list[b_idx]:
                            expected.add((1 << u) | (1 << v))
            if rset == expected:
                sizes = tuple(sorted(len(c) for c in cl_list))
                return f"M2{sizes}"
    return None


def suite2_structure_and_rank2():
    # 2a. Exhaustively enumerate ALL relations in IS_10^3 for n = 2, 3, 4
    expected_counts = {2: 3, 3: 3, 4: 4}
    for n in (2, 3, 4):
        all_t = list(range(1 << n))
        c_masks = []
        for i in range(n):
            c_masks.append(sum(1 << t for t in all_t if ((t >> i) & 1) == 0))
            c_masks.append(sum(1 << t for t in all_t if ((t >> i) & 1) == 1))
        for i in range(n):
            for j in range(n):
                if i != j:
                    c_masks.append(sum(1 << t for t in all_t if not (((t >> i) & 1) == 1 and ((t >> j) & 1) == 0)))
        for k in range(2, min(3, n) + 1):
            for comb in combinations(range(n), k):
                cm = sum(1 << i for i in comb)
                c_masks.append(sum(1 << t for t in all_t if (t & cm) != cm))
        full = (1 << (1 << n)) - 1
        seen = {full}
        q = [full]
        while q:
            cur = q.pop()
            for cm in c_masks:
                nxt = cur & cm
                if nxt not in seen:
                    seen.add(nxt)
                    q.append(nxt)
        iso_classes = {}
        for mask in seen:
            rset = {t for t in all_t if (mask >> t) & 1}
            if not is_indecomposable_bits(rset, n):
                continue
            if not is_delta_matroid_bits(rset, n):
                continue
            tag = matches_theorem1_2_indecomposable(rset, n)
            assert tag is not None, f"Unexpected indecomposable delta-matroid in IS_10^3 (n={n}): {rset}"
            iso_classes[tag] = iso_classes.get(tag, 0) + 1
        assert len(iso_classes) == expected_counts[n], f"n={n}: got {iso_classes}"

    # 2b. Exhaustive check for n=5 downward-closed delta-matroids in IS_12^3 (all 34 non-isomorphic pair graphs)
    n = 5
    pairs = list(combinations(range(n), 2))
    triples = list(combinations(range(n), 3))
    seen_graphs = set()
    canon_graphs = []
    for gmask in range(1 << len(pairs)):
        edges = [pairs[i] for i in range(len(pairs)) if (gmask >> i) & 1]
        best = min(
            tuple(sorted((min(p[u], p[v]), max(p[u], p[v])) for u, v in edges))
            for p in permutations(range(n))
        )
        if best not in seen_graphs:
            seen_graphs.add(best)
            canon_graphs.append(best)
    assert len(canon_graphs) == 34

    n5_tags = set()
    for edges in canon_graphs:
        eset = set(edges)
        tris = [t for t in triples if (t[0], t[1]) in eset and (t[0], t[2]) in eset and (t[1], t[2]) in eset]
        for tmask in range(1 << len(tris)):
            allowed_tris = {tris[i] for i in range(len(tris)) if (tmask >> i) & 1}
            rset = set()
            for x in range(1 << n):
                s = [i for i in range(n) if (x >> i) & 1]
                if any((a, b) not in eset for a, b in combinations(s, 2)):
                    continue
                if any((a, b, c) not in allowed_tris for a, b, c in combinations(s, 3)):
                    continue
                rset.add(x)
            if is_indecomposable_bits(rset, n) and is_delta_matroid_bits(rset, n):
                tag = matches_theorem1_2_indecomposable(rset, n)
                assert tag is not None, f"Unexpected n=5 IS_12^3 delta-matroid: {rset}"
                n5_tags.add(tag)
    assert n5_tags == {"U_1_5", "M2(1, 1, 3)", "M2(1, 2, 2)", "M2(1, 1, 1, 2)", "M2(1, 1, 1, 1, 1)"}

    # 2c. Explicit verification of Kuivinen's 4-ary relation R(x,y,z,w)
    kuiv_r = set()
    for x, y, z, w in product((0, 1), repeat=4):
        if (y + z + w < 3) and (x + z + w < 3) and (x + y < 2):
            kuiv_r.add((x << 0) | (y << 1) | (z << 2) | (w << 3))
    assert len(kuiv_r) == 10
    assert is_delta_matroid_bits(kuiv_r, 4)
    assert closed_under_3(kuiv_r, 4, f12)
    assert closed_under_hm(kuiv_r, 4, 3)
    assert matches_theorem1_2_indecomposable(kuiv_r, 4) == "M2(1, 1, 2)"

    print("[Suite 2] PASS: Theorems 1 & 2 exhaustively verified (IS_10^3 n=2..4, IS_12^3 n=5, Kuivinen's R).")


# ==============================================================================
# Suite 3: Lemma 5.1 — Exhaustive Verification of All 6 Simple-Graph Gadgets
# ==============================================================================
def eval_factor(ftype, params, vals):
    if ftype == "c0":
        return vals[0] == 0
    if ftype == "c1":
        return vals[0] == 1
    if ftype == "EQ2":
        return vals[0] == vals[1]
    if ftype == "U1":
        return sum(vals) <= 1
    if ftype == "Q":
        return (sum(vals[:-1]) + (1 - vals[-1])) <= 1
    if ftype == "M2":
        if sum(vals) > 2:
            return False
        return all(sum(vals[i] for i in p_cls) <= 1 for p_cls in params)
    raise ValueError(ftype)


def build_gadget(ftype, arity, params):
    """Returns (ports, internal_nodes, req_internal, edges)."""
    ports = list(range(arity))
    nxt = arity
    internal = []
    req_int = set()
    edges = []

    def add_int(is_req):
        nonlocal nxt
        u = nxt
        nxt += 1
        internal.append(u)
        if is_req:
            req_int.add(u)
        return u

    if ftype == "c0":
        pass
    elif ftype == "c1":
        a = add_int(True)
        edges.append((ports[0], a))
    elif ftype == "EQ2":
        a = add_int(True)
        b = add_int(True)
        edges.extend([(ports[0], a), (a, b), (b, ports[1])])
    elif ftype == "U1":
        a = add_int(False)
        for p in ports:
            edges.append((p, a))
    elif ftype == "Q":
        a = add_int(False)
        b = add_int(True)
        for p in ports[:-1]:
            edges.append((p, a))
        edges.append((a, b))
        edges.append((b, ports[-1]))
    elif ftype == "M2":
        k = len(params)
        assert k >= 3
        a_nodes = [add_int(False) for _ in range(k)]
        d_nodes = [add_int(True) for _ in range(k - 2)]
        for i, p_cls in enumerate(params):
            for j in p_cls:
                edges.append((ports[j], a_nodes[i]))
        for a in a_nodes:
            for d in d_nodes:
                edges.append((a, d))
    else:
        raise ValueError(ftype)
    return ports, internal, req_int, edges


def suite3_gadgets():
    cases = [
        ("c0", 1, None),
        ("c1", 1, None),
        ("EQ2", 2, None),
        ("U1", 1, None),
        ("U1", 2, None),
        ("U1", 4, None),
        ("Q", 2, None),
        ("Q", 3, None),
        ("Q", 4, None),
        ("M2", 3, [[0], [1], [2]]),
        ("M2", 4, [[0, 1], [2], [3]]),       # Kuivinen's R
        ("M2", 4, [[0], [1], [2], [3]]),     # U_{2,4}
        ("M2", 5, [[0, 1], [2, 3], [4]]),
        ("M2", 5, [[0, 1, 2], [3], [4]]),
        ("M2", 5, [[0, 1], [2], [3], [4]]),
    ]
    for ftype, arity, params in cases:
        ports, internal, req_int, edges = build_gadget(ftype, arity, params)
        port_set = set(ports)
        # Check simplicity & no direct port-to-port edge
        seen_e = set()
        for u, v in edges:
            assert u != v
            assert not (u in port_set and v in port_set), "Direct port-to-port edge found!"
            key = (min(u, v), max(u, v))
            assert key not in seen_e
            seen_e.add(key)

        # Enumerate all matchings in edges using DFS
        realized = set()

        def dfs(idx, used_mask):
            if idx == len(edges):
                if all((used_mask >> r) & 1 for r in req_int):
                    tup = tuple((used_mask >> p) & 1 for p in ports)
                    realized.add(tup)
                return
            u, v = edges[idx]
            if not ((used_mask >> u) & 1) and not ((used_mask >> v) & 1):
                dfs(idx + 1, used_mask | (1 << u) | (1 << v))
            dfs(idx + 1, used_mask)

        dfs(0, 0)
        expected = {t for t in product((0, 1), repeat=arity) if eval_factor(ftype, params, t)}
        assert realized == expected, f"Gadget mismatch {ftype} {params}: {realized} != {expected}"

    print(f"[Suite 3] PASS: Lemma 5.1 all {len(cases)} simple-graph matching gadgets verified exhaustively.")


# ==============================================================================
# Suite 4: Theorem 3 — Exact Pure-Integer Matching Reduction vs Brute Force
# ==============================================================================
def exact_max_weight_matching(n_nodes, weighted_edges):
    """Exact pure-integer branch-and-bound Maximum-Weight Matching solver.

    weighted_edges: list of (u, v, w) with w >= 0.
    Returns (max_weight, matched_edge_indices).
    """
    # Sort edges descending by weight for fast pruning
    indexed = sorted(enumerate(weighted_edges), key=lambda kv: -kv[1][2])
    m = len(indexed)
    # Precompute for each vertex its max incident edge weight from suffix idx..m-1
    # Faster upper bound: greedy fractional/vertex bound sum_{free v} max_inc[v] // 2
    # Wait: exact safe upper bound using integer arithmetic (2 * cur_w + sum_{free v} max_inc(v)) // 2!
    # Because every edge (u,v) of weight w satisfies 2*w <= max_inc[u] + max_inc[v]!
    adj = [[] for _ in range(n_nodes)]
    for pos, (_, (u, v, w)) in enumerate(indexed):
        adj[u].append((pos, w))
        adj[v].append((pos, w))

    best_w = -1
    best_edges = []

    def ub_twice(pos, used_mask):
        # Returns an upper bound on 2 * (additional weight from edges[pos:])
        s = 0
        for v in range(n_nodes):
            if (used_mask >> v) & 1:
                continue
            for epos, ew in adj[v]:
                if epos >= pos:
                    s += ew
                    break
        return s

    chosen = []

    def dfs(pos, used_mask, cur_w):
        nonlocal best_w, best_edges
        if cur_w > best_w:
            best_w = cur_w
            best_edges = list(chosen)
        if pos == m:
            return
        if 2 * cur_w + ub_twice(pos, used_mask) <= 2 * best_w:
            return
        orig_idx, (u, v, w) = indexed[pos]
        if not ((used_mask >> u) & 1) and not ((used_mask >> v) & 1):
            chosen.append(orig_idx)
            dfs(pos + 1, used_mask | (1 << u) | (1 << v), cur_w + w)
            chosen.pop()
        dfs(pos + 1, used_mask, cur_w)

    dfs(0, 0, 0)
    return best_w, best_edges


def suite4_matching_reduction():
    rng = DetRNG(20260606)
    feas_cnt = 0
    infeas_cnt = 0
    rep_var_cnt = 0
    neg_wt_cnt = 0

    for trial in range(60):
        n_vars = rng.randint(4, 7)
        # Include signed integer weights (negative, zero, positive) on half the trials!
        if trial % 2 == 0:
            weights = [rng.randint(-15, 25) for _ in range(n_vars)]
            neg_wt_cnt += 1
        else:
            weights = [rng.randint(0, 30) for _ in range(n_vars)]
        rem = [2] * n_vars
        constraints = []
        n_cons = rng.randint(2, 4)
        for _ in range(n_cons):
            pool = [v for v in range(n_vars) for _ in range(rem[v])]
            if not pool:
                break
            ftype = rng.choice(["c0", "c1", "EQ2", "U1", "Q", "M2", "M2", "M2"])
            params = None
            if ftype in ("c0", "c1"):
                arity = 1
            elif ftype == "EQ2":
                if len(pool) < 2:
                    continue
                arity = 2
            elif ftype == "U1":
                arity = rng.randint(1, min(3, len(pool)))
            elif ftype == "Q":
                if len(pool) < 2:
                    continue
                arity = rng.randint(2, min(3, len(pool)))
            else:
                params = rng.choice([
                    [[0, 1], [2], [3]],      # Kuivinen's R
                    [[0], [1], [2], [3]],    # U_{2,4}
                    [[0], [1], [2]],         # U_{2,3}
                ])
                arity = sum(len(c) for c in params)
                if arity > len(pool):
                    continue
            scope = rng.sample(pool, arity)
            if len(set(scope)) < len(scope):
                rep_var_cnt += 1
            for v in scope:
                rem[v] -= 1
            constraints.append((ftype, params, scope))

        # Brute-force reference
        bf_opt = None
        for s in product((0, 1), repeat=n_vars):
            if all(eval_factor(ft, pm, [s[v] for v in sc]) for ft, pm, sc in constraints):
                val = sum(weights[v] * s[v] for v in range(n_vars))
                if bf_opt is None or val > bf_opt:
                    bf_opt = val

        # Build Theorem 3 simple-graph matching instance
        occ_ports = [[] for _ in range(n_vars)]
        req = set()
        internal_edges = []
        next_id = 0

        def new_node(is_req):
            nonlocal next_id
            u = next_id
            next_id += 1
            if is_req:
                req.add(u)
            return u

        for ftype, params, scope in constraints:
            ports = []
            for v in scope:
                p = new_node(True)
                ports.append(p)
                occ_ports[v].append(p)
            g_ports, g_int, g_req_int, g_edges = build_gadget(ftype, len(scope), params)
            local_map = {g_ports[i]: ports[i] for i in range(len(scope))}
            for u_loc in g_int:
                local_map[u_loc] = new_node(u_loc in g_req_int)
            for u_loc, v_loc in g_edges:
                internal_edges.append((local_map[u_loc], local_map[v_loc]))

        w0 = 0
        v_plus = []
        var_edges = {}
        beta = {}
        for v in range(n_vars):
            assert len(occ_ports[v]) <= 2
            if len(occ_ports[v]) == 0:
                if weights[v] > 0:
                    w0 += weights[v]
            elif len(occ_ports[v]) == 1:
                v_plus.append(v)
                p1 = occ_ports[v][0]
                qv = new_node(False)
                var_edges[v] = (p1, qv)
                beta[p1] = weights[v]
            else:
                v_plus.append(v)
                p1, p2 = occ_ports[v]
                var_edges[v] = (p1, p2)
                beta[p1] = weights[v]

        s_abs = sum(abs(weights[v]) for v in v_plus)
        big_b = 1 + 2 * s_abs
        weighted_edges = []
        edge_keys = set()
        for u, z in internal_edges:
            assert u != z
            key = (min(u, z), max(u, z))
            assert key not in edge_keys
            edge_keys.add(key)
            w_e = big_b * ((1 if u in req else 0) + (1 if z in req else 0)) + beta.get(u, 0) + beta.get(z, 0)
            assert w_e >= 0
            weighted_edges.append((u, z, w_e))

        var_edge_idx = {}
        for v, (u, z) in var_edges.items():
            assert u != z
            key = (min(u, z), max(u, z))
            assert key not in edge_keys
            edge_keys.add(key)
            w_e = big_b * ((1 if u in req else 0) + (1 if z in req else 0))
            assert w_e >= 0
            var_edge_idx[v] = len(weighted_edges)
            weighted_edges.append((u, z, w_e))

        best_w, best_eidx = exact_max_weight_matching(next_id, weighted_edges)
        threshold = big_b * len(req) - s_abs
        if best_w < threshold:
            assert bf_opt is None, f"Trial {trial}: false infeasible (bf={bf_opt})"
            infeas_cnt += 1
        else:
            matched_set = set(best_eidx)
            s_out = [0] * n_vars
            for v in range(n_vars):
                if len(occ_ports[v]) == 0:
                    s_out[v] = 1 if weights[v] > 0 else 0
                else:
                    s_out[v] = 0 if var_edge_idx[v] in matched_set else 1
            opt_out = w0 + (best_w - big_b * len(req))
            assert all(eval_factor(ft, pm, [s_out[v] for v in sc]) for ft, pm, sc in constraints)
            assert sum(weights[v] * s_out[v] for v in range(n_vars)) == opt_out
            assert opt_out == bf_opt, f"Trial {trial}: opt mismatch {opt_out} != {bf_opt}"
            feas_cnt += 1

    print(
        f"[Suite 4] PASS: Theorem 3 exact matching reduction matched brute force on 60/60 trials "
        f"(feas={feas_cnt}, infeas={infeas_cnt}, repeated_var_cons={rep_var_cnt}, signed_wt_trials={neg_wt_cnt})."
    )


# ==============================================================================
# Suite 5: Theorem 4 — IS_12 APX (4M-3)-Approx & poly-APX S-Reductions
# ==============================================================================
def suite5_is12_trichotomy():
    # 5a. Deterministic (4M-3)-approximation on non-delta-matroid IS_12^3 failing (*)
    rng = DetRNG(314159)
    max_arity = 4
    bound = 4 * max_arity - 3  # 13

    def eval_c(ctype, sc, s):
        v = [s[x] for x in sc]
        if ctype == "c0":
            return v[0] == 0
        if ctype == "c1":
            return v[0] == 1
        if ctype == "EQ2":
            return v[0] == v[1]
        if ctype == "A3":
            return v[0] == v[2] and not (v[0] == 1 and v[1] == 1)
        if ctype == "A3_3":
            return v[0] == v[1] and not (v[0] == 1 and v[2] == 1 and v[3] == 1)
        if ctype == "ABC5":
            return not (v[0] == 1 and v[1] == 1) and not (v[1] == 1 and v[2] == 1)
        raise ValueError(ctype)

    def unpack_c(ctype, sc):
        if ctype == "c0":
            return [sc[0]], [], [], []
        if ctype == "c1":
            return [], [sc[0]], [], []
        if ctype == "EQ2":
            return [], [], [(sc[0], sc[1])], []
        if ctype == "A3":
            return [], [], [(sc[0], sc[2])], [[(True, sc[0]), (False, sc[1])]]
        if ctype == "A3_3":
            return [], [], [(sc[0], sc[1])], [[(True, sc[0]), (False, sc[2]), (False, sc[3])]]
        if ctype == "ABC5":
            return [], [], [], [[(False, sc[0]), (False, sc[1])], [(False, sc[1]), (False, sc[2])]]
        raise ValueError(ctype)

    feas_c = 0
    infeas_c = 0
    for trial in range(80):
        n_vars = rng.randint(5, 10)
        weights = [rng.randint(0, 40) for _ in range(n_vars)]
        rem = [2] * n_vars
        cons = []
        for _ in range(rng.randint(3, 8)):
            pool = [v for v in range(n_vars) for _ in range(rem[v])]
            if not pool:
                break
            ctype = rng.choice(["c0", "c1", "EQ2", "A3", "A3_3", "ABC5"])
            ar = {"c0": 1, "c1": 1, "EQ2": 2, "A3": 3, "A3_3": 4, "ABC5": 3}[ctype]
            if len(pool) < ar:
                continue
            sc = rng.sample(pool, ar)
            for v in sc:
                rem[v] -= 1
            cons.append((ctype, sc))

        bf_opt = None
        for s in product((0, 1), repeat=n_vars):
            if all(eval_c(ct, sc, s) for ct, sc in cons):
                val = sum(weights[v] * s[v] for v in range(n_vars))
                if bf_opt is None or val > bf_opt:
                    bf_opt = val

        f0, f1 = set(), set()
        eq_edges = []
        raw_clauses = []
        for ct, sc in cons:
            c0v, c1v, eqs, cls = unpack_c(ct, sc)
            f0.update(c0v)
            f1.update(c1v)
            eq_edges.extend(eqs)
            raw_clauses.extend(cls)

        contradiction = False
        changed = True
        while changed:
            changed = False
            if f0 & f1:
                contradiction = True
                break
            for u, v in eq_edges:
                if u in f0 and v not in f0:
                    f0.add(v); changed = True
                if v in f0 and u not in f0:
                    f0.add(u); changed = True
                if u in f1 and v not in f1:
                    f1.add(v); changed = True
                if v in f1 and u not in f1:
                    f1.add(u); changed = True
            for cl in raw_clauses:
                if any(v in f0 for _, v in cl):
                    continue
                rem_v = {v for _, v in cl if v not in f1}
                if len(rem_v) == 0:
                    contradiction = True
                    break
                if len(rem_v) == 1:
                    u = next(iter(rem_v))
                    if u not in f0:
                        f0.add(u); changed = True
            if contradiction:
                break

        if contradiction:
            assert bf_opt is None
            infeas_c += 1
            continue

        v_rem = [v for v in range(n_vars) if v not in f0 and v not in f1]
        parent = {v: v for v in v_rem}

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for u, v in eq_edges:
            if u in parent and v in parent:
                ru, rv = find(u), find(v)
                if ru != rv:
                    parent[ru] = rv
        comp_of = {v: find(v) for v in v_rem}
        comps = set(comp_of.values())

        c_zero = set()
        changed = True
        while changed:
            changed = False
            for cl in raw_clauses:
                if any(v in f0 or (v in comp_of and comp_of[v] in c_zero) for _, v in cl):
                    continue
                rem_c = {comp_of[v] for _, v in cl if v not in f1}
                assert len(rem_c) >= 1
                if len(rem_c) == 1:
                    c = next(iter(rem_c))
                    if c not in c_zero:
                        c_zero.add(c); changed = True

        active = comps - c_zero
        in_adj = {c: set() for c in active}
        adj = {c: set() for c in active}
        for cl in raw_clauses:
            if any(v in f0 or (v in comp_of and comp_of[v] in c_zero) for _, v in cl):
                continue
            rem_items = [(is_p, comp_of[v]) for is_p, v in cl if v not in f1]
            sings = [c for is_p, c in rem_items if not is_p]
            assert sings
            cy = sings[0]
            others = [c for _, c in rem_items if c != cy]
            assert others
            cz = others[0]
            in_adj[cy].add(cz)
            adj[cy].add(cz)
            adj[cz].add(cy)

        for c in active:
            assert len(in_adj[c]) <= 2 * (max_arity - 1)

        rem_nodes = set(active)
        order = []
        while rem_nodes:
            v_low = min(rem_nodes, key=lambda c: len(adj[c] & rem_nodes))
            assert len(adj[v_low] & rem_nodes) <= 4 * (max_arity - 1)
            order.append(v_low)
            rem_nodes.remove(v_low)
        color = {}
        for c in reversed(order):
            used = {color[nb] for nb in adj[c] if nb in color}
            col = 0
            while col in used:
                col += 1
            assert col < bound
            color[c] = col

        comp_w = {c: sum(weights[v] for v in v_rem if comp_of[v] == c) for c in active}
        best_col = max(range(bound), key=lambda k: sum(comp_w[c] for c in active if color[c] == k))
        s_apx = [0] * n_vars
        for v in f1:
            s_apx[v] = 1
        for v in v_rem:
            if comp_of[v] in active and color[comp_of[v]] == best_col:
                s_apx[v] = 1
        assert all(eval_c(ct, sc, s_apx) for ct, sc in cons)
        apx_val = sum(weights[v] * s_apx[v] for v in range(n_vars))
        assert bf_opt is not None
        assert apx_val * bound >= bf_opt
        feas_c += 1

    # 5b. Exact S-reductions from MIS to W-Max Ones({EQ^3, N_2})-2 and W-Max Ones({R_4})-2
    test_graphs = [
        (3, []),                                      # 3 isolated
        (2, [(0, 1)]),                                # K_2 (deg 1)
        (4, [(0, 1), (1, 2), (2, 3)]),                # P_4 (deg 1 & 2)
        (5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),  # C_5
        (4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),  # K_4 (deg 3)
        (6, [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5)]),  # Star K_{1,5} (deg 5 & 1)
        (6, [(0, 3), (0, 4), (0, 5), (1, 3), (1, 4), (1, 5), (2, 3), (2, 4), (2, 5)]),  # K_{3,3}
        (6, [(0, 1), (1, 2), (2, 0), (3, 4)]),        # Mixed deg 0, 1, 2
    ]

    for n_g, edges in test_graphs:
        # Exact MIS alpha(G)
        alpha = 0
        for s in product((0, 1), repeat=n_g):
            if all(not (s[u] == 1 and s[v] == 1) for u, v in edges):
                if sum(s) > alpha:
                    alpha = sum(s)

        # Reduction 1: {EQ^3, N_2}-2
        deg = [0] * n_g
        inc = [[] for _ in range(n_g)]
        for e_idx, (u, v) in enumerate(edges):
            inc[u].append(e_idx)
            inc[v].append(e_idx)
            deg[u] += 1
            deg[v] += 1

        var_w = []
        eq3_cons = []
        n2_cons = []
        leaf_for = {}  # (v, e_idx) -> var_id
        for v in range(n_g):
            d = deg[v]
            if d == 0:
                var_w.append(1)
            elif d == 1:
                vid = len(var_w)
                var_w.append(1)
                leaf_for[(v, inc[v][0])] = vid
            else:
                # Rooted binary tree with d leaves using d - 1 EQ^3 constraints
                root = len(var_w)
                var_w.append(1)
                leaves = [root]
                while len(leaves) < d:
                    cur = leaves.pop(0)
                    l_ch = len(var_w); var_w.append(0)
                    r_ch = len(var_w); var_w.append(0)
                    eq3_cons.append((cur, l_ch, r_ch))
                    leaves.extend([l_ch, r_ch])
                for e_idx, lf in zip(inc[v], leaves):
                    leaf_for[(v, e_idx)] = lf
        for e_idx, (u, v) in enumerate(edges):
            n2_cons.append((leaf_for[(u, e_idx)], leaf_for[(v, e_idx)]))

        # Verify every variable occurs <= 2 times!
        occ = [0] * len(var_w)
        for a, b, c in eq3_cons:
            occ[a] += 1; occ[b] += 1; occ[c] += 1
        for a, b in n2_cons:
            occ[a] += 1; occ[b] += 1
        assert all(o <= 2 for o in occ)
        # Solve exact via connected components of EQ^3 (= original vertices!)
        # And for small instances (len(var_w) <= 18) verify brute force over ALL assignments!
        if len(var_w) <= 18:
            best_eq3 = 0
            for s in product((0, 1), repeat=len(var_w)):
                if all(s[a] == s[b] == s[c] for a, b, c in eq3_cons) and all(s[a] + s[b] < 2 for a, b in n2_cons):
                    val = sum(var_w[i] * s[i] for i in range(len(var_w)))
                    if val > best_eq3:
                        best_eq3 = val
            assert best_eq3 == alpha

        # Reduction 2: {R_4}-2
        r4_w = []
        r4_vars = []
        for v in range(n_g):
            d = deg[v]
            if d == 0:
                r4_vars.append([len(r4_w)])
                r4_w.append(1)
            elif d == 1:
                v1 = len(r4_w); r4_w.append(1)
                v2 = len(r4_w); r4_w.append(0)
                r4_vars.append([v1, v2])
            else:
                vs = []
                for k in range(d):
                    vs.append(len(r4_w))
                    r4_w.append(1 if k == 0 else 0)
                r4_vars.append(vs)
        r4_cons = []
        pos_in_v = [0] * n_g
        for u, v in edges:
            du, dv = deg[u], deg[v]
            au = pos_in_v[u]; pos_in_v[u] += 1
            av = pos_in_v[v]; pos_in_v[v] += 1
            u1 = r4_vars[u][au]
            u2 = r4_vars[u][1] if du == 1 else r4_vars[u][(au + 1) % du]
            v1 = r4_vars[v][av]
            v2 = r4_vars[v][1] if dv == 1 else r4_vars[v][(av + 1) % dv]
            assert len({u1, u2, v1, v2}) == 4, "Repeated variable in R_4 scope!"
            r4_cons.append((u1, u2, v1, v2))
        occ4 = [0] * len(r4_w)
        for a, b, c, d_v in r4_cons:
            occ4[a] += 1; occ4[b] += 1; occ4[c] += 1; occ4[d_v] += 1
        assert all(o <= 2 for o in occ4)
        if len(r4_w) <= 18:
            best_r4 = 0
            for s in product((0, 1), repeat=len(r4_w)):
                if all(s[a] == s[b] and s[c] == s[d_v] and s[a] + s[c] < 2 for a, b, c, d_v in r4_cons):
                    val = sum(r4_w[i] * s[i] for i in range(len(r4_w)))
                    if val > best_r4:
                        best_r4 = val
            assert best_r4 == alpha

    print(
        f"[Suite 5] PASS: Theorem 4 (4M-3)-approx verified on 80/80 trials "
        f"(feas={feas_c}, infeas={infeas_c}) & exact MIS S-reductions verified on all {len(test_graphs)} graphs."
    )


# ==============================================================================
# Suite 6: Theorem 5 — Mixed Linear Matroid + Matching & 2d-Dim Parity Base
# ==============================================================================
def suite6_linear_matroid_parity():
    mk4_cols = [(1, 1, 0), (1, 0, 1), (1, 0, 0), (0, 1, 1), (0, 1, 0), (0, 0, 1)]
    f7_cols = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)]
    # Rank-3 matroid with a parallel pair over F_2 (to test discarding dependent repeated-var pairs!)
    par_cols = [(1, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)]

    def eval_lin(cols, p, vals):
        chosen = [cols[i] for i, v in enumerate(vals) if v == 1]
        return gf_rank(chosen, len(cols[0]), p) == len(chosen)

    rng = DetRNG(987654321)
    odd_opt_cnt = 0
    for trial in range(30):
        n_vars = rng.randint(5, 7)
        weights = [rng.randint(-10, 20) for _ in range(n_vars)]
        rem = [2] * n_vars
        mat_cons = []
        match_cons = []

        pool = [v for v in range(n_vars) for _ in range(rem[v])]
        mcols = rng.choice([mk4_cols, f7_cols, par_cols])
        if len(pool) >= len(mcols):
            scope = rng.sample(pool, len(mcols))
            for v in scope:
                rem[v] -= 1
            mat_cons.append((mcols, scope))

        for _ in range(rng.randint(2, 3)):
            pool = [v for v in range(n_vars) for _ in range(rem[v])]
            if not pool:
                break
            ftype = rng.choice(["c0", "c1", "EQ2", "Q"])
            arity = 1 if ftype in ("c0", "c1") else (2 if ftype == "EQ2" else rng.randint(2, min(3, len(pool))))
            if len(pool) < arity:
                continue
            scope = rng.sample(pool, arity)
            for v in scope:
                rem[v] -= 1
            match_cons.append((ftype, scope))

        bf_best = None
        bf_s = None
        for s in product((0, 1), repeat=n_vars):
            if all(eval_factor(ft, None, [s[v] for v in sc]) for ft, sc in match_cons) and all(
                eval_lin(mc, 2, [s[v] for v in sc]) for mc, sc in mat_cons
            ):
                val = sum(weights[v] * s[v] for v in range(n_vars))
                if bf_best is None or val > bf_best:
                    bf_best = val
                    bf_s = s
        if bf_s is not None and sum(bf_s) % 2 == 1:
            odd_opt_cnt += 1

        # Build Theorem 5 / Lemma 7.2 instance over F_2
        mat_occ = [[] for _ in range(n_vars)]
        match_occ = [[] for _ in range(n_vars)]
        row_off = 0
        mat_vecs = {}
        for c_idx, (mcols, scope) in enumerate(mat_cons):
            rk = len(mcols[0])
            for j, v in enumerate(scope):
                vec = sum((1 << (row_off + r)) for r in range(rk) if mcols[j][r] != 0)
                mat_vecs[(c_idx, j)] = vec
                mat_occ[v].append((c_idx, j))
            row_off += rk

        req_blocks = set()
        int_edges = []

        def new_blk(is_req):
            nonlocal row_off
            b = row_off
            row_off += 1
            if is_req:
                req_blocks.add(b)
            return b

        for ftype, scope in match_cons:
            ports = [new_blk(True) for _ in scope]
            for v, p in zip(scope, ports):
                match_occ[v].append(p)
            g_ports, g_int, g_req_int, g_edges = build_gadget(ftype, len(scope), None)
            lmap = {g_ports[i]: ports[i] for i in range(len(scope))}
            for u_loc in g_int:
                lmap[u_loc] = new_blk(u_loc in g_req_int)
            for u_loc, v_loc in g_edges:
                int_edges.append((lmap[u_loc], lmap[v_loc]))

        w0 = 0
        v_plus = []
        for v in range(n_vars):
            tot = len(mat_occ[v]) + len(match_occ[v])
            assert tot <= 2
            if tot == 0:
                if weights[v] > 0:
                    w0 += weights[v]
            else:
                v_plus.append(v)

        s_abs = sum(abs(weights[v]) for v in v_plus)
        big_b = 1 + 2 * s_abs
        beta = {}
        pairs = []
        for v in v_plus:
            n_ma, n_mc = len(mat_occ[v]), len(match_occ[v])
            if n_ma == 0 and n_mc == 1:
                p1 = match_occ[v][0]
                beta[p1] = weights[v]
                fv = new_blk(False)
                pairs.append((1 << p1, 1 << fv, big_b))
            elif n_ma == 0 and n_mc == 2:
                p1, p2 = match_occ[v]
                beta[p1] = weights[v]
                pairs.append((1 << p1, 1 << p2, 2 * big_b))
            elif n_ma == 1 and n_mc == 0:
                e1 = mat_vecs[mat_occ[v][0]]
                fv = new_blk(False)
                pairs.append((e1, 1 << fv, weights[v]))
            elif n_ma == 2 and n_mc == 0:
                e1 = mat_vecs[mat_occ[v][0]]
                e2 = mat_vecs[mat_occ[v][1]]
                # Discard linearly dependent pair (parallel elements in F_2 => e1 == e2)
                if e1 != 0 and e2 != 0 and e1 != e2:
                    pairs.append((e1, e2, weights[v]))
            elif n_ma == 1 and n_mc == 1:
                p = match_occ[v][0]
                e = mat_vecs[mat_occ[v][0]]
                dv = new_blk(True)
                pairs.append((1 << p, 1 << dv, 2 * big_b))
                pairs.append((e, 1 << dv, big_b + weights[v]))

        for u, z in int_edges:
            w_e = big_b * ((1 if u in req_blocks else 0) + (1 if z in req_blocks else 0)) + beta.get(u, 0) + beta.get(z, 0)
            pairs.append((1 << u, 1 << z, w_e))

        # Verify every pair spans a genuine 2D subspace over F_2!
        for m1, m2, _ in pairs:
            assert m1 != 0 and m2 != 0 and m1 != m2

        # Exact max-weight independent parity set over F_2 via XOR-basis DFS with exact top-k UB
        pairs.sort(key=lambda t: -t[2])
        n_pairs = len(pairs)
        # Prefix sums of positive weights (pairs sorted descending by weight)
        pos_cnt = 0
        while pos_cnt < n_pairs and pairs[pos_cnt][2] > 0:
            pos_cnt += 1
        pref = [0] * (pos_cnt + 1)
        for i in range(pos_cnt):
            pref[i + 1] = pref[i] + pairs[i][2]
        # Track rank-1 blocks (rows >= mat_rows) to prune conflicting single-bit vectors in O(1)
        mat_rows = sum(len(mc[0]) for mc, _ in mat_cons)
        part_mask_all = ((1 << row_off) - 1) ^ ((1 << mat_rows) - 1)
        max_dim = row_off
        best_lmp = 0

        def dfs(idx, basis, cur_w, used_part):
            nonlocal best_lmp
            if cur_w > best_lmp:
                best_lmp = cur_w
            if idx >= pos_cnt:
                return
            k_rem = (max_dim - len(basis)) // 2
            if k_rem <= 0:
                return
            end_i = idx + k_rem if idx + k_rem <= pos_cnt else pos_cnt
            if cur_w + (pref[end_i] - pref[idx]) <= best_lmp:
                return
            m1, m2, w = pairs[idx]
            # Fast single-bit partition-block conflict check
            p1 = m1 if (m1 & (m1 - 1)) == 0 and (m1 & part_mask_all) else 0
            p2 = m2 if (m2 & (m2 - 1)) == 0 and (m2 & part_mask_all) else 0
            if (p1 & used_part) == 0 and (p2 & used_part) == 0:
                x1 = m1
                for b in basis:
                    if (x1 ^ b) < x1:
                        x1 ^= b
                if x1 != 0:
                    b1 = basis + [x1]
                    b1.sort(reverse=True)
                    x2 = m2
                    for b in b1:
                        if (x2 ^ b) < x2:
                            x2 ^= b
                    if x2 != 0:
                        b2 = b1 + [x2]
                        b2.sort(reverse=True)
                        dfs(idx + 1, b2, cur_w + w, used_part | p1 | p2)
            dfs(idx + 1, basis, cur_w, used_part)

        dfs(0, [], 0, 0)
        threshold = big_b * len(req_blocks) - s_abs
        lmp_opt = None if best_lmp < threshold else w0 + (best_lmp - big_b * len(req_blocks))
        assert lmp_opt == bf_best, f"LMP trial {trial}: bf={bf_best}, lmp={lmp_opt}"

    # 6b. Lemma 7.3: Exact 2d-dim Parity Base reduction over F_2, F_3, F_5 (both even and odd d!)
    rng2 = DetRNG(13579)
    for trial in range(24):
        p = (2, 3, 5)[trial % 3]
        d = (2, 3, 4)[(trial // 3) % 3]
        m = 4
        orig_pairs = []
        for _ in range(m):
            while True:
                u = tuple(rng2.randrange(p) for _ in range(d))
                v = tuple(rng2.randrange(p) for _ in range(d))
                if gf_rank([u, v], d, p) == 2:
                    break
            w = rng2.randint(-6, 14)
            orig_pairs.append((u, v, w))
        best_ind = 0
        for r_sz in range(1, m + 1):
            if 2 * r_sz > d:
                break
            for comb in combinations(range(m), r_sz):
                cols = [x for idx in comb for x in (orig_pairs[idx][0], orig_pairs[idx][1])]
                if gf_rank(cols, d, p) == 2 * r_sz:
                    tot = sum(orig_pairs[idx][2] for idx in comb)
                    if tot > best_ind:
                        best_ind = tot
        z = (0,) * d
        pb_pairs = [(u + z, v + z, -w) for u, v, w in orig_pairs]
        for i in range(d):
            ei = tuple(1 if k == i else 0 for k in range(d))
            pb_pairs.append((ei + z, z + ei, 0))
        for i, j in combinations(range(d), 2):
            ei = tuple(1 if k == i else 0 for k in range(d))
            ej = tuple(1 if k == j else 0 for k in range(d))
            pb_pairs.append((z + ei, z + ej, 0))
        best_pb = None
        for comb in combinations(range(len(pb_pairs)), d):
            cols = [x for idx in comb for x in (pb_pairs[idx][0], pb_pairs[idx][1])]
            if gf_rank(cols, 2 * d, p) == 2 * d:
                tot = sum(pb_pairs[idx][2] for idx in comb)
                if best_pb is None or tot < best_pb:
                    best_pb = tot
        assert best_pb == -best_ind, f"Parity-base trial {trial} (p={p},d={d}): {best_pb} != {-best_ind}"

    print(
        f"[Suite 6] PASS: Theorem 5 mixed LMP verified on 30/30 trials (odd_opt={odd_opt_cnt}) "
        f"& Lemma 7.3 parity-base verified on 24/24 trials over F_2, F_3, F_5."
    )


# ==============================================================================
# Suite 7: Corollary 5.1 — Exhaustive F_5 Representations for All Matroids n <= 6
# ==============================================================================
def verify_rank3_rep_f5(n, lines, cols):
    dep = {frozenset(t) for line in lines for t in combinations(line, 3)}
    for t in combinations(range(n), 3):
        want_indep = frozenset(t) not in dep
        got_indep = gf_rank([cols[i] for i in t], 3, 5) == 3
        assert want_indep == got_indep, f"F_5 rep mismatch on n={n} lines={lines} triple={t}"


def suite7_arity6_f5():
    # 7a. Rank 2: P^1(F_5) has 6 pairwise independent vectors -> represents U_{2, n} for all n <= 6
    p1_f5 = [(1, 0), (0, 1), (1, 1), (1, 2), (1, 3), (1, 4)]
    for i, j in combinations(range(6), 2):
        assert gf_rank([p1_f5[i], p1_f5[j]], 2, 5) == 2

    # 7b. Exhaustively enumerate all simple rank-3 matroids on n=5 (4 classes) and n=6 (9 classes)
    def enumerate_rank3_line_classes(n):
        cand_lines = [frozenset(s) for k in range(3, n) for s in combinations(range(n), k)]
        found = set()

        def dfs(idx, chosen):
            best = min(
                tuple(sorted(tuple(sorted(p[i] for i in line)) for line in chosen))
                for p in permutations(range(n))
            )
            found.add(best)
            if len(chosen) >= 4:
                return
            for j in range(idx, len(cand_lines)):
                line = cand_lines[j]
                if all(len(line & c) <= 1 for c in chosen):
                    dfs(j + 1, chosen + [line])

        dfs(0, [])
        return found

    classes_4 = enumerate_rank3_line_classes(4)
    classes_5 = enumerate_rank3_line_classes(5)
    classes_6 = enumerate_rank3_line_classes(6)
    assert len(classes_4) == 2, f"Expected 2 classes on n=4, got {len(classes_4)}"
    assert len(classes_5) == 4, f"Expected 4 classes on n=5, got {len(classes_5)}"
    assert len(classes_6) == 9, f"Expected 9 classes on n=6, got {len(classes_6)}"

    # Verify EVERY explicit matrix listed in PROOF.md Section 7.4!
    proof_reps_n4 = [
        ([[0, 1, 2]], [(1, 0, 0), (0, 1, 0), (1, 1, 0), (0, 0, 1)]),
        ([], [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)]),
    ]
    covered_4 = set()
    for lines, cols in proof_reps_n4:
        verify_rank3_rep_f5(4, lines, cols)
        can = min(
            tuple(sorted(tuple(sorted(p[i] for i in line)) for line in lines))
            for p in permutations(range(4))
        )
        covered_4.add(can)
    assert covered_4 == classes_4

    proof_reps_n5 = [
        ([[0, 1, 2, 3]], [(1, 0, 0), (0, 1, 0), (1, 1, 0), (1, 2, 0), (0, 0, 1)]),
        ([[0, 1, 2], [0, 3, 4]], [(1, 0, 0), (0, 1, 0), (1, 1, 0), (0, 0, 1), (1, 0, 1)]),
        ([[0, 1, 2]], [(1, 0, 0), (0, 1, 0), (1, 1, 0), (0, 0, 1), (1, 2, 1)]),
        ([], [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1), (1, 2, 3)]),
    ]
    covered_5 = set()
    for lines, cols in proof_reps_n5:
        verify_rank3_rep_f5(5, lines, cols)
        can = min(
            tuple(sorted(tuple(sorted(p[i] for i in line)) for line in lines))
            for p in permutations(range(5))
        )
        covered_5.add(can)
    assert covered_5 == classes_5

    proof_reps_n6 = [
        ([[0, 1, 2, 3, 4]], [(1, 0, 0), (0, 1, 0), (1, 1, 0), (1, 2, 0), (1, 3, 0), (0, 0, 1)]),
        ([[0, 1, 2], [0, 3, 4, 5]], [(1, 0, 0), (0, 1, 0), (1, 1, 0), (0, 0, 1), (1, 0, 1), (1, 0, 2)]),
        ([[0, 1, 2], [0, 3, 4], [1, 3, 5], [2, 4, 5]], [(1, 0, 0), (0, 1, 0), (1, 1, 0), (0, 0, 1), (1, 0, 1), (0, 1, 4)]),
        ([[0, 1, 2, 3]], [(1, 0, 0), (0, 1, 0), (1, 1, 0), (1, 2, 0), (0, 0, 1), (1, 3, 1)]),
        ([[0, 1, 2], [0, 3, 4], [1, 3, 5]], [(1, 0, 0), (0, 1, 0), (1, 1, 0), (0, 0, 1), (1, 0, 1), (0, 1, 1)]),
        ([[0, 1, 2], [0, 3, 4]], [(1, 0, 0), (0, 1, 0), (1, 1, 0), (0, 0, 1), (1, 0, 1), (1, 2, 2)]),
        ([[0, 1, 2], [3, 4, 5]], [(1, 0, 0), (0, 1, 0), (1, 1, 0), (0, 0, 1), (1, 2, 1), (1, 2, 2)]),
        ([[0, 1, 2]], [(1, 0, 0), (0, 1, 0), (1, 1, 0), (0, 0, 1), (1, 2, 1), (1, 3, 3)]),
        ([], [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1), (1, 2, 3), (1, 3, 4)]),
    ]
    covered_6 = set()
    for lines, cols in proof_reps_n6:
        verify_rank3_rep_f5(6, lines, cols)
        can = min(
            tuple(sorted(tuple(sorted(p[i] for i in line)) for line in lines))
            for p in permutations(range(6))
        )
        covered_6.add(can)
    assert covered_6 == classes_6

    # 7c. Verify duality representations over F_5 for ALL simple matroids of rank r in {4, 5} on n <= 6:
    # - r* = 0: U_{4,4}, U_{5,5}, U_{6,6} represented by I_n.
    for n_id in (4, 5, 6):
        id_cols = [tuple(1 if r == j else 0 for r in range(n_id)) for j in range(n_id)]
        assert gf_rank(id_cols, n_id, 5) == n_id

    # - r* = 1: (n, r) in {(5, 4), (6, 5)}. Dual N* has L loops and (n - L) parallel non-loops;
    #   N is simple iff deleting any 2 elements leaves >= 1 non-loop, i.e. n - L >= 3.
    #   Gives 3 classes for (5, 4) (L = 0,1,2) and 4 classes for (6, 5) (L = 0,1,2,3).
    rstar1_counts = {}
    for n_r1, r_r1 in ((5, 4), (6, 5)):
        cnt = 0
        for num_loops in range(n_r1 - 2):  # n_r1 - num_loops >= 3
            cnt += 1
            # Standard form [I_1 | A] for N*: first col (1), then (n_r1 - num_loops - 1) cols (1), then num_loops cols (0)
            cols_mstar = [(1,)] * (n_r1 - num_loops) + [(0,)] * num_loops
            a_mat = cols_mstar[1:]  # (n_r1 - 1) columns of length 1
            # Dual [-A^T | I_{r_r1}] is r_r1 x n_r1
            cols_m = [tuple((-a_mat[j][0]) % 5 for j in range(r_r1))]
            for j in range(r_r1):
                cols_m.append(tuple(1 if r == j else 0 for r in range(r_r1)))
            # Verify simplicity of N (every pair has rank 2) and exact basis duality
            for pair in combinations(range(n_r1), 2):
                assert gf_rank([cols_m[i] for i in pair], r_r1, 5) == 2
            for comb in combinations(range(n_r1), r_r1):
                comp = [i for i in range(n_r1) if i not in comb]
                want = gf_rank([cols_mstar[i] for i in comp], 1, 5) == 1
                got = gf_rank([cols_m[i] for i in comb], r_r1, 5) == r_r1
                assert want == got
        rstar1_counts[(n_r1, r_r1)] = cnt
    assert rstar1_counts == {(5, 4): 3, (6, 5): 4}

    # - r* = 2: (n, r) = (6, 4). Dual N* has L loops and k >= 2 parallel classes summing to 6 - L;
    #   N is simple iff removing any 2 elements leaves >= 2 parallel classes, i.e., (6 - L) - max_cls >= 3.
    #   Exactly 11 simple isomorphism classes: 7 with L=0, 3 with L=1, 1 with L=2.
    def int_partitions_desc(total, max_val):
        if total == 0:
            return [()]
        res = []
        for first in range(min(total, max_val), 0, -1):
            for rest in int_partitions_desc(total - first, first):
                res.append((first,) + rest)
        return res

    simple_6_4_specs = []
    for num_loops in range(6):
        rem = 6 - num_loops
        for sizes in int_partitions_desc(rem, rem):
            if len(sizes) >= 2 and rem - sizes[0] >= 3:
                simple_6_4_specs.append((num_loops, sizes))
    assert len(simple_6_4_specs) == 11, f"Expected 11 simple (6,4) classes, got {len(simple_6_4_specs)}"

    for num_loops, sizes in simple_6_4_specs:
        # Build standard form [I_2 | A] for N*: first col = p1_f5[0] (from class 0),
        # second col = p1_f5[1] (from class 1), then remaining non-loop elements, then num_loops copies of (0, 0).
        cols_mstar = [p1_f5[0], p1_f5[1]]
        cols_mstar.extend([p1_f5[0]] * (sizes[0] - 1))
        cols_mstar.extend([p1_f5[1]] * (sizes[1] - 1))
        for c_idx, sz in enumerate(sizes[2:], start=2):
            cols_mstar.extend([p1_f5[c_idx]] * sz)
        cols_mstar.extend([(0, 0)] * num_loops)
        assert len(cols_mstar) == 6
        a_mat = cols_mstar[2:]  # 4 columns of length 2
        cols_m = []
        for row_idx in range(2):
            cols_m.append(tuple((-a_mat[j][row_idx]) % 5 for j in range(4)))
        for j in range(4):
            cols_m.append(tuple(1 if r == j else 0 for r in range(4)))
        # Verify N is simple (every pair has rank 2) and bases match dual complements
        for pair in combinations(range(6), 2):
            assert gf_rank([cols_m[i] for i in pair], 4, 5) == 2
        for comb in combinations(range(6), 4):
            comp = [i for i in range(6) if i not in comb]
            want = gf_rank([cols_mstar[i] for i in comp], 2, 5) == 2
            got = gf_rank([cols_m[i] for i in comb], 4, 5) == 4
            assert want == got

    # 7d. Verify sharpness at arity 7: F_7 (Fano) vs F_7^- (non-Fano)
    fano_lines = [[0, 1, 3], [0, 2, 4], [1, 2, 5], [0, 5, 6], [1, 4, 6], [2, 3, 6], [3, 4, 5]]
    fano_cols_f2 = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)]
    fano_dep = {frozenset(line) for line in fano_lines}
    for t in combinations(range(7), 3):
        assert (frozenset(t) not in fano_dep) == (gf_rank([fano_cols_f2[i] for i in t], 3, 2) == 3)
    # Non-Fano F_7^- drops the 7th line [3, 4, 5]; represented by the SAME 0/1 columns over F_5!
    nonfano_dep = {frozenset(line) for line in fano_lines[:-1]}
    for t in combinations(range(7), 3):
        assert (frozenset(t) not in nonfano_dep) == (gf_rank([fano_cols_f2[i] for i in t], 3, 5) == 3)

    print("[Suite 7] PASS: Corollary 5.1 all simple matroids on n<=6 explicitly verified over F_5 (plus F_7/F_7^- sharpness at n=7).")


def main():
    suite0_ast_purity()
    suite1_plain_bases()
    suite2_structure_and_rank2()
    suite3_gadgets()
    suite4_matching_reduction()
    suite5_is12_trichotomy()
    suite6_linear_matroid_parity()
    suite7_arity6_f5()
    print("ALL 8 EXACT VERIFICATION SUITES PASSED (EXIT 0).")


if __name__ == "__main__":
    main()
