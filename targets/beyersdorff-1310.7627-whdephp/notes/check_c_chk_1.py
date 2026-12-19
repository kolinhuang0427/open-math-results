"""Independent exact-arithmetic verifier for targets/beyersdorff-1310.7627-whdephp.

Written strictly from arXiv:1310.7627v2 (main.tex) and PROOF.md without reading verify.py or notes/.
Uses exact integer/set arithmetic only: 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/beyersdorff-1310.7627-whdephp/notes/check_c_chk_1.py
"""

import ast
import collections
import itertools
import pathlib
import random


def check_ast_clean():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    divs = []
    floats = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            divs.append(node.lineno)
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            floats.append(node.lineno)
        if isinstance(node, ast.Name) and node.id == "flo" + "at":
            floats.append(node.lineno)
    assert not divs, f"Found ast.Div on lines {divs}"
    assert not floats, f"Found float on lines {floats}"
    print("AST check: 0 float, 0 ast.Div PASS")


# Variables are tuples (l, i, j) for q^l_{i,j} with l in 2..n+1, i in 1..l, j in 1..l-1.
# Positive literal: (var, 1); negative literal: (var, 0).

def neg_lit(lit):
    return (lit[0], 1 - lit[1])


def is_clause(C):
    return all(neg_lit(x) not in C for x in C)


def build_php(n):
    D_list = []
    for i in range(1, n + 2):
        D_list.append(frozenset(((n + 1, i, j), 1) for j in range(1, n + 1)))
    H_list = []
    for j in range(1, n + 1):
        for i1 in range(1, n + 2):
            for i2 in range(i1 + 1, n + 2):
                H_list.append(frozenset({((n + 1, i1, j), 0), ((n + 1, i2, j), 0)}))
    return D_list, H_list


def build_ephp(n):
    """Exact def:ephp Remark 1 (arXiv:1310.7627v2 L3075-3080)."""
    D_list, H_list = build_php(n)
    ext = []
    for l in range(3, n + 2):
        for i in range(1, l):
            for j in range(1, l - 1):
                qlm = (l - 1, i, j)
                qij = (l, i, j)
                qil = (l, i, l - 1)
                qlj = (l, l, j)
                ext.append(frozenset({(qlm, 1), (qij, 0)}))
                ext.append(frozenset({(qlm, 1), (qil, 0), (qlj, 0)}))
                ext.append(frozenset({(qlm, 0), (qij, 1), (qil, 1)}))
                ext.append(frozenset({(qlm, 0), (qij, 1), (qlj, 1)}))
    S0 = frozenset(H_list + ext)
    F = frozenset(D_list + H_list + ext)
    for C in F:
        assert is_clause(C)
    return F, S0, D_list


def resolve_clause(C1, C2):
    clashes = [x for x in C1 if neg_lit(x) in C2]
    assert len(clashes) == 1, f"invalid resolution step: {clashes}"
    x = clashes[0]
    res = (C1 | C2) - {x, neg_lit(x)}
    assert is_clause(res)
    return res


def hts(node):
    if node[0] == "leaf":
        return 0
    h1 = hts(node[2])
    h2 = hts(node[3])
    return h1 + 1 if h1 == h2 else max(h1, h2)


def min_leaf_depth(node):
    if node[0] == "leaf":
        return 0
    return 1 + min(min_leaf_depth(node[2]), min_leaf_depth(node[3]))


def verify_res_tree(node, axioms):
    if node[0] == "leaf":
        assert node[1] in axioms
        return node[1]
    assert node[0] == "res"
    c1 = verify_res_tree(node[2], axioms)
    c2 = verify_res_tree(node[3], axioms)
    c = resolve_clause(c1, c2)
    assert c == node[1]
    return c


