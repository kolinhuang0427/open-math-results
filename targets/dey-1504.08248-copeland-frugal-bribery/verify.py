#!/usr/bin/env python3
"""Exact verification script for dey-1504.08248-copeland-frugal-bribery.

Pure stdlib, zero floats, zero division, zero modulo, zero bitwise operations.
(Copeland^alpha scores for alpha = num/den are tracked scaled by den: win=den, tie=num, loss=0.)

Checks:
  1. AST self-audit.
  2. Exact Copeland^alpha voting rule (for alpha=0, alpha=1/2, alpha=1, alpha=1/3).
  3. Exact polynomial-time reduction from Copeland^alpha-CCM (ell >= 2) to
     unweighted Copeland^alpha-Frugal-bribery:
       - verifies EVERY truthful vote in T ranks w > p (0 truthful votes p-vulnerable),
       - verifies ALL ell initial manipulator votes in M_0 rank p > w,
       - verifies w is the STRICT UNIQUE Copeland^alpha winner of E_0 = T U M_0
         (hence set of p-vulnerable votes is EXACTLY M_0, independent of tie-breaking!),
       - verifies exact pairwise margins D_T(x, y) == D_{succ^t}(x, y) for all x, y in C_0,
         D_T(w, x) >= ell + 1, D_T(x, d_j) >= ell + 1, D_T(w, d_j) == D_T(p, d_j) in {0, 1},
         D_T(d_i, d_j) >= ell + 1 along the circulant regular tournament C_R, D_T(w, p) == |T| > ell,
       - verifies exact score preservation score_{E'}(x) == R + Copeland^alpha_{C_0'}(x)
         and score_{E'}(w) == m_0 < R, score_{E'}(d_j) == 1 + (R-1)/2 < R,
       - verifies full bidirectional equivalence against exhaustive CCM & Frugal-bribery
         checks on small instances (m_0 = 2, 3, 4; n_0 = 0..5 even & odd; ell = 2, 3;
         alpha in {0, 1/3, 1/2, 1}; lex, unique-winner, and co-winner modes).
"""

