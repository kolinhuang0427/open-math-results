r"""Pure-integer, zero-float, AST-self-audited verifier for PROOF.md
(Half 1: Hardness of Worst-Case Approximation for Self-Certifying Adaptive Stochastic Min Cost Cover).

Imports strictly: ast, signal, sys.
Arithmetic strictly: integer +, -, * (zero floats, complex, /, //, %, **, bitwise, AugAssign, USub).
Uses exact cross-multiplied integer comparisons for all probabilities and expectations.

Suites:
  0. AST_SELF_AUDIT     - verifies imports and forbidden syntax/ops on this file.
  1. SUITE1_BASIC_AND_ORACLES - checks |E|=2|S|, |O|=2N+2, |Phi^+|=M=sum 2^{m-|H_u|},
                         uniform prior, unit cost, Q=2, eta=1, minimal dependency,
                         self-certification, exact O(Nm) closed-form oracles for
                         Pr[Phi ~ psi], Delta(e | psi), and Delta_wc(e | psi), and
                         exact zero-rejection conditional sampler weights matching
                         brute-force enumeration (all reachable psi for m<=4, sample
                         reachable psi for m>6).
  2. SUITE2_ADAPT_PROPS - checks pointwise monotonicity & submodularity (m<=4), strong
                         adaptive monotonicity & strong adaptive submodularity (all
                         comparable psi<=psi' for m<=4; all 1-step extensions for m=6),
                         and WC_SUBMOD == False whenever OPT_SC >= 2 (explicit witness).
  3. SUITE3_DP_AND_EXTR - exact minimax DP verifying c_wc(pi*_wc) = OPT_SC + 1 across
                         10 instances (incl. empty sets, C_4, C_5, K_4) plus unpruned DP
                         check on m<=4, all-0 Set Cover extraction |C| <= c_wc(pi)-1,
                         and K_4 Las Vegas without-replacement expectation 8/3 < 4.
  4. SUITE4_MULTICOPY   - Theorem 2 multi-copy Q = 2r (r = 2, Q = 4, shared |O|=2N+2),
                         copy-locking adversary with exact covered-symbol tracking
                         (plus non-complementary query negative control), exact 2-copy
                         minimax DP (opt1_nonunif: 4, opt2_overlap: 6), and genuine
                         2-copy product marginal & strong AM/AS checks over (Phi^+)^2.
  5. SUITE5_INEQ_DS     - Dinur-Steurer D = ceil(2C) + 7 cross-multiplied integer checks
                         (C = 1, 2, 5, 10), Theorem 1(1) eps bounds, Theorem 2(2) 9/20 < 1/2.
"""

import ast
import signal
import sys

signal.alarm(30)


# ==============================================================================
# Suite 0: Strict AST self-audit
# ==============================================================================