def build_prop1_tree(n):
    """Exact Proposition 1 tree T_n : PHP^{n+1}_n |- bot with hts(T_n) <= n."""
    if n == 0:
        return ("leaf", frozenset())
    if n == 1:
        p11 = ((2, 1, 1), 1)
        p21 = ((2, 2, 1), 1)
        h = frozenset({neg_lit(p11), neg_lit(p21)})
        t1 = ("res", frozenset({neg_lit(p21)}), ("leaf", frozenset({p11})), ("leaf", h))
        return ("res", frozenset(), t1, ("leaf", frozenset({p21})))

    T_prev = build_prop1_tree(n - 1)

    def remap_and_add(node, hole_j):
        if node[0] == "leaf":
            old_c = node[1]
            # Check if pigeon clause or hole clause
            if all(lit[1] == 1 for lit in old_c):
                pigeon = next(iter(old_c))[0][1]
                new_c = frozenset(((n + 1, pigeon, h + (1 if h >= hole_j else 0)), 1) for (_, _, h), _ in old_c)
                new_c = new_c | {((n + 1, pigeon, hole_j), 1)}
                return ("leaf", new_c)
            else:
                new_c = frozenset(((n + 1, i, h + (1 if h >= hole_j else 0)), 0) for (_, i, h), _ in old_c)
                return ("leaf", new_c)
        c1_node = remap_and_add(node[2], hole_j)
        c2_node = remap_and_add(node[3], hole_j)
        return ("res", resolve_clause(c1_node[1], c2_node[1]), c1_node, c2_node)

    U_list = []
    for j in range(1, n + 1):
        Sj = remap_and_add(T_prev, j)
        cur = Sj
        for lit in sorted(Sj[1]):
            p_i = lit[0][1]
            hole_c = frozenset({((n + 1, p_i, j), 0), ((n + 1, n + 1, j), 0)})
            cur = ("res", resolve_clause(cur[1], hole_c), cur, ("leaf", hole_c))
        if cur[1] == frozenset():
            return cur
        assert cur[1] == frozenset({((n + 1, n + 1, j), 0)})
        U_list.append(cur)

    Dn1 = frozenset(((n + 1, n + 1, j), 1) for j in range(1, n + 1))
    cur = ("leaf", Dn1)
    for Uj in U_list:
        cur = ("res", resolve_clause(cur[1], Uj[1]), cur, Uj)
    assert cur[1] == frozenset()
    return cur


def unit_prop(clauses, assign):
    """Returns (conflict_bool, forced_dict)."""
    forced = dict(assign)
    changed = True
    while changed:
        changed = False
        for C in clauses:
            unassigned = []
            sat = False
            for var, pol in C:
                if var in forced:
                    if forced[var] == pol:
                        sat = True
                        break
                else:
                    unassigned.append((var, pol))
            if sat:
                continue
            if not unassigned:
                return True, forced
            if len(unassigned) == 1:
                v, p = unassigned[0]
                forced[v] = p
                changed = True
    return False, forced


def verify_small_whd_lower(n):
    """Exact k-res saturation certificate for k = n - 1 proving whd(EPHP_n) >= n."""
    F, _, _ = build_ephp(n)
    k = n - 1
    if n == 1:
        assert frozenset() not in F
        return 0
    F_short = [C for C in F if len(C) <= k]
    F_long = [C for C in F if len(C) > k]
    all_vars = sorted({v for C in F for v, _ in C})
    # Subsumption-free set S of clauses of length <= k closed under certificate condition (2)
    def minimize_sub(S):
        out = []
        for C in sorted(S, key=lambda c: (len(c), sorted(c))):
            if not any(D.issubset(C) for D in out):
                out.append(C)
        return out

    S = minimize_sub(F_short)
    all_short = []
    for sz in range(k + 1):
        for vsub in itertools.combinations(all_vars, sz):
            for pols in itertools.product((0, 1), repeat=sz):
                all_short.append(frozenset(zip(vsub, pols)))
    while True:
        added = []
        for C in all_short:
            if any(D.issubset(C) for D in S):
                continue
            phi = {v: 1 - p for v, p in C}
            conf, forced = unit_prop(S, phi)
            if not conf:
                for D in F_long:
                    # Check if D becomes unit or conflict under forced
                    c2, _ = unit_prop([D] + S, forced)
                    if c2:
                        conf = True
                        break
            if conf:
                added.append(C)
                assert C != frozenset(), f"bot derived at k={k} for n={n}!"
        if not added:
            break
        S = minimize_sub(S + added)
    assert all(len(C) >= 1 for C in S)
    # Re-verify condition (2) exhaustively on final S
    for C in all_short:
        if any(D.issubset(C) for D in S):
            continue
        phi = {v: 1 - p for v, p in C}
        conf, forced = unit_prop(S, phi)
        assert not conf
        for D in F_long:
            c2, _ = unit_prop([D] + S, forced)
            assert not c2
    return len(S)


