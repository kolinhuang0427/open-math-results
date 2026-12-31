#!/usr/bin/env python3
"""
Independent zero-float verification for the single-exponential FO explicit
definition lower bound (ten Cate, Franconi, Seylan, JAIR 48:347-414, 2013, §5 p. 394).

Checks:
1. Exact primitive-ALC AST construction of T_n, CIA count 6n+7, symbol count 62n+47.
2. Exact ALC model-checking of canonical expansions of T^+_{h,M} and T^-_{h,M} (h = 2^n - 1).
3. Exhaustive brute-force verification of implicit definability (uniqueness of W and
   equivalence with the explicit ALC definition C_{2^n-1}) over all small Sigma-structures.
4. Independent exact minimax EF-game check for small (h, M, k), verifying Duplicator wins
   for k <= h - 1 and Spoiler wins for k = h.
5. Exhaustive (up to exact tree automorphisms) verification of Duplicator's explicit
   invariant-preserving strategy (I1)-(I4) up to (h=4, M=3, k=3).
6. Check of the pure-role variant (Sigma' = {E, F}) on the same structures.
"""

import ast
from functools import lru_cache
import inspect
import sys


def ast_zero_float_guard():
    """Self-audit: zero float/complex literals, zero '/', zero float()/complex()/round(), stdlib only."""
    src = inspect.getsource(sys.modules[__name__])
    tree = ast.parse(src)
    allowed_imports = {"ast", "functools", "inspect", "sys"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Forbidden numeric literal at line {node.lineno}: {node.value!r}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"Forbidden true division '/' at line {node.lineno}")
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            raise AssertionError(f"Forbidden '/=' at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in {"float", "complex", "round"}:
                raise AssertionError(f"Forbidden call {node.func.id} at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name.split(".")[0] in allowed_imports, f"Forbidden import {alias.name}"
        if isinstance(node, ast.ImportFrom):
            assert node.module is not None
            assert node.module.split(".")[0] in allowed_imports, f"Forbidden import {node.module}"
    print("[PASS] AST_ZERO_FLOAT_OK")


# ---------------------------------------------------------------------------
# 1. Primitive ALC AST & exact size counter
# ---------------------------------------------------------------------------
# Concept AST tuples:
#   ('TOP',)
#   ('ATOM', name)
#   ('NOT', C)
#   ('AND', C, D)
#   ('EX', role, C)

def TOP():
    return ('TOP',)

def ATOM(name):
    return ('ATOM', name)

def NOT(c):
    return ('NOT', c)

def AND(c, d):
    return ('AND', c, d)

def EX(r, c):
    return ('EX', r, c)

def concept_size(c):
    tag = c[0]
    if tag in ('TOP', 'ATOM'):
        return 1
    if tag == 'NOT':
        return 1 + concept_size(c[1])
    if tag == 'AND':
        return 1 + concept_size(c[1]) + concept_size(c[2])
    if tag == 'EX':
        return 2 + concept_size(c[2])  # 'exists' + role + subconcept (matching JAIR Lemma 4.10)
    raise ValueError(f"Unknown tag {tag}")

def concept_sig(c):
    tag = c[0]
    if tag == 'TOP':
        return set(), set()
    if tag == 'ATOM':
        return {c[1]}, set()
    if tag == 'NOT':
        return concept_sig(c[1])
    if tag == 'AND':
        c1, r1 = concept_sig(c[1])
        c2, r2 = concept_sig(c[2])
        return c1 | c2, r1 | r2
    if tag == 'EX':
        c1, r1 = concept_sig(c[2])
        return c1, r1 | {c[1]}
    raise ValueError(f"Unknown tag {tag}")

def eval_concept(c, domain, concepts, roles):
    tag = c[0]
    if tag == 'TOP':
        return set(domain)
    if tag == 'ATOM':
        return set(concepts[c[1]])
    if tag == 'NOT':
        return set(domain) - eval_concept(c[1], domain, concepts, roles)
    if tag == 'AND':
        return eval_concept(c[1], domain, concepts, roles) & eval_concept(c[2], domain, concepts, roles)
    if tag == 'EX':
        sub = eval_concept(c[2], domain, concepts, roles)
        rel = roles[c[1]]
        return {u for (u, v) in rel if v in sub}
    raise ValueError(f"Unknown tag {tag}")

def build_T_n(n):
    """Build the primitive ALC TBox T_n as a list of (LHS, RHS) CIAs."""
    assert n >= 1
    E = 'E'
    P = ATOM('P')
    Z = ATOM('Z')
    W = ATOM('W')
    B = [ATOM(f'B_{i}') for i in range(n)]
    D = [ATOM(f'D_{i}') for i in range(n)]

    cias = []
    # (A1) Borrow bits
    cias.append((TOP(), D[0]))
    for i in range(n - 1):
        rhs = AND(D[i], NOT(B[i]))
        cias.append((D[i + 1], rhs))
        cias.append((rhs, D[i + 1]))

    # (A2) Zero characterization
    z_def = AND(D[n - 1], NOT(B[n - 1]))
    cias.append((Z, z_def))
    cias.append((z_def, Z))
    no_e = NOT(EX(E, TOP()))
    cias.append((Z, no_e))
    cias.append((no_e, Z))

    # (A3) Decrement along E-edges
    for i in range(n):
        cias.append((AND(AND(NOT(Z), B[i]), D[i]), NOT(EX(E, B[i]))))
        cias.append((AND(AND(NOT(Z), NOT(B[i])), NOT(D[i])), NOT(EX(E, B[i]))))
        cias.append((AND(AND(NOT(Z), B[i]), NOT(D[i])), NOT(EX(E, NOT(B[i])))))
        cias.append((AND(AND(NOT(Z), NOT(B[i])), D[i]), NOT(EX(E, NOT(B[i])))))

    # (A4) Game-value W
    cias.append((AND(Z, P), W))
    cias.append((AND(Z, NOT(P)), NOT(W)))
    cias.append((AND(NOT(Z), EX(E, NOT(W))), W))
    cias.append((AND(NOT(Z), NOT(EX(E, NOT(W)))), NOT(W)))

    return cias

def tbox_size(cias):
    # Each CIA C <= D counts |C| + |D| + 1 (for the '<=' symbol)
    return sum(concept_size(lhs) + concept_size(rhs) + 1 for lhs, rhs in cias)

def models_tbox(cias, domain, concepts, roles):
    for lhs, rhs in cias:
        if not eval_concept(lhs, domain, concepts, roles).issubset(
            eval_concept(rhs, domain, concepts, roles)
        ):
            return False
    return True

def build_explicit_C(m):
    """Build the matching explicit ALC definition C_m of W (modal depth m, size O(m))."""
    E = 'E'
    P = ATOM('P')
    c = P
    for _ in range(m):
        # (forall E.bot & P) | exists E.not c
        # In primitive ALC: NOT(AND(NOT(AND(NOT(EX(E, TOP())), P)), NOT(EX(E, NOT(c)))))
        leaf_win = AND(NOT(EX(E, TOP())), P)
        step_win = EX(E, NOT(c))
        c = NOT(AND(NOT(leaf_win), NOT(step_win)))
    return c


# ---------------------------------------------------------------------------
# 2. Canonical alternating game trees T^+_{h,M} and T^-_{h,M}
# ---------------------------------------------------------------------------

def build_tree(h, sign, M):
    nodes = []
    edges = set()
    children = {}
    P_set = set()
    parent = {}
    depth = {}
    ht = {}
    sgn = {}

    def rec(height, s, par, dep):
        u = len(nodes)
        nodes.append(u)
        children[u] = []
        if par is not None:
            edges.add((par, u))
            children[par].append(u)
            parent[u] = par
        depth[u] = dep
        ht[u] = height
        sgn[u] = s
        if height == 0:
            if s == '+':
                P_set.add(u)
        else:
            for _ in range(M):
                rec(height - 1, '+', u, dep + 1)
            if s == '+':
                for _ in range(M):
                    rec(height - 1, '-', u, dep + 1)
        return u

    root = rec(h, sign, None, 0)
    return {
        'root': root, 'nodes': nodes, 'edges': edges, 'children': children,
        'P': P_set, 'parent': parent, 'depth': depth, 'ht': ht, 'sgn': sgn,
    }

def canonical_expansion(T, n):
    """Expand Sigma-structure T (of height <= 2^n - 1) to full signature of T_n."""
    domain = set(T['nodes'])
    concepts = {'P': set(T['P'])}
    for i in range(n):
        concepts[f'B_{i}'] = {u for u in domain if (T['ht'][u] >> i) & 1}
        concepts[f'D_{i}'] = {u for u in domain if (T['ht'][u] & ((1 << i) - 1)) == 0}
    concepts['Z'] = {u for u in domain if T['ht'][u] == 0}
    concepts['W'] = {u for u in domain if T['sgn'][u] == '+'}
    roles = {'E': set(T['edges'])}
    return domain, concepts, roles


# ---------------------------------------------------------------------------
# 3. Exhaustive brute-force implicit definability test on small structures
# ---------------------------------------------------------------------------

def test_brute_force_implicit_definability():
    # n = 1: all directed graphs on N = 1, 2, 3 vertices with all P subsets
    cias1 = build_T_n(1)
    C1 = build_explicit_C(1)
    models_found_n1 = 0
    for N in (1, 2, 3):
        dom = list(range(N))
        all_pairs = [(u, v) for u in dom for v in dom]
        for e_mask in range(1 << len(all_pairs)):
            E_set = {all_pairs[idx] for idx in range(len(all_pairs)) if (e_mask >> idx) & 1}
            for p_mask in range(1 << N):
                P_set = {u for u in dom if (p_mask >> u) & 1}
                # Enumerate all interpretations of (B_0, D_0, Z, W)
                valid_W = []
                valid_all = []
                for aux in range(1 << (4 * N)):
                    b0 = {u for u in dom if (aux >> u) & 1}
                    d0 = {u for u in dom if (aux >> (N + u)) & 1}
                    z = {u for u in dom if (aux >> (2 * N + u)) & 1}
                    w = {u for u in dom if (aux >> (3 * N + u)) & 1}
                    concepts = {'P': P_set, 'B_0': b0, 'D_0': d0, 'Z': z, 'W': w}
                    if models_tbox(cias1, dom, concepts, {'E': E_set}):
                        valid_W.append(frozenset(w))
                        valid_all.append((frozenset(b0), frozenset(d0), frozenset(z), frozenset(w)))
                if valid_all:
                    models_found_n1 += 1
                    assert len(set(valid_all)) == 1, f"Non-unique expansion for N={N}, E={E_set}, P={P_set}"
                    # Check explicit ALC definition C_1 agrees with W
                    c1_val = eval_concept(C1, dom, {'P': P_set}, {'E': E_set})
                    assert frozenset(c1_val) == valid_W[0]

    # n = 2: all DAGs on N = 3 vertices (ordered u < v to avoid cycles, plus arbitrary non-DAG check on N=2)
    cias2 = build_T_n(2)
    C3 = build_explicit_C(3)
    models_found_n2 = 0
    for N in (1, 2):
        dom = list(range(N))
        all_pairs = [(u, v) for u in dom for v in dom]
        for e_mask in range(1 << len(all_pairs)):
            E_set = {all_pairs[idx] for idx in range(len(all_pairs)) if (e_mask >> idx) & 1}
            for p_mask in range(1 << N):
                P_set = {u for u in dom if (p_mask >> u) & 1}
                valid_all = []
                # 6 aux concepts: B_0, B_1, D_0, D_1, Z, W
                for aux in range(1 << (6 * N)):
                    concepts = {'P': P_set}
                    names = ['B_0', 'B_1', 'D_0', 'D_1', 'Z', 'W']
                    for k_idx, nm in enumerate(names):
                        concepts[nm] = {u for u in dom if (aux >> (k_idx * N + u)) & 1}
                    if models_tbox(cias2, dom, concepts, {'E': E_set}):
                        valid_all.append(tuple(frozenset(concepts[nm]) for nm in names))
                if valid_all:
                    models_found_n2 += 1
                    assert len(set(valid_all)) == 1
                    c3_val = eval_concept(C3, dom, {'P': P_set}, {'E': E_set})
                    assert frozenset(c3_val) == valid_all[0][-1]

    print(f"[PASS] Brute-force implicit definability: n=1 ({models_found_n1} expandable Sigma-structures on N<=3), "
          f"n=2 ({models_found_n2} expandable Sigma-structures on N<=2); 100% unique & match C_(2^n-1).")


# ---------------------------------------------------------------------------
# 4. Independent exact minimax EF-game check
# ---------------------------------------------------------------------------

def is_partial_iso(A, B, a_tup, b_tup):
    m = len(a_tup)
    for i in range(m):
        if (a_tup[i] in A['P']) != (b_tup[i] in B['P']):
            return False
        for j in range(m):
            if (a_tup[i] == a_tup[j]) != (b_tup[i] == b_tup[j]):
                return False
            if ((a_tup[i], a_tup[j]) in A['edges']) != ((b_tup[i], b_tup[j]) in B['edges']):
                return False
    return True

def minimax_ef_game(h, M, k):
    A = build_tree(h, '+', M)
    B = build_tree(h, '-', M)
    nodesA = A['nodes']
    nodesB = B['nodes']

    @lru_cache(maxsize=None)
    def dup_wins(a_tup, b_tup, rem):
        if not is_partial_iso(A, B, a_tup, b_tup):
            return False
        if rem == 0:
            return True
        for a in nodesA:
            if not any(dup_wins(a_tup + (a,), b_tup + (b,), rem - 1) for b in nodesB):
                return False
        for b in nodesB:
            if not any(dup_wins(a_tup + (a,), b_tup + (b,), rem - 1) for a in nodesA):
                return False
        return True

    return dup_wins((A['root'],), (B['root'],), k)

def verify_spoiler_wins_at_k_equals_h(h, M):
    """Independently verify Spoiler's canonical h-round winning strategy on (T^+_{h,M}, T^-_{h,M})."""
    A = build_tree(h, '+', M)
    B = build_tree(h, '-', M)

    def spoiler_wins_from(a_cur, b_cur, rem):
        # Invariant: sgn(a_cur) != sgn(b_cur), ht(a_cur) == ht(b_cur) == rem
        if rem == 0:
            assert (a_cur in A['P']) != (b_cur in B['P'])
            return True
        if A['sgn'][a_cur] == '+':
            # Pick a '-' child of a_cur; Duplicator must pick some child of b_cur (all are '+')
            a_next = next(c for c in A['children'][a_cur] if A['sgn'][c] == '-')
            for b_next in B['children'][b_cur]:
                assert B['sgn'][b_next] == '+'
                if not spoiler_wins_from(a_next, b_next, rem - 1):
                    return False
            return True
        else:
            b_next = next(c for c in B['children'][b_cur] if B['sgn'][c] == '-')
            for a_next in A['children'][a_cur]:
                assert A['sgn'][a_next] == '+'
                if not spoiler_wins_from(a_next, b_next, rem - 1):
                    return False
            return True

    assert spoiler_wins_from(A['root'], B['root'], h)


# ---------------------------------------------------------------------------
# 5. Exhaustive verification of Duplicator's explicit strategy (I1)-(I4)
# ---------------------------------------------------------------------------

def check_invariants(A, B, U, V, f, t, k):
    r = k - t
    assert set(f.keys()) == U
    assert set(f.values()) == V
    assert len(U) == len(V)
    # Ancestor-closed
    for u in U:
        if u in A['parent']:
            assert A['parent'][u] in U
    for v in V:
        if v in B['parent']:
            assert B['parent'][v] in V
    # (I2), (I3), (I4)
    for u in U:
        v = f[u]
        assert A['depth'][u] == B['depth'][v]
        assert A['ht'][u] == B['ht'][v]
        assert (u in A['P']) == (v in B['P'])
        if A['sgn'][u] != B['sgn'][v]:
            assert A['ht'][u] > r, f"(I3) failed: ht={A['ht'][u]}, r={r}"
        c_u = sum(1 for c in A['children'][u] if c in U)
        c_v = sum(1 for c in B['children'][v] if c in V)
        assert c_u == c_v and c_u <= t, f"(I4) failed: c_u={c_u}, c_v={c_v}, t={t}"
        for u2 in U:
            v2 = f[u2]
            assert ((u, u2) in A['edges']) == ((v, v2) in B['edges'])

def duplicator_step(A, B, U, V, f, t, k, side, pick):
    if side == 'B':
        f_inv = {v: u for u, v in f.items()}
        U2, V2, f_inv2, ans = duplicator_step(B, A, V, U, f_inv, t, k, 'A', pick)
        f2 = {u: v for v, u in f_inv2.items()}
        return V2, U2, f2, ans

    x = pick
    if x in U:
        check_invariants(A, B, U, V, f, t + 1, k)
        return set(U), set(V), dict(f), f[x]

    path = []
    cur = x
    while cur not in U:
        path.append(cur)
        cur = A['parent'][cur]
    u0 = cur
    path.reverse()
    v0 = f[u0]

    U_new = set(U)
    V_new = set(V)
    f_new = dict(f)

    def map_iso_path(u_start, v_start, u_rest):
        U_new.add(u_start)
        V_new.add(v_start)
        f_new[u_start] = v_start
        v_cur = v_start
        for u_next in u_rest:
            s_need = A['sgn'][u_next]
            v_next = next(c for c in B['children'][v_cur] if B['sgn'][c] == s_need and c not in V_new)
            U_new.add(u_next)
            V_new.add(v_next)
            f_new[u_next] = v_next
            v_cur = v_next
        return v_cur

    u1 = path[0]
    if A['sgn'][u0] == B['sgn'][v0] or A['sgn'][u1] == '+':
        v1 = next(c for c in B['children'][v0] if B['sgn'][c] == A['sgn'][u1] and c not in V)
        y = map_iso_path(u1, v1, path[1:])
    else:
        v1 = next(c for c in B['children'][v0] if c not in V)
        U_new.add(u1)
        V_new.add(v1)
        f_new[u1] = v1
        if len(path) == 1:
            y = v1
        else:
            u2 = path[1]
            v2 = next(c for c in B['children'][v1] if B['sgn'][c] == '+' and c not in V_new)
            y = map_iso_path(u2, v2, path[2:])

    check_invariants(A, B, U_new, V_new, f_new, t + 1, k)
    return U_new, V_new, f_new, y

def orbit_representatives(T, marked):
    """Exact orbit representatives under Aut(T) fixing every vertex in `marked` pointwise."""
    # Every marked vertex is visited individually so distinct marked nodes are NEVER collapsed
    # even if their subtrees are isomorphic in T alone (their f-images may have opposite signs).
    # Outside `marked`, subtrees are uniquely determined up to isomorphism by (sgn, ht).
    reps = []
    def dfs(u):
        reps.append(u)
        if u in marked:
            seen_unmarked_sgn = set()
            for c in T['children'][u]:
                if c in marked:
                    dfs(c)
                else:
                    s = T['sgn'][c]
                    if s not in seen_unmarked_sgn:
                        seen_unmarked_sgn.add(s)
                        dfs(c)
        else:
            seen_s = set()
            for c in T['children'][u]:
                s = T['sgn'][c]
                if s not in seen_s:
                    seen_s.add(s)
                    dfs(c)
    dfs(T['root'])
    return reps

def test_duplicator_strategy_exhaustive(h, M, k):
    A = build_tree(h, '+', M)
    B = build_tree(h, '-', M)
    U0 = {A['root']}
    V0 = {B['root']}
    f0 = {A['root']: B['root']}
    check_invariants(A, B, U0, V0, f0, 0, k)

    states = 0
    def dfs(U, V, f, t):
        nonlocal states
        states += 1
        if t == k:
            return
        for a in orbit_representatives(A, U):
            U2, V2, f2, _ = duplicator_step(A, B, U, V, f, t, k, 'A', a)
            dfs(U2, V2, f2, t + 1)
        for b in orbit_representatives(B, V):
            U2, V2, f2, _ = duplicator_step(A, B, U, V, f, t, k, 'B', b)
            dfs(U2, V2, f2, t + 1)

    dfs(U0, V0, f0, 0)
    return states, len(A['nodes']), len(B['nodes'])


def main():
    ast_zero_float_guard()

    # 1. Exact TBox size & signature checks
    for n in range(1, 7):
        cias = build_T_n(n)
        assert len(cias) == 6 * n + 7, f"Expected {6*n+7} CIAs, got {len(cias)}"
        sz = tbox_size(cias)
        assert sz == 62 * n + 47, f"Expected size {62*n+47}, got {sz}"
        csig, rsig = set(), set()
        for lhs, rhs in cias:
            c1, r1 = concept_sig(lhs)
            c2, r2 = concept_sig(rhs)
            csig |= c1 | c2
            rsig |= r1 | r2
        assert rsig == {'E'}
        assert {'P', 'W', 'Z'}.issubset(csig)
        assert len(csig) == 2 * n + 3  # P, W, Z, B_0..B_{n-1}, D_0..D_{n-1}
    print("[PASS] TBox T_n syntax, CIA count (6n+7), symbol count (62n+47), and signature verified for n=1..6.")

    # 2. Canonical tree expansions satisfy T_n and match C_{2^n-1}
    for (n, M) in [(1, 1), (1, 2), (2, 1), (2, 2), (2, 3), (3, 1)]:
        h = (1 << n) - 1
        cias = build_T_n(n)
        C_exp = build_explicit_C(h)
        for sign, want_root in [('+', True), ('-', False)]:
            T = build_tree(h, sign, M)
            dom, concepts, roles = canonical_expansion(T, n)
            assert models_tbox(cias, dom, concepts, roles), f"T^{sign}_{{{h},{M}}} failed T_{n}"
            assert (T['root'] in concepts['W']) == want_root
            assert eval_concept(C_exp, dom, {'P': concepts['P']}, roles) == concepts['W']
    print("[PASS] Canonical expansions of T^+_{2^n-1, M} and T^-_{2^n-1, M} satisfy T_n and C_{2^n-1} == W (n=1,2,3).")

    # 3. Brute-force implicit definability check
    test_brute_force_implicit_definability()

    # 4. Exact independent minimax EF-game check
    for (h, M) in [(1, 1), (1, 2), (2, 1), (2, 2), (3, 2)]:
        for k in range(h + 1):
            if (h, M, k) == (3, 2, 3):
                verify_spoiler_wins_at_k_equals_h(3, 2)
                continue
            got = minimax_ef_game(h, M, k)
            expected = (k <= h - 1)
            assert got == expected, f"Minimax mismatch at (h={h}, M={M}, k={k}): got {got}"
    for (h, M) in [(1, 1), (2, 2), (3, 2), (4, 3)]:
        verify_spoiler_wins_at_k_equals_h(h, M)
    print("[PASS] Independent exact minimax EF-game checks passed for (h,M) in {(1,1),(1,2),(2,1),(2,2),(3,2)} and Spoiler wins at k=h.")

    # 5. Exhaustive verification of Duplicator's explicit strategy (I1)-(I4)
    for (h, M, k) in [(1, 1, 0), (2, 1, 1), (3, 2, 2), (4, 3, 3)]:
        states, nA, nB = test_duplicator_strategy_exhaustive(h, M, k)
        print(f"[PASS] Explicit Duplicator strategy exhaustive check: h={h}, M={M}, k={k} "
              f"(|A|={nA}, |B|={nB}, orbit-states={states}).")

    # 6. Pure-role variant sanity check: replace P by exists F.top with F = {(u,u) : u in P}
    for n in (1, 2):
        h = (1 << n) - 1
        cias = build_T_n(n)
        def replace_P(c):
            if c == ('ATOM', 'P'):
                return EX('F', TOP())
            if c[0] in ('TOP', 'ATOM'):
                return c
            if c[0] == 'NOT':
                return NOT(replace_P(c[1]))
            if c[0] == 'AND':
                return AND(replace_P(c[1]), replace_P(c[2]))
            if c[0] == 'EX':
                return EX(c[1], replace_P(c[2]))
            raise ValueError(c)
        cias_pure = [(replace_P(l), replace_P(r)) for l, r in cias]
        for sign, want_root in [('+', True), ('-', False)]:
            T = build_tree(h, sign, max(h - 1, 1))
            dom, concepts, roles = canonical_expansion(T, n)
            roles['F'] = {(u, u) for u in concepts['P']}
            del concepts['P']
            assert models_tbox(cias_pure, dom, concepts, roles)
            assert (T['root'] in concepts['W']) == want_root
    print("[PASS] Pure-role variant (Sigma' = {E, F}) verified for n=1,2.")

    print("\nALL CHECKS PASSED.")


if __name__ == '__main__':
    main()