def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    imports = []
    open_calls = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("float/complex constant forbidden")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, (ast.Add, ast.Sub, ast.Mult)):
                raise AssertionError("forbidden BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, ast.Not):
                raise AssertionError("forbidden UnaryOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            raise AssertionError("AugAssign forbidden")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id in ("eval", "exec", "__import__", "compile", "float", "complex"):
                    raise AssertionError("forbidden call: " + node.func.id)
                if node.func.id == "open":
                    open_calls = open_calls + 1
    imports = sorted(set(imports))
    assert imports == ["ast", "signal", "sys"], imports
    assert open_calls == 1, open_calls
    nodes = sum(1 for _ in ast.walk(tree))
    print("AST_SELF_AUDIT=PASS imports=" + str(imports) + " nodes=" + str(nodes))


# ==============================================================================
# Pure-integer helpers (strictly +, -, *)
# ==============================================================================

def pow2(k):
    res = 1
    i = 0
    while i < k:
        res = res + res
        i = i + 1
    return res


def ceil_div(a, b):
    assert a >= 0 and b > 0
    q = 0
    while q * b < a:
        q = q + 1
    return q


def opt_set_cover(N, sets):
    m0 = len(sets)
    full = set(range(N))
    best = m0 + 1
    # Brute-force all 2^{m0} subsets (m0 <= 5)
    total = pow2(m0)
    for mask in range(total):
        cur = set()
        sz = 0
        rem = mask
        i = 0
        while i < m0:
            # Extract parity without % or &
            q = 0
            while q + q + 1 < rem:
                q = q + 1
            if q + q + 1 == rem:
                cur.update(sets[i])
                sz = sz + 1
                rem = q
            elif q + q + 2 == rem:
                rem = q + 1
            else:
                rem = q
            i = i + 1
        if cur == full and sz < best:
            best = sz
    assert best <= m0
    return best


def all_subsets(elems):
    out = [()]
    for x in elems:
        out = out + [t + (x,) for t in out]
    return out


# ==============================================================================
# Reduction I(U, S) builder & exact brute-force + O(Nm) closed-form oracles
# ==============================================================================

def build_instance(N, sets):
    m0 = len(sets)
    m = 2 * m0
    E = [(i, b) for i in range(m0) for b in (0, 1)]
    # Hyperedges H_u as frozensets of indices in 0..m-1
    H = []
    e_star = []
    for u in range(N):
        hu = tuple(k for k in range(m) if u in sets[E[k][0]])
        assert len(hu) >= 2
        H.append(frozenset(hu))
        e_star.append(hu[0])
    # Outcome space O = {('0',), ('F',)} U {('A', u), ('B', u) : u in 0..N-1}
    O_list = [("0",), ("F",)]
    for u in range(N):
        O_list.append(("A", u))
        O_list.append(("B", u))
    assert len(O_list) == 2 * N + 2
    # M = sum_{u} 2^{m - |H_u|}
    M = 0
    for u in range(N):
        M = M + pow2(m - len(H[u]))
    return N, sets, m0, m, E, H, e_star, O_list, M


def cov_of_outcome(o):
    tag = o[0]
    if tag == "0":
        return frozenset()
    if tag == "F":
        return frozenset(("A", "B"))
    return frozenset((tag,))


def g_val(psi):
    cov = set()
    for _, o in psi:
        cov.update(cov_of_outcome(o))
    return len(cov)


def enumerate_support(inst):
    N, _, _, m, _, H, e_star, _, M = inst
    phis = []
    for u in range(N):
        outside = [k for k in range(m) if k not in H[u]]
        for R in all_subsets(outside):
            Rset = set(R)
            phi = []
            for e in range(m):
                if e == e_star[u]:
                    phi.append(("A", u))
                elif e in H[u]:
                    phi.append(("B", u))
                elif e in Rset:
                    phi.append(("F",))
                else:
                    phi.append(("0",))
            phis.append(tuple(phi))
    assert len(phis) == M
    assert len(set(phis)) == M  # injectivity!
    return phis


def oracle_prob_num(inst, psi):
    # Exact integer numerator M * Pr[Phi ~ psi] in O(Nm)
    N, _, _, m, _, H, e_star, _, _ = inst
    T0 = set()
    TF = set()
    TAB = []
    for e, o in psi:
        if o[0] == "0":
            T0.add(e)
        elif o[0] == "F":
            TF.add(e)
        else:
            TAB.append((e, o))
    if T0.intersection(TF):
        return 0
    t0f = T0.union(TF)
    if TAB:
        u0 = TAB[0][1][1]
        for e, o in TAB:
            if o[1] != u0:
                return 0
            if e not in H[u0]:
                return 0
            exp_tag = "A" if e == e_star[u0] else "B"
            if o[0] != exp_tag:
                return 0
        if H[u0].intersection(t0f):
            return 0
        return pow2(m - len(H[u0]) - len(t0f))
    total = 0
    for u in range(N):
        if not H[u].intersection(t0f):
            total = total + pow2(m - len(H[u]) - len(t0f))
    return total


def oracle_delta_frac(inst, psi, e):
    # Returns exact (num, den) for Delta(e | psi) in O(Nm) (assuming psi reachable, e not in dom(psi))
    _, _, _, _, _, H, e_star, _, _ = inst
    cov = set()
    TAB = []
    for _, o in psi:
        cov.update(cov_of_outcome(o))
        if o[0] in ("A", "B"):
            TAB.append(o)
    if len(cov) == 2:
        return 0, 1
    if len(cov) == 0:
        return 1, 1
    u = TAB[0][1]
    if e not in H[u]:
        return 1, 2
    if "A" in cov:
        return 1, 1
    # cov == {'B'}
    return (1, 1) if e == e_star[u] else (0, 1)


def oracle_delta_wc(inst, psi, e):
    # Exact Delta_wc(e | psi) in O(Nm)
    N, _, _, _, _, H, e_star, _, _ = inst
    cov = set()
    T0F = set()
    TAB = []
    for ex, o in psi:
        cov.update(cov_of_outcome(o))
        if o[0] in ("0", "F"):
            T0F.add(ex)
        else:
            TAB.append(o)
    if len(cov) == 2:
        return 0
    if len(cov) == 0:
        for u in range(N):
            if not H[u].intersection(T0F):
                if e not in H[u]:
                    return 0
        return 1
    u = TAB[0][1]
    if e not in H[u]:
        return 0
    if "A" in cov:
        return 1
    return 1 if e == e_star[u] else 0


def oracle_sampler_prob_frac(inst, psi, phi):
    # Exact Lemma 2(5) zero-rejection conditional sampler probability (num, den)
    # for drawing phi given psi: sample u in U_psi with weight 2^{m-|H_u|} (or fixed u if T_AB != empty),
    # then draw independent fair coins (0/F) on unobserved e in E \ (H_u U dom(psi)).
    N, _, _, m, _, H, e_star, _, _ = inst
    T0 = set()
    TF = set()
    TAB = []
    for e, o in psi:
        if o[0] == "0":
            T0.add(e)
        elif o[0] == "F":
            TF.add(e)
        else:
            TAB.append((e, o))
    if T0.intersection(TF):
        return 0, 1
    dom = T0.union(TF)
    for e, _ in TAB:
        dom.add(e)
    t0f = T0.union(TF)
    if TAB:
        u_list = [TAB[0][1][1]]
        u0 = u_list[0]
        for e, o in TAB:
            if o[1] != u0 or e not in H[u0]:
                return 0, 1
            if o[0] != ("A" if e == e_star[u0] else "B"):
                return 0, 1
        if H[u0].intersection(t0f):
            return 0, 1
    else:
        u_list = [u for u in range(N) if not H[u].intersection(t0f)]
    if not u_list:
        return 0, 1
    # Check total sampler weight matches sum_{u in u_list} 2^{m - |H_u|}
    total_w = 0
    for u in u_list:
        total_w = total_w + pow2(m - len(H[u]))
    # Check phi matches psi and find its unique u
    for e, o in psi:
        if phi[e] != o:
            return 0, total_w
    u_phi = None
    for e in range(m):
        if phi[e][0] in ("A", "B"):
            u_phi = phi[e][1]
            break
    if u_phi not in u_list:
        return 0, total_w
    unobs_outside = 0
    for e in range(m):
        if e not in H[u_phi] and e not in dom:
            unobs_outside = unobs_outside + 1
    # P(u = u_phi) * (1/2)^unobs_outside = 2^{m-|H_{u_phi}|} / (total_w * 2^unobs_outside)
    return pow2(m - len(H[u_phi])), total_w * pow2(unobs_outside)


def consistent_phis(phis, psi):
    return [phi for phi in phis if all(phi[e] == o for e, o in psi)]


def bf_delta_frac(phis, psi, e):
    cands = consistent_phis(phis, psi)
    assert cands
    g0 = g_val(psi)
    s = 0
    for phi in cands:
        s = s + (g_val(psi + ((e, phi[e]),)) - g0)
    return s, len(cands)


def bf_delta_wc(phis, psi, e):
    cands = consistent_phis(phis, psi)
    assert cands
    g0 = g_val(psi)
    mn = 3
    for phi in cands:
        d = g_val(psi + ((e, phi[e]),)) - g0
        if d < mn:
            mn = d
    return mn


def enumerate_reachable_psi(phis, m):
    # Collects all reachable partial realizations psi from support phis (as sorted tuples)
    seen = {()}
    for phi in phis:
        doms = all_subsets(tuple(range(m)))
        for d in doms:
            seen.add(tuple((e, phi[e]) for e in d))
    return sorted(seen)


# ==============================================================================
# Suites 1 & 2: Basic checks, closed-form vs brute-force, AM/SAM/AS/SAS, WC_SUBMOD
# ==============================================================================

def verify_instance(name, N, sets, check_all_pairs=True):
    inst = build_instance(N, sets)
    _, _, _, m, _, H, _, O_list, M = inst
    phis = enumerate_support(inst)
    opt_sc = opt_set_cover(N, sets)

    # 1. Q = 2, eta = 1, uniform prior, pointwise monotonicity & pointwise submodularity
    for phi in phis:
        full_psi = tuple((e, phi[e]) for e in range(m))
        assert g_val(full_psi) == 2
        if m <= 4:
            # Pointwise monotonicity and submodularity over all S <= T, e not in T
            for S in all_subsets(tuple(range(m))):
                Sset = set(S)
                gs = g_val(tuple((e, phi[e]) for e in S))
                assert gs in (0, 1, 2)
                for e in range(m):
                    if e not in Sset:
                        gse = g_val(tuple((x, phi[x]) for x in S + (e,)))
                        assert gse >= gs
                        # Submodularity on S <= S U {y}
                        for y in range(m):
                            if y != e and y not in Sset:
                                gsy = g_val(tuple((x, phi[x]) for x in S + (y,)))
                                gsye = g_val(tuple((x, phi[x]) for x in S + (y, e)))
                                assert gse - gs >= gsye - gsy

    # 2. Closed-form oracles vs brute-force over ALL reachable psi (for m <= 6)
    if m <= 6:
        all_psi = enumerate_reachable_psi(phis, m)
        psi_set = set(all_psi)
        for psi in all_psi:
            cands = consistent_phis(phis, psi)
            assert oracle_prob_num(inst, psi) == len(cands)
            dom = {e for e, _ in psi}
            g0 = g_val(psi)
            for e in range(m):
                if e not in dom:
                    # Expected gain oracle vs brute force
                    on, od = oracle_delta_frac(inst, psi, e)
                    bn, bd = bf_delta_frac(phis, psi, e)
                    assert on * bd == bn * od
                    assert on >= 0  # adaptive monotonicity
                    # Worst-case gain oracle vs brute force
                    ow = oracle_delta_wc(inst, psi, e)
                    bw = bf_delta_wc(phis, psi, e)
                    assert ow == bw
                    # Strong adaptive monotonicity: for every reachable o, g(psi U {(e,o)}) >= E[g(psi)|psi] = g0
                    for o in O_list:
                        npsi = tuple(sorted(psi + ((e, o),)))
                        if npsi in psi_set:
                            assert g_val(npsi) >= g0
            # Exact Lemma 2(5) zero-rejection conditional sampler matches uniform posterior 1/|cands|
            if m <= 4:
                tot_n = 0
                tot_d = 1
                for phi in phis:
                    sn, sd = oracle_sampler_prob_frac(inst, psi, phi)
                    if phi in cands:
                        assert sn * len(cands) == sd, (name, psi, sn, sd, len(cands))
                    else:
                        assert sn == 0
                    tot_n = tot_n * sd + sn * tot_d
                    tot_d = tot_d * sd
                assert tot_n == tot_d

        # Strong adaptive submodularity: cross-multiplied integer check
        if check_all_pairs:
            # ALL comparable psi <= psi' (exact for m <= 4)
            by_dom_sub = {}
            for psi in all_psi:
                for sub in all_subsets(psi):
                    by_dom_sub.setdefault(sub, []).append(psi)
            for psi in all_psi:
                for psi2 in by_dom_sub.get(psi, ()):
                    dom2 = {e for e, _ in psi2}
                    g_psi = g_val(psi)
                    cands2 = consistent_phis(phis, psi2)
                    for e in range(m):
                        if e not in dom2:
                            dn1, dd1 = oracle_delta_frac(inst, psi, e)
                            dn2, dd2 = oracle_delta_frac(inst, psi2, e)
                            # Adaptive submodularity: Delta(e|psi) >= Delta(e|psi')
                            assert dn1 * dd2 >= dn2 * dd1
                            # Strong AS: Delta(e|psi; psi') >= Delta(e|psi')
                            s_sem = 0
                            for phi in cands2:
                                s_sem = s_sem + (g_val(psi + ((e, phi[e]),)) - g_psi)
                            assert s_sem * dd2 >= dn2 * len(cands2)
        else:
            # For m = 6: check ALL 1-step extensions psi' = psi U {(x, o)} (implies AS by transitivity)
            # AND direct Delta(e | psi; psi') >= Delta(e | psi') for all 1-step extensions!
            for psi in all_psi:
                dom = {e for e, _ in psi}
                g_psi = g_val(psi)
                for x in range(m):
                    if x in dom:
                        continue
                    for o in O_list:
                        psi2 = tuple(sorted(psi + ((x, o),)))
                        if psi2 not in psi_set:
                            continue
                        cands2 = consistent_phis(phis, psi2)
                        for e in range(m):
                            if e in dom or e == x:
                                continue
                            dn1, dd1 = oracle_delta_frac(inst, psi, e)
                            dn2, dd2 = oracle_delta_frac(inst, psi2, e)
                            assert dn1 * dd2 >= dn2 * dd1
                            s_sem = 0
                            for phi in cands2:
                                s_sem = s_sem + (g_val(psi + ((e, phi[e]),)) - g_psi)
                            assert s_sem * dd2 >= dn2 * len(cands2)

        # Check WC_SUBMOD == False whenever OPT_SC >= 2!
        if opt_sc >= 2:
            # Find explicit violating pair psi <= psi' with Delta_wc(e|psi) < Delta_wc(e|psi')
            found_viol = False
            for e in range(m):
                assert oracle_delta_wc(inst, (), e) == 0
            for psi in all_psi:
                if g_val(psi) == 0:
                    dom = {e for e, _ in psi}
                    for e in range(m):
                        if e not in dom and oracle_delta_wc(inst, psi, e) == 1:
                            assert oracle_delta_wc(inst, (), e) == 0
                            found_viol = True
                            break
                if found_viol:
                    break
            assert found_viol, name
    else:
        # For m > 6 (C_4, K_4, C_5): check closed-form oracles vs brute-force on sample reachable psi
        sample_psi = [(), ((0, ("0",)),)]
        u0 = next(u for u in range(N) if 0 in H[u])
        o0 = ("A", u0) if 0 == inst[6][u0] else ("B", u0)
        sample_psi.append(((0, o0),))
        for psi in sample_psi:
            cands = consistent_phis(phis, psi)
            assert oracle_prob_num(inst, psi) == len(cands)
            dom = {e for e, _ in psi}
            for e in range(m):
                if e not in dom:
                    on, od = oracle_delta_frac(inst, psi, e)
                    bn, bd = bf_delta_frac(phis, psi, e)
                    assert on * bd == bn * od
                    assert oracle_delta_wc(inst, psi, e) == bf_delta_wc(phis, psi, e)
            for phi in cands:
                sn, sd = oracle_sampler_prob_frac(inst, psi, phi)
                assert sn * len(cands) == sd

    # 3. Exact minimax DP for c_wc(pi*_wc) == OPT_SC + 1 & all-0 Set Cover extraction
    memo = {}

    def dp_wc(psi):
        if psi in memo:
            return memo[psi]
        if g_val(psi) == 2:
            memo[psi] = 0
            return 0
        # Prune when |U(psi)| == 1 (fixing u): optimal remaining cost is exactly 1!
        cov = set()
        for _, o in psi:
            cov.update(cov_of_outcome(o))
        if len(cov) == 1:
            memo[psi] = 1
            return 1
        # |U(psi)| == 0: only '0' stays in |U|=0; 'F' gives 0 remaining; '(A/B, u)' gives 1 remaining!
        T0 = frozenset(e for e, _ in psi)
        # Collect consistent u (H_u cap T0 == empty)
        u_cons = [u for u in range(N) if not H[u].intersection(T0)]
        assert u_cons
        best = m + 1
        for e in range(m):
            if e in T0:
                continue
            # Check worst-case outcome for e:
            #  - if some u_cons has e not in H[u], outcome '0' is possible
            #  - if some u_cons has e in H[u], outcome (A/B, u) is possible (gives 1 remaining)
            can_zero = any(e not in H[u] for u in u_cons)
            can_ab = any(e in H[u] for u in u_cons)
            wc = 1 if can_ab else 0
            if can_zero:
                npsi = tuple(sorted(psi + ((e, ("0",)),)))
                cz = dp_wc(npsi)
                if cz > wc:
                    wc = cz
            if 1 + wc < best:
                best = 1 + wc
        memo[psi] = best
        return best

    c_wc_opt = dp_wc(())
    assert c_wc_opt == opt_sc + 1, (name, c_wc_opt, opt_sc)

    # Also verify unpruned exact minimax DP (no len(cov)==1 shortcut) on m <= 4 instances
    if m <= 4:
        memo_full = {}

        def dp_wc_unpruned(psi):
            if psi in memo_full:
                return memo_full[psi]
            if g_val(psi) == 2:
                memo_full[psi] = 0
                return 0
            cands = consistent_phis(phis, psi)
            assert cands
            dom = {e for e, _ in psi}
            best = m + 1
            for e in range(m):
                if e in dom:
                    continue
                outs = sorted({phi[e] for phi in cands})
                wc = 0
                for o in outs:
                    val = dp_wc_unpruned(tuple(sorted(psi + ((e, o),))))
                    if val > wc:
                        wc = val
                if 1 + wc < best:
                    best = 1 + wc
            memo_full[psi] = best
            return best

        assert dp_wc_unpruned(()) == c_wc_opt

    # Run all-0 Set Cover extractor on optimal DP policy and verify |C| <= c_wc_opt - 1
    psi_cur = ()
    T_ext = set()
    while True:
        # Check if T_ext hits every H_u
        if all(H[u].intersection(T_ext) for u in range(N)):
            break
        # Pick optimal e attaining dp_wc(psi_cur)
        target = dp_wc(psi_cur)
        u_cons = [u for u in range(N) if not H[u].intersection(T_ext)]
        picked = None
        for e in range(m):
            if e in T_ext:
                continue
            can_zero = any(e not in H[u] for u in u_cons)
            can_ab = any(e in H[u] for u in u_cons)
            wc = 1 if can_ab else 0
            if can_zero:
                cz = dp_wc(tuple(sorted(psi_cur + ((e, ("0",)),))))
                if cz > wc:
                    wc = cz
            if 1 + wc == target:
                picked = e
                break
        assert picked is not None
        T_ext.add(picked)
        psi_cur = tuple(sorted(psi_cur + ((picked, ("0",)),)))
    C_ext = {inst[4][e][0] for e in T_ext}
    assert all(any(u in sets[i] for i in C_ext) for u in range(N))
    assert len(C_ext) <= c_wc_opt - 1
    return opt_sc, c_wc_opt, M


def all_perms(seq):
    if not seq:
        return [()]
    out = []
    for idx in range(len(seq)):
        head = seq[idx]
        rest = seq[:idx] + seq[idx + 1:]
        for p in all_perms(rest):
            out.append((head,) + p)
    return out


def suite1_2_3():
    # 1. All-U degenerate (OPT_SC=1, WC_SUBMOD=True)
    r1 = verify_instance("opt1_allU", 2, [(0, 1), (0, 1)], check_all_pairs=True)
    assert r1 == (1, 2, 2)
    # 2. OPT_SC=1 with non-uniform hyperedges
    r2 = verify_instance("opt1_nonunif", 2, [(0, 1), (0,)], check_all_pairs=True)
    assert r2 == (1, 2, 5)
    # 3. Empty set instances (OPT_SC=1 and OPT_SC=2)
    r3a = verify_instance("empty_set_opt1", 2, [(0, 1), ()], check_all_pairs=True)
    assert r3a == (1, 2, 8)
    r3b = verify_instance("empty_set_opt2", 2, [(0,), (1,), ()], check_all_pairs=False)
    assert r3b == (2, 3, 32)
    # 4. OPT_SC=2 overlapping (WC_SUBMOD=False)
    r4 = verify_instance("opt2_overlap", 3, [(0, 1), (1, 2)], check_all_pairs=True)
    assert r4 == (2, 3, 9)
    # 5. OPT_SC=2 redundant (m=6, M=24, WC_SUBMOD=False)
    r5 = verify_instance("opt2_redund", 3, [(0, 1), (1, 2), (0,)], check_all_pairs=False)
    assert r5 == (2, 3, 24)
    # 6. OPT_SC=3 disjoint singletons doubled (m=6, M=48, WC_SUBMOD=False)
    r6 = verify_instance("opt3_disjoint", 3, [(0,), (1,), (2,)], check_all_pairs=False)
    assert r6 == (3, 4, 48)
    # 7. C_4 (N=4, |S|=4, m=8, OPT_SC=2, M=64) DP + extractor + sample oracle check
    r7 = verify_instance("opt2_C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], check_all_pairs=False)
    assert r7 == (2, 3, 64)
    # 8. C_5 (N=5, |S|=5, m=10, OPT_SC=3, M=320) DP + extractor + sample oracle check
    r8 = verify_instance("opt3_C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)], check_all_pairs=False)
    assert r8 == (3, 4, 320)
    # 9. K_4 (N=6 edges, 4 vertex-sets of size 3: OPT_SC=3, c_wc=4)
    k4_sets = [(0, 1, 2), (0, 3, 4), (1, 3, 5), (2, 4, 5)]
    r9 = verify_instance("opt3_K4", 6, k4_sets, check_all_pairs=False)
    assert r9[0] == 3 and r9[1] == 4
    # Exact K_4 Las Vegas without-replacement expectation over all 4! = 24 permutations: 8/3 < 4
    perms = all_perms((0, 1, 2, 3))
    assert len(perms) == 24
    for u in range(6):
        tot_steps = 0
        for perm in perms:
            t = 0
            for idx in perm:
                t = t + 1
                if u in k4_sets[idx]:
                    break
            tot_steps = tot_steps + t + 1  # +1 finishing query on phi_{u, empty}
        # Exact cross-multiplied check: tot_steps / 24 == 8 / 3
        assert tot_steps * 3 == 8 * len(perms), (u, tot_steps)
    inst_count = len((r1, r2, r3a, r3b, r4, r5, r6, r7, r8, r9))
    assert inst_count == 10
    print("SUITE1_BASIC_AND_ORACLES=PASS insts=" + str(inst_count) + " empty_sets=OK sampler=OK")
    print("SUITE2_ADAPT_PROPS=PASS am_sam_as_sas=OK wc_submod_false_ge2=OK")
    print("SUITE3_DP_AND_EXTR=PASS unpruned_m4=OK C4_cwc=3 C5_cwc=4 K4_cwc=4 K4_lv=8/3 all_extractors=OK")


# ==============================================================================
# Suite 4: Theorem 2 multi-copy Q = 2r (r = 2, Q = 4, shared |O| = 2N + 2)
# ==============================================================================

def suite4_multicopy():
    # Base instance: opt2_overlap (N=3, S=[(0,1),(1,2)], m=4, OPT_SC=2, M=9)
    # r=2 copies -> |E^(2)|=8, shared |O|=2*3+2=8, M^2=81, Q=4, eta=1, c_wc = 2*(2+1) = 6
    inst = build_instance(3, [(0, 1), (1, 2)])
    N, _, _, m, _, H, e_star, O_list, M = inst
    assert M == 9 and len(O_list) == 8
    phis1 = enumerate_support(inst)
    # Verify exact product support size M^2 = 81 and Q = 4, eta = 1
    assert M * M == 81
    # Simulate copy-locking adversary on an arbitrary 2-copy policy with exact covered-symbol tracking
    def run_lock_adv(policy_fn):
        T = [set(), set()]
        locked = [None, None]
        cov_sets = [set(), set()]
        transcript = []
        while len(cov_sets[0]) < 2 or len(cov_sets[1]) < 2:
            j, e = policy_fn(T, locked, [len(cov_sets[0]), len(cov_sets[1])])
            assert e not in T[j]
            if locked[j] is None:
                T_try = T[j].union((e,))
                if all(H[u].intersection(T_try) for u in range(N)):
                    # First query in copy j completing a hitting set -> pick u_j with H[u_j] cap T[j] == empty
                    u_j = next(u for u in range(N) if not H[u].intersection(T[j]))
                    assert e in H[u_j]
                    # Check consistency with ALL prior '0' responses in copy j!
                    for x in T[j]:
                        assert x not in H[u_j]
                    locked[j] = u_j
                    ans = ("A", u_j) if e == e_star[u_j] else ("B", u_j)
                    T[j].add(e)
                    cov_sets[j].update(cov_of_outcome(ans))
                else:
                    ans = ("0",)
                    T[j].add(e)
            else:
                u_j = locked[j]
                if e == e_star[u_j]:
                    ans = ("A", u_j)
                elif e in H[u_j]:
                    ans = ("B", u_j)
                else:
                    ans = ("0",)
                T[j].add(e)
                cov_sets[j].update(cov_of_outcome(ans))
            transcript.append((j, e, ans))
        # Verify full realization (phi_{u0,empty}, phi_{u1,empty}) is in (Phi^+)^2 and matches transcript!
        full_phis = []
        for j in range(2):
            uj = locked[j]
            assert uj is not None
            ph = tuple(
                ("A", uj) if e == e_star[uj] else (("B", uj) if e in H[uj] else ("0",))
                for e in range(m)
            )
            assert ph in phis1
            full_phis.append(ph)
        for j, e, ans in transcript:
            assert full_phis[j][e] == ans
        assert len(transcript) == len(T[0]) + len(T[1])
        return len(transcript), len(T[0]), len(T[1])

    # Policy 1: optimal copy-by-copy (using hitting set {0, 2} of size OPT_SC=2)
    def opt_pol(T, locked, cov):
        for j in range(2):
            if cov[j] == 2:
                continue
            if locked[j] is not None:
                uj = locked[j]
                # Query complementary element in H[uj]
                for e in sorted(H[uj]):
                    if e not in T[j]:
                        return j, e
            for e in (0, 2):
                if e not in T[j]:
                    return j, e
        raise AssertionError("unreachable")

    # Policy 2: interleaved sub-optimal (queries all of E before copy 2 finishes)
    def inter_pol(T, locked, cov):
        for j in (0, 1):
            if cov[j] == 0:
                for e in (1, 0, 2, 3):
                    if e not in T[j]:
                        return j, e
        for j in (0, 1):
            if cov[j] == 1:
                uj = locked[j]
                for e in sorted(H[uj]):
                    if e not in T[j]:
                        return j, e
        raise AssertionError("unreachable")

    c_opt, l0, l1 = run_lock_adv(opt_pol)
    assert c_opt == 6 and l0 == 3 and l1 == 3  # r*(OPT_SC + 1) = 2*(2+1) = 6!
    c_int, i0, i1 = run_lock_adv(inter_pol)
    assert c_int >= 6 and i0 >= 3 and i1 >= 3

    # Negative control for exact covered-symbol tracking: after locking to u_j = 2 on e = 2 (('A', 2)),
    # querying e = 1 (outside H[2] = {2, 3}) returns ('0',), leaving coverage 1 (NOT 2)!
    def noncomp_pol(T, locked, cov):
        for j in (0, 1):
            if cov[j] == 2:
                continue
            if locked[j] is not None:
                uj = locked[j]
                # Deliberately query an item outside H[uj] first, then finish inside H[uj]
                for e in (1, 0, 2, 3):
                    if e not in T[j] and e not in H[uj]:
                        return j, e
                for e in sorted(H[uj]):
                    if e not in T[j]:
                        return j, e
            for e in (0, 2):
                if e not in T[j]:
                    return j, e
        raise AssertionError("unreachable")

    c_nc, nc0, nc1 = run_lock_adv(noncomp_pol)
    assert c_nc > 6 and nc0 > 3 and nc1 > 3

    # Exact 2-copy minimax DP (r = 2) on opt1_nonunif (c_wc=4) and opt2_overlap (c_wc=6)
    def exact_dp_2copy(b_inst, b_phis):
        b_m = b_inst[3]
        memo2 = {}

        def step_outs(psij, e):
            candsj = consistent_phis(b_phis, psij)
            return sorted({phi[e] for phi in candsj})

        def dp2(psi0, psi1):
            key = (psi0, psi1)
            if key in memo2:
                return memo2[key]
            g0 = g_val(psi0)
            g1 = g_val(psi1)
            if g0 == 2 and g1 == 2:
                memo2[key] = 0
                return 0
            best = b_m + b_m + 1
            if g0 < 2:
                dom0 = {e for e, _ in psi0}
                for e in range(b_m):
                    if e in dom0:
                        continue
                    wc = 0
                    for o in step_outs(psi0, e):
                        val = dp2(tuple(sorted(psi0 + ((e, o),))), psi1)
                        if val > wc:
                            wc = val
                    if 1 + wc < best:
                        best = 1 + wc
            if g1 < 2:
                dom1 = {e for e, _ in psi1}
                for e in range(b_m):
                    if e in dom1:
                        continue
                    wc = 0
                    for o in step_outs(psi1, e):
                        val = dp2(psi0, tuple(sorted(psi1 + ((e, o),))))
                        if val > wc:
                            wc = val
                    if 1 + wc < best:
                        best = 1 + wc
            memo2[key] = best
            return best

        return dp2((), ())

    inst_o1 = build_instance(2, [(0, 1), (0,)])
    dp2_o1 = exact_dp_2copy(inst_o1, enumerate_support(inst_o1))
    assert dp2_o1 == 4
    dp2_o2 = exact_dp_2copy(inst, phis1)
    assert dp2_o2 == 6

    # Genuine 2-copy product marginal & strong AM/AS verification directly over (Phi^+)^2 (M^2 = 81)
    phis2 = [(ph0, ph1) for ph0 in phis1 for ph1 in phis1]
    assert len(phis2) == 81
    p_samples = [(), ((0, ("0",)),), ((0, ("A", 0)),), ((1, ("B", 0)),)]
    # Verify p_samples actually differentiate marginals (non-vacuous!)
    assert oracle_delta_frac(inst, ((0, ("A", 0)),), 2) != oracle_delta_frac(inst, ((0, ("0",)),), 2)
    checked_prod = 0
    for p0 in p_samples:
        c0 = consistent_phis(phis1, p0)
        if not c0:
            continue
        for p1 in p_samples:
            c1 = consistent_phis(phis1, p1)
            if not c1:
                continue
            cands2 = [(ph0, ph1) for ph0, ph1 in phis2 if ph0 in c0 and ph1 in c1]
            assert len(cands2) == len(c0) * len(c1)
            g_base = g_val(p0) + g_val(p1)
            for copy_j in (0, 1):
                pj = p0 if copy_j == 0 else p1
                domj = {x for x, _ in pj}
                for e in range(m):
                    if e in domj:
                        continue
                    s_prod = 0
                    for ph0, ph1 in cands2:
                        if copy_j == 0:
                            gn = g_val(p0 + ((e, ph0[e]),)) + g_val(p1)
                        else:
                            gn = g_val(p0) + g_val(p1 + ((e, ph1[e]),))
                        assert gn >= g_base  # strong adaptive monotonicity
                        s_prod = s_prod + (gn - g_base)
                    n_b, d_b = oracle_delta_frac(inst, pj, e)
                    assert s_prod * d_b == n_b * len(cands2)
                    checked_prod = checked_prod + 1
    assert checked_prod > 0
    # Verify strong adaptive submodularity directly on (Phi^+)^2 for a comparable pair (psi <= psi')
    p_lo = ((), ())
    p_hi = (((0, ("0",)),), ((0, ("A", 0)),))
    c_hi = [(ph0, ph1) for ph0 in consistent_phis(phis1, p_hi[0]) for ph1 in consistent_phis(phis1, p_hi[1])]
    for copy_j in (0, 1):
        for e in (1, 2, 3):
            s_sem = 0
            s_hi = 0
            g_hi = g_val(p_hi[0]) + g_val(p_hi[1])
            for ph0, ph1 in c_hi:
                if copy_j == 0:
                    s_sem = s_sem + g_val(((e, ph0[e]),))
                    s_hi = s_hi + (g_val(p_hi[0] + ((e, ph0[e]),)) + g_val(p_hi[1]) - g_hi)
                else:
                    s_sem = s_sem + g_val(((e, ph1[e]),))
                    s_hi = s_hi + (g_val(p_hi[0]) + g_val(p_hi[1] + ((e, ph1[e]),)) - g_hi)
            assert s_sem >= s_hi
            nb_lo, db_lo = oracle_delta_frac(inst, p_lo[copy_j], e)
            assert nb_lo * len(c_hi) >= s_hi * db_lo
    print(
        "SUITE4_MULTICOPY=PASS r=2 Q=4 shared_O=8 M2=81 lock_opt=6 lock_inter="
        + str(c_int)
        + " lock_nc="
        + str(c_nc)
        + " dp2=4,6 prod_marg="
        + str(checked_prod)
    )


# ==============================================================================
# Suite 5: Dinur-Steurer D = ceil(2C) + 7 and Theorem 1/2 integer inequalities
# ==============================================================================

def suite5_ineq_ds():
    for C in (1, 2, 5, 10):
        D = 2 * C + 7
        assert D >= 8
        assert D - 4 >= 2 * C + 3
        # Check exact inequality: C*(1 + 1/D)*(2 + 1/D) < 2C + 3/2 + 1/16 < 2C + 3 <= D - 4
        # Cross-multiplied by 16 * D^2:
        lhs = 16 * C * (D + 1) * (2 * D + 1)
        mid1 = 16 * (2 * C * D * D + 3 * C * D + C)
        assert lhs == mid1
        assert 6 * C < 3 * D       # 3C/D < 3/2
        assert 16 * C < D * D      # C/D^2 < 1/16
        mid2 = (32 * C + 25) * D * D
        rhs = 16 * (D - 4) * D * D
        assert lhs < mid2 < rhs

    # Theorem 1(1): (1 - eps)*(1 + eps/2)*(1 + eps/8) < 1 - eps/4 for eps = 1/k (k=2,4,10,100)
    for k in (2, 4, 10, 100):
        # Multiply by 16 * k^3:
        lhs = (k - 1) * (2 * k + 1) * (8 * k + 1)
        rhs = 4 * k * k * (4 * k - 1)
        assert lhs < rhs, (k, lhs, rhs)

    # Theorem 2(2): (3/8)*(1 + 1/5) = 9/20 < 1/2
    assert 3 * 6 == 18 and 8 * 5 == 40 and 18 * 2 < 40
    print("SUITE5_INEQ_DS=PASS C_cases=[1,2,5,10] eps_cases=4 thm2_9_20_lt_half=OK")


def main():
    ast_self_audit()
    suite1_2_3()
    suite4_multicopy()
    suite5_ineq_ds()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