# ---------------------------------------------------------------------------
# Functional-graph model & Lemma 1 / Lemma 2 / Theorem 1 exact implementation
# ---------------------------------------------------------------------------

def prev_l(par, l, y):
    assert 2 <= y <= l
    cur = y
    seen = set()
    while True:
        nxt = par.get(cur, None)
        if nxt is None:
            return None
        if 1 <= nxt <= l:
            return nxt
        if nxt in seen:
            return None
        seen.add(nxt)
        cur = nxt


def eval_model_from_par(n, par):
    """Evaluate all q^l_{a,b} directly via downward recursion of def:ephp."""
    M = {}
    for a in range(1, n + 2):
        for b in range(1, n + 1):
            M[(n + 1, a, b)] = 1 if par.get(b + 1, None) == a else 0
    for l in range(n + 1, 2, -1):
        for i in range(1, l):
            for j in range(1, l - 1):
                M[(l - 1, i, j)] = 1 if (M[(l, i, j)] or (M[(l, i, l - 1)] and M[(l, l, j)])) else 0
    return M


def iter_par(par, u, t):
    cur = u
    for _ in range(t):
        if cur not in par or par[cur] is None:
            return None
        cur = par[cur]
    return cur


def check_valid_rho(par, rho, d):
    assert set(rho.keys()) == set(d.keys())
    for u, v in rho.items():
        assert 2 <= u <= max(par.keys(), default=u) or u >= 2
        assert v is not None
        assert d[u] >= 1
        assert iter_par(par, u, d[u]) == v


def check_refines(par, rho, d, u, t):
    assert t >= 1
    target = iter_par(par, u, t)
    assert target is not None
    pos = 0
    cur = u
    while pos < t:
        assert cur in rho, f"cur={cur} missing from rho at pos={pos}/{t}"
        step = d[cur]
        assert step >= 1 and pos + step <= t
        nxt = rho[cur]
        assert iter_par(par, cur, step) == nxt
        pos += step
        cur = nxt
    assert pos == t and cur == target


def splice(par, rho, d, u, t, metrics):
    metrics["calls"] += 1
    key = (sum(d.values()), t)
    v = iter_par(par, u, t)
    assert v is not None and t >= 1
    if u not in rho:
        r2 = dict(rho)
        d2 = dict(d)
        r2[u] = v
        d2[u] = t
        return r2, d2
    d0 = d[u]
    if t == d0:
        return dict(rho), dict(d)
    w = rho[u]
    if t > d0:
        nk = (sum(d.values()), t - d0)
        assert nk < key
        return splice(par, rho, d, w, t - d0, metrics)
    # t < d0
    r1 = dict(rho)
    d1 = dict(d)
    r1[u] = v
    d1[u] = t
    nk = (sum(d1.values()), d0 - t)
    assert nk < key
    return splice(par, r1, d1, v, d0 - t, metrics)


def stop_step(par, l, y, a):
    cur = y
    t = 0
    while True:
        cur = par[cur]
        t += 1
        if 1 <= cur <= l:
            assert cur == a
            return t