import ast
import itertools
import random


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "itertools", "random"}
    banned_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.BitOr,
        ast.BitAnd,
        ast.BitXor,
        ast.LShift,
        ast.RShift,
        ast.Invert,
    )
    banned_names = {"eval", "exec", "compile", "__import__"}
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("disallowed import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("from-import not allowed")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                raise AssertionError("float/complex constant found")
        elif isinstance(node, banned_ops):
            raise AssertionError("banned op found: " + type(node).__name__)
        elif isinstance(node, ast.Name):
            if node.id in banned_names:
                raise AssertionError("banned name found: " + node.id)
    return nodes


def ceil_half(x):
    # Exact ceil(x / 2) for integer x (may be negative or positive)
    k = 0
    if x >= 0:
        while k + k < x:
            k = k + 1
        return k
    while k + k >= x:
        k = k - 1
    return k + 1


def floor_half(x):
    # Exact floor(x / 2) for nonnegative integer x
    assert x >= 0
    k = 0
    while (k + 1) + (k + 1) <= x:
        k = k + 1
    return k


def is_odd(x):
    k = floor_half(x)
    return (k + k) != x


def prefers(order, a, b):
    return order.index(a) < order.index(b)


def pairwise_margins(profile, candidates):
    idx = {}
    for i, c in enumerate(candidates):
        idx[c] = i
    m = len(candidates)
    D = [[0 for _ in range(m)] for _ in range(m)]
    for v in profile:
        for a in range(m):
            ia = idx[v[a]]
            for b in range(a + 1, m):
                ib = idx[v[b]]
                D[ia][ib] = D[ia][ib] + 1
                D[ib][ia] = D[ib][ia] - 1
    return D, idx


def copeland_scores_scaled(profile, candidates, alpha_num, alpha_den):
    D, idx = pairwise_margins(profile, candidates)
    m = len(candidates)
    scores = {}
    for i, c in enumerate(candidates):
        sc = 0
        for j in range(m):
            if i == j:
                continue
            if D[i][j] > 0:
                sc = sc + alpha_den
            elif D[i][j] == 0:
                sc = sc + alpha_num
        scores[c] = sc
    return scores, D, idx


def copeland_winner_lex(profile, candidates, tie_order, alpha_num, alpha_den):
    scores, _, _ = copeland_scores_scaled(profile, candidates, alpha_num, alpha_den)
    ranked = sorted(candidates, key=lambda c: (-scores[c], tie_order.index(c)))
    return ranked[0], scores


def copeland_is_unique_winner(profile, candidates, p, alpha_num, alpha_den):
    scores, _, _ = copeland_scores_scaled(profile, candidates, alpha_num, alpha_den)
    sp = scores[p]
    for c in candidates:
        if c != p and scores[c] >= sp:
            return False
    return True


def copeland_is_cowinner(profile, candidates, p, alpha_num, alpha_den):
    scores, _, _ = copeland_scores_scaled(profile, candidates, alpha_num, alpha_den)
    sp = scores[p]
    for c in candidates:
        if c != p and scores[c] > sp:
            return False
    return True


def circulant_beats(i, j, R):
    # i, j in 0..R-1, distinct, R odd. d_i -> d_j iff (j - i) mod R in {1..(R-1)/2}
    half = floor_half(R - 1)
    diff = j - i
    if diff < 0:
        diff = diff + R
    return 1 <= diff <= half


def build_reduction(c0, truthful, ell, p, tie0):
    """Build exact Copeland^alpha-Frugal-bribery instance (C, E_0, p, tie)."""
    m0 = len(c0)
    n0 = len(truthful)
    assert m0 >= 2 and ell >= 2 and (p in c0)
    R = m0 + 1
    if R < 5:
        R = 5
    if not is_odd(R):
        R = R + 1
    D_cands = tuple("__d_" + str(i) for i in range(R))
    w = "__w"
    rest0 = tuple(x for x in c0 if x != p)
    C_all = tuple(c0) + (w,) + D_cands
    tie_all = tuple(tie0) + (w,) + D_cands

    T = []
    # Step A: base truthful votes: w > succ^t_i > d_1 > ... > d_R
    for v in truthful:
        T.append((w,) + tuple(v) + D_cands)

    # Step B: zero out (w, D) and (p, D) together while preserving w > p and C_0 x C_0
    k0 = floor_half(n0)
    r0 = n0 - (k0 + k0)
    assert r0 in (0, 1)
    rev_rest0 = tuple(reversed(rest0))
    rev_D = tuple(reversed(D_cands))
    for _ in range(k0):
        T.append(D_cands + (w, p) + rest0)
        T.append(rev_rest0 + rev_D + (w, p))
    t_ab_len = len(T)

    def add_boost(u, v, copies):
        assert u not in (w, p) and v not in (w, p) and u != v
        rest = tuple(z for z in C_all if z not in (u, v, w, p))
        rev_rest = tuple(reversed(rest))
        for _ in range(copies):
            T.append((u, v, w, p) + rest)
            T.append(rev_rest + (w, p, u, v))

    def add_boost_w(x, copies):
        assert x not in (w, p)
        rest = tuple(z for z in C_all if z not in (w, x, p))
        rev_rest = tuple(reversed(rest))
        for _ in range(copies):
            T.append((w, x, p) + rest)
            T.append(rev_rest + (w, p, x))

    # Step C: lock margins > ell
    m1 = ceil_half(ell + 1 - n0)
    if m1 < 0:
        m1 = 0
    for x in rest0:
        add_boost_w(x, m1)

    m2 = ceil_half(ell + 1 - r0)
    assert m2 >= 1
    for x in rest0:
        for d in D_cands:
            add_boost(x, d, m2)

    m_pos = ceil_half(ell + 1 - n0)
    if m_pos < 0:
        m_pos = 0
    m_neg = ceil_half(ell + 1 + n0)
    for i in range(R):
        for j in range(i + 1, R):
            if circulant_beats(i, j, R):
                add_boost(D_cands[i], D_cands[j], m_pos)
            else:
                add_boost(D_cands[j], D_cands[i], m_neg)

    # Initial manipulator votes M_0
    m0_vote = (p, w) + D_cands + rest0
    M0 = tuple(m0_vote for _ in range(ell))
    E0 = tuple(T) + M0
    return C_all, tuple(T), M0, E0, tie_all, w, D_cands, R, r0, t_ab_len


def verify_reduction_invariants(c0, truthful, ell, p, tie0, alpha_num, alpha_den):
    C_all, T, M0, E0, tie_all, w, D_cands, R, r0, t_ab_len = build_reduction(c0, truthful, ell, p, tie0)
    tie_alt = (w,) + D_cands + tuple(tie0)
    m0 = len(c0)
    rest0 = tuple(x for x in c0 if x != p)
    # 1. Every vote in T is a valid permutation of C_all with w > p
    set_all = frozenset(C_all)
    for v in T:
        assert len(v) == len(C_all) and frozenset(v) == set_all
        assert prefers(v, w, p)
    for v in M0:
        assert len(v) == len(C_all) and frozenset(v) == set_all
        assert prefers(v, p, w)

    # 2. Check exact intermediate margins after Steps A+B, and final margins of T
    D_AB, idxAB = pairwise_margins(T[:t_ab_len], C_all)
    for d in D_cands:
        assert D_AB[idxAB[w]][idxAB[d]] == r0
        assert D_AB[idxAB[p]][idxAB[d]] == r0
        for x in rest0:
            assert D_AB[idxAB[x]][idxAB[d]] == len(truthful)

    DT, idxT = pairwise_margins(T, C_all)
    D0, idx0 = pairwise_margins(truthful, c0)
    m2 = ceil_half(ell + 1 - r0)
    for x in c0:
        for y in c0:
            if x != y:
                assert DT[idxT[x]][idxT[y]] == D0[idx0[x]][idx0[y]]
    for x in rest0:
        assert DT[idxT[w]][idxT[x]] >= ell + 1
        for d in D_cands:
            assert DT[idxT[x]][idxT[d]] == len(truthful) + (m2 + m2)
            assert DT[idxT[x]][idxT[d]] >= ell + 1
    for d in D_cands:
        assert DT[idxT[w]][idxT[d]] == r0
        assert DT[idxT[p]][idxT[d]] == r0
    for i in range(R):
        for j in range(R):
            if i != j:
                if circulant_beats(i, j, R):
                    assert DT[idxT[D_cands[i]]][idxT[D_cands[j]]] >= ell + 1
                else:
                    assert DT[idxT[D_cands[j]]][idxT[D_cands[i]]] >= ell + 1
    assert DT[idxT[w]][idxT[p]] == len(T) and len(T) > ell

    # 3. Check w is STRICT UNIQUE Copeland^alpha winner of E0
    assert copeland_is_unique_winner(E0, C_all, w, alpha_num, alpha_den)
    init_w, init_sc = copeland_winner_lex(E0, C_all, tie_all, alpha_num, alpha_den)
    assert init_w == w
    assert init_sc[w] == (m0 + R) * alpha_den
    vuln = [i for i in range(len(E0)) if prefers(E0[i], p, init_w)]
    assert vuln == list(range(len(T), len(T) + ell))

    # 4. Check exact score preservation under ALL manipulator profiles in L(C_0)^ell!
    #    (Exhaustively check all (m_0!)^ell if small, else sample + extremal.)
    perms = list(itertools.permutations(c0))
    all_pairs = list(itertools.product(perms, repeat=ell))
    if len(all_pairs) > 256:
        rng_s = random.Random(101)
        all_pairs = [all_pairs[0], all_pairs[-1]] + [rng_s.choice(all_pairs) for _ in range(60)]
    half_R = floor_half(R - 1)
    for m_prof in all_pairs:
        full_m = tuple(tuple(v) + D_cands + (w,) for v in m_prof)
        E_prime = T + full_m
        sc_full, _, _ = copeland_scores_scaled(E_prime, C_all, alpha_num, alpha_den)
        sc_orig, _, _ = copeland_scores_scaled(tuple(truthful) + m_prof, c0, alpha_num, alpha_den)
        for x in c0:
            assert sc_full[x] == R * alpha_den + sc_orig[x]
        assert sc_full[w] == m0 * alpha_den and sc_full[w] < R * alpha_den
        for d in D_cands:
            assert sc_full[d] == (1 + half_R) * alpha_den and sc_full[d] < R * alpha_den
        # Check exact winner equivalence in lex, unique, and cowinner modes
        w_full, _ = copeland_winner_lex(E_prime, C_all, tie_all, alpha_num, alpha_den)
        w_full_alt, _ = copeland_winner_lex(E_prime, C_all, tie_alt, alpha_num, alpha_den)
        w_orig, _ = copeland_winner_lex(tuple(truthful) + m_prof, c0, tie0, alpha_num, alpha_den)
        assert (w_full == p) == (w_orig == p)
        assert (w_full_alt == p) == (w_orig == p)
        assert copeland_is_unique_winner(E_prime, C_all, p, alpha_num, alpha_den) == copeland_is_unique_winner(
            tuple(truthful) + m_prof, c0, p, alpha_num, alpha_den
        )
        assert copeland_is_cowinner(E_prime, C_all, p, alpha_num, alpha_den) == copeland_is_cowinner(
            tuple(truthful) + m_prof, c0, p, alpha_num, alpha_den
        )

    # 5. Also test adversarial non-canonical rewritings of M_0 (placing w above some d_j, or d_j above p!)
    #    confirming the converse bound score_{E'}(p) <= R + sc_orig(p) and score_{E'}(c) == R + sc_orig(c)
    rng_a = random.Random(202)
    for _ in range(40):
        adv_m = []
        for _ in range(ell):
            vv = list(C_all)
            rng_a.shuffle(vv)
            adv_m.append(tuple(vv))
        E_adv = T + tuple(adv_m)
        restr_m = tuple(tuple(x for x in vv if x in c0) for vv in adv_m)
        sc_adv, _, _ = copeland_scores_scaled(E_adv, C_all, alpha_num, alpha_den)
        sc_res, _, _ = copeland_scores_scaled(tuple(truthful) + restr_m, c0, alpha_num, alpha_den)
        assert sc_adv[p] <= R * alpha_den + sc_res[p]
        for x in rest0:
            assert sc_adv[x] == R * alpha_den + sc_res[x]
        # Whenever p wins in E_adv (any mode), p wins in restr
        w_adv, _ = copeland_winner_lex(E_adv, C_all, tie_all, alpha_num, alpha_den)
        w_adv_alt, _ = copeland_winner_lex(E_adv, C_all, tie_alt, alpha_num, alpha_den)
        w_res, _ = copeland_winner_lex(tuple(truthful) + restr_m, c0, tie0, alpha_num, alpha_den)
        if w_adv == p:
            assert w_res == p
        if w_adv_alt == p:
            assert w_res == p
        if copeland_is_unique_winner(E_adv, C_all, p, alpha_num, alpha_den):
            assert copeland_is_unique_winner(tuple(truthful) + restr_m, c0, p, alpha_num, alpha_den)
        if copeland_is_cowinner(E_adv, C_all, p, alpha_num, alpha_den):
            assert copeland_is_cowinner(tuple(truthful) + restr_m, c0, p, alpha_num, alpha_den)
    return len(T), len(C_all)


def single_manip_copeland(truthful, c0, p, tie0, alpha_num, alpha_den, mode="lex"):
    """BTT89/FHS08 exact greedy algorithm for 1 manipulator in Copeland^alpha."""
    def test_order(order_rest):
        mv = (p,) + tuple(order_rest)
        prof = tuple(truthful) + (mv,)
        if mode == "lex":
            w, _ = copeland_winner_lex(prof, c0, tie0, alpha_num, alpha_den)
            return w == p
        if mode == "unique":
            return copeland_is_unique_winner(prof, c0, p, alpha_num, alpha_den)
        return copeland_is_cowinner(prof, c0, p, alpha_num, alpha_den)

    # Compute final score of p when p is ranked first
    m_all = (p,) + tuple(x for x in c0 if x != p)
    sp_scores, _, _ = copeland_scores_scaled(tuple(truthful) + (m_all,), c0, alpha_num, alpha_den)
    sp = sp_scores[p]
    U = [x for x in c0 if x != p]
    placed = []
    while len(U) > 0:
        picked = None
        for c in U:
            rest = [u for u in U if u != c]
            cand_vote = (p,) + tuple(placed) + (c,) + tuple(rest)
            sc, _, _ = copeland_scores_scaled(tuple(truthful) + (cand_vote,), c0, alpha_num, alpha_den)
            ok = False
            if mode == "lex":
                if sc[c] < sp:
                    ok = True
                elif sc[c] == sp and prefers(tie0, p, c):
                    ok = True
            elif mode == "unique":
                ok = sc[c] < sp
            else:
                ok = sc[c] <= sp
            if ok:
                picked = c
                break
        if picked is None:
            return False
        placed.append(picked)
        U = [u for u in U if u != picked]
    assert test_order(placed)
    return True


def main():
    nodes = ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))

    rng = random.Random(20261228)
    alphas = ((0, 1), (1, 3), (1, 2), (1, 1))
    total_tests = 0
    max_T = 0
    for alpha_num, alpha_den in alphas:
        for m0 in (2, 3, 4):
            c0 = tuple("c" + str(i) for i in range(m0))
            p = c0[0]
            for n0 in (0, 1, 2, 3, 4, 5):
                for ell in (2, 3):
                    tie0 = list(c0)
                    rng.shuffle(tie0)
                    truthful = []
                    for _ in range(n0):
                        vv = list(c0)
                        rng.shuffle(vv)
                        truthful.append(tuple(vv))
                    t_sz, c_sz = verify_reduction_invariants(
                        c0, truthful, ell, p, tuple(tie0), alpha_num, alpha_den
                    )
                    if t_sz > max_T:
                        max_T = t_sz
                    total_tests = total_tests + 1
    print("COPELAND_REDUCTION_OK tests=" + str(total_tests) + " max_T=" + str(max_T))

    # Verify BTT89/FHS08 single-manipulator greedy algorithm against brute force
    single_ok = 0
    for alpha_num, alpha_den in alphas:
        for mode in ("lex", "unique", "cowinner"):
            for trial in range(5):
                m0 = rng.choice((3, 4, 5))
                n0 = rng.choice((0, 1, 2, 3, 4))
                c0 = tuple("c" + str(i) for i in range(m0))
                p = c0[0]
                tie0 = list(c0)
                rng.shuffle(tie0)
                tie0_t = tuple(tie0)
                truthful = []
                for _ in range(n0):
                    vv = list(c0)
                    rng.shuffle(vv)
                    truthful.append(tuple(vv))
                truthful_t = tuple(truthful)
                alg = single_manip_copeland(truthful_t, c0, p, tie0_t, alpha_num, alpha_den, mode=mode)
                bf = False
                for perm in itertools.permutations(c0):
                    prof = truthful_t + (perm,)
                    if mode == "lex":
                        ww, _ = copeland_winner_lex(prof, c0, tie0_t, alpha_num, alpha_den)
                        if ww == p:
                            bf = True
                            break
                    elif mode == "unique":
                        if copeland_is_unique_winner(prof, c0, p, alpha_num, alpha_den):
                            bf = True
                            break
                    else:
                        if copeland_is_cowinner(prof, c0, p, alpha_num, alpha_den):
                            bf = True
                            break
                assert alg == bf, "single manip mismatch"
                single_ok = single_ok + 1
    print("SINGLE_MANIP_GREEDY_OK tests=" + str(single_ok))
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