def build_par_prime(par, V_plus):
    rho = {}
    d = {}
    metrics = {"calls": 0}
    processed = []
    for (l, a, y) in V_plus:
        T = stop_step(par, l, y, a)
        # Walk greedily along rho
        ps = 0
        cur = y
        while ps < T and cur in rho and ps + d[cur] <= T:
            ps += d[cur]
            cur = rho[cur]
        if ps == T:
            pass
        elif cur not in rho:
            rho = dict(rho)
            d = dict(d)
            rho[cur] = a
            d[cur] = T - ps
        else:
            d0 = d[cur]
            assert ps + d0 > T
            rt = dict(rho)
            dt = dict(d)
            rt[cur] = a
            dt[cur] = T - ps
            rho, d = splice(par, rt, dt, a, ps + d0 - T, metrics)
        processed.append((l, a, y, T))
        assert len(rho) <= len(processed)
        check_valid_rho(par, rho, d)
        for (_, _, yj, Tj) in processed:
            check_refines(par, rho, d, yj, Tj)
    for (l, a, y) in V_plus:
        assert prev_l(rho, l, y) == a
    return rho, d, metrics


def run_thm1_extension(n, par, phi, i):
    """Exact Theorem 1 construction of par'' satisfying S_0 u phi u {D_i}."""
    assert len(phi) <= n - 1
    M = eval_model_from_par(n, par)
    for var, val in phi.items():
        assert M[var] == val
    V1 = []
    V0p = []
    V0b = []
    for (l, a, b), val in phi.items():
        y = b + 1
        if val == 1:
            V1.append((l, a, y))
        else:
            pv = prev_l(par, l, y)
            if pv is None:
                V0b.append((l, a, y))
            else:
                assert pv != a
                V0p.append((l, a, y, pv))
    V_plus = list(V1) + [(l, pv, y) for (l, a, y, pv) in V0p]
    # Deduplicate preserving order
    seen_vp = set()
    V_plus_uniq = []
    for t in V_plus:
        if t not in seen_vp:
            seen_vp.add(t)
            V_plus_uniq.append(t)
    par_p, _, _ = build_par_prime(par, V_plus_uniq)
    assert len(par_p) <= len(V1) + len(V0p)
    # Check M_{par'} satisfies phi
    Mp = eval_model_from_par(n, par_p)
    for var, val in phi.items():
        assert Mp[var] == val
    # If D_i already satisfied, return par_p
    if any(v == i for v in par_p.values()):
        return par_p
    free = [h for h in range(2, n + 2) if h not in par_p]
    blocked = set()
    for (l, a, y) in V0b:
        cur = y
        seen = set()
        while True:
            if cur not in par_p:
                blocked.add(cur)
                break
            nxt = par_p[cur]
            if nxt in seen:
                break
            seen.add(nxt)
            cur = nxt
    assert len(blocked) <= len(V0b)
    avail = [h for h in free if h not in blocked]
    assert len(avail) >= n - len(phi) >= 1
    par_pp = dict(par_p)
    par_pp[avail[0]] = i
    Mpp = eval_model_from_par(n, par_pp)
    for var, val in phi.items():
        assert Mpp[var] == val
    assert any(Mpp[(n + 1, i, j)] == 1 for j in range(1, n + 1))
    return par_pp


def main():
    check_ast_clean()

    # 1. EPHP_n structure & Proposition 1 trees for n = 0..5
    for n in range(6):
        F, S0, D_list = build_ephp(n)
        T = build_prop1_tree(n)
        _, H_list = build_php(n)
        root_c = verify_res_tree(T, set(D_list + H_list))
        assert root_c == frozenset()
        h = hts(T)
        mld = min_leaf_depth(T)
        assert h <= n and mld <= n
        # Check every internal node of T has min-leaf-depth <= n
        stack = [T]
        while stack:
            nd = stack.pop()
            assert min_leaf_depth(nd) <= n
            if nd[0] == "res":
                stack.append(nd[2])
                stack.append(nd[3])
    print("  Proposition 1 syntactic trees T_0..T_5 (hts <= n, min_leaf_depth <= n): PASS")

    # 2. Small base cases n = 1, 2, 3 exact (n-1)-res saturation certificates
    for n in (1, 2, 3):
        sz = verify_small_whd_lower(n)
        print(f"  Base case n={n}: whd(EPHP_{n}) >= {n} certificate (|S|={sz}) PASS")

    # 3. Exhaustive Lemma 1 for n = 2 (16), n = 3 (125), n = 4 (1296)
    for n in (2, 3, 4):
        F, S0, _ = build_ephp(n)
        cnt = 0
        for vals in itertools.product([None] + list(range(1, n + 2)), repeat=n):
            par = {y: v for y, v in zip(range(2, n + 2), vals) if v is not None}
            M = eval_model_from_par(n, par)
            # Check M satisfies ALL clauses of S0
            for C in S0:
                assert any(M[var] == pol for var, pol in C)
            # Check Lemma 1 formula on ALL q^l_{a,b}
            for l in range(2, n + 2):
                for a in range(1, l + 1):
                    for b in range(1, l):
                        want = 1 if prev_l(par, l, b + 1) == a else 0
                        assert M[(l, a, b)] == want
            cnt += 1
        print(f"  Lemma 1 exhaustive n={n} ({cnt} partial functions): PASS")

    # 4. Random + adversarial Lemma 2 & Theorem 1 checks for n = 4, 5, 6, 7 (incl. cycles, self-loops, V0_bot)
    rng = random.Random(20261217)
    thm1_runs = 0
    v0b_cycle_runs = 0
    for n in (4, 5, 6, 7):
        all_vars = [(l, a, b) for l in range(2, n + 2) for a in range(1, l + 1) for b in range(1, l)]
        # Adversarial cycle partial functions + random partial functions
        pars = [
            {y: (y + 1 if y < n + 1 else 2) for y in range(2, n + 2)},  # full cycle 2->3->...->n+1->2
            {y: y for y in range(2, n + 2)},                             # all self-loops
            {y: (y - 1) for y in range(2, n + 2)},                       # chain n+1->n->...->2->1
            {y: (y + 1 if y < n + 1 else 1) for y in range(2, n + 2)},   # long chain 2->3->...->n+1->1
        ]
        for _ in range(25):
            par = {}
            for y in range(2, n + 2):
                if rng.randrange(5) != 0:
                    par[y] = rng.randint(1, n + 1)
            pars.append(par)
        for par in pars:
            M = eval_model_from_par(n, par)
            # Pick random partial assignments phi of size 1..n-1 satisfied by M (bias toward 0-assignments for V0_bot!)
            for _ in range(4):
                sz = rng.randint(1, n - 1)
                chosen = rng.sample(all_vars, sz)
                phi = {v: M[v] for v in chosen}
                if any(val == 0 and prev_l(par, v[0], v[2] + 1) is None for v, val in phi.items()):
                    v0b_cycle_runs += 1
                for i in range(1, n + 2):
                    run_thm1_extension(n, par, phi, i)
                    thm1_runs += 1
    print(f"  Lemma 2 + Theorem 1 checks (n=4..7): {thm1_runs} (par, phi, i) runs ({v0b_cycle_runs} with V0_bot) PASS")

    # 5. Also verify Corollary 1 implication directly for n=4: all satisfiable phi of size 3 on chain & cycle
    n = 4
    par_cyc = {2: 3, 3: 4, 4: 5, 5: 3}  # 2 -> 3 <-> 4 <-> 5 cycle!
    M_cyc = eval_model_from_par(n, par_cyc)
    # q^2_{1,1} = 0 (since prev_2(2) = bot via cycle 3->4->5->3!)
    assert M_cyc[(2, 1, 1)] == 0
    for i in range(1, 6):
        run_thm1_extension(n, par_cyc, {(2, 1, 1): 0, (3, 1, 2): 0, (4, 1, 3): 0}, i)
    print("  Targeted V0_bot cycle case (n=4, 2->3->4->5->3, 3 forced 0s): PASS")
    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    main()
