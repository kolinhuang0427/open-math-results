#!/usr/bin/env python3
"""Exact zero-float verifier for targets/krebs-1505.01964-teamctl-ef-undef.

Checks:
  suite_0_ast_audit                 Zero banned float/complex/div/pow/mod/eval/exec AST nodes.
  suite_1_main_lemma_exhaustive     Exact period-N synchronous evaluation on K_N for random NNF
                                    TeamCTL(or_bool, U, W, R, X, top, bot, p, q, ~p, ~q)
                                    formulas: sat(S) => sat(S | {b}) whenever |S| > C(phi).
  suite_2_sharpness_and_nonclaim    Proposition 1a (phi_N separates S from S | {b} on K_N,
                                    N = 1..6), Theorem 1 EF p witness, and non-claim formula
                                    ~(top v (~bot & AG ~p)) matching classical EF p on all subsets.
  suite_3_theorem_2_and_cor1b       Theorem 2 (4-state model for literal Conjecture 13,
                                    two W-branch-mixing regressions, and Corollary 9
                                    on 200 random formulas) + Corollary 1b
                                    propositional set-based generalized atoms (dep, const,
                                    inc, exc, ind, NE) on K_N.
  suite_4_multiset_split_sanity     Direct multiset-team evaluator (disjoint multiset splits)
                                    and lax overlapping-cover evaluator (incl. non-DC atoms
                                    NE, inc, ind) checking sat(S) => sat(S | {b}).
"""

import ast
import os
import random


def suite_0_ast_audit():
    path = os.path.abspath(__file__)
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    banned_names = (
        "fl" + "oat",
        "comp" + "lex",
        "Dec" + "imal",
        "Frac" + "tion",
        "ev" + "al",
        "ex" + "ec",
        "com" + "pile",
    )
    banned_ops = (ast.Div, ast.FloorDiv, ast.Pow, ast.Mod)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and not isinstance(
            node.value, (int, bool, str, bytes, type(None))
        ):
            bad.append(("const", getattr(node, "lineno", 0), repr(node.value)))
        elif isinstance(node, ast.Name) and node.id in banned_names:
            bad.append(("name", getattr(node, "lineno", 0), node.id))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned_ops):
            bad.append(("binop", getattr(node, "lineno", 0), type(node.op).__name__))
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, banned_ops):
            bad.append(("augop", getattr(node, "lineno", 0), type(node.op).__name__))
    assert not bad, f"AST_BAD: {bad}"
    print("AST_BAD: []")
    print("PASS suite_0_ast_audit")


# ---------------------------------------------------------------------------
# Formula AST (tuples)
#   ("lit", name, polarity)     polarity True=pos, False=neg
#   ("const", val)              True=top, False=bot
#   ("atom", kind, args)        propositional set-based generalized atom
#   ("and", f1, f2)
#   ("or", f1, f2)              splitjunction
#   ("bor", f1, f2)             Boolean disjunction
#   ("X", quant, f1)            EX / AX (coincide on deterministic K_N)
#   ("U", quant, f1, f2)        EU / AU
#   ("W", quant, f1, f2)        EW / AW
#   ("R", quant, f1, f2)        ER / AR
#   ("cneg", f1)                contradictory negation (non-claim suite only)
# ---------------------------------------------------------------------------


def thresh_C(phi):
    op = phi[0]
    if op == "lit":
        return 1 if (phi[1] == "p" and phi[2]) else 0
    if op == "const":
        return 0
    if op == "atom":
        return 1
    if op in ("and", "bor"):
        c1 = thresh_C(phi[1])
        c2 = thresh_C(phi[2])
        return c1 if c1 >= c2 else c2
    if op == "or":
        return thresh_C(phi[1]) + thresh_C(phi[2])
    if op == "X":
        return thresh_C(phi[2])
    if op in ("U", "W", "R"):
        c1 = thresh_C(phi[2])
        c2 = thresh_C(phi[3])
        return c1 if c1 >= c2 else c2
    raise ValueError(f"unexpected op in thresh_C: {op}")


# ---------------------------------------------------------------------------
# Bitmask representation of subsets of W_N = {0..N-1, N} where N is sink b.
# State 0 has {p}; states 1..N have empty valuation.
# ---------------------------------------------------------------------------


def shift_kn(mask, N):
    cyc_mask = (1 << N) - 1
    cyc = mask & cyc_mask
    has_b = (mask >> N) & 1
    # c_i -> c_{(i+1) mod N}
    low = (cyc << 1) & cyc_mask
    wrap = (cyc >> (N - 1)) & 1
    nxt = low | wrap
    if has_b:
        nxt |= 1 << N
    return nxt


def val_of_state_kn(w):
    # Returns tuple (p_bit, q_bit)
    return (1, 0) if w == 0 else (0, 0)


def eval_prop_atom(kind, mask, N):
    if kind == "NE":
        return mask != 0
    # Collect distinct valuations over (p, q) in mask
    vals = set()
    w = 0
    m = mask
    while m:
        if m & 1:
            vals.add(val_of_state_kn(w))
        m = m >> 1
        w += 1
    if not vals:
        return True
    if kind == "dep_pq":
        # p functionally determines q
        seen = {}
        for vp, vq in vals:
            if vp in seen and seen[vp] != vq:
                return False
            seen[vp] = vq
        return True
    if kind == "const_p":
        return len({vp for vp, _ in vals}) <= 1
    if kind == "inc_pq":
        ps = {vp for vp, _ in vals}
        qs = {vq for _, vq in vals}
        return ps.issubset(qs)
    if kind == "exc_pq":
        ps = {vp for vp, _ in vals}
        qs = {vq for _, vq in vals}
        return len(ps & qs) == 0
    if kind == "ind_pq":
        ps = {vp for vp, _ in vals}
        qs = {vq for _, vq in vals}
        for vp in ps:
            for vq in qs:
                if (vp, vq) not in vals:
                    return False
        return True
    raise ValueError(f"unknown atom kind: {kind}")


def eval_kn_table(phi, N):
    """Exact synchronous evaluation table over ALL 2^{N+1} subsets of W_N."""
    if phi in _kn_cache.get(N, {}):
        return _kn_cache[N][phi]
    total = 1 << (N + 1)
    op = phi[0]
    res = [False] * total
    if op == "const":
        if phi[1]:
            res = [True] * total
        else:
            res[0] = True
    elif op == "lit":
        name, pol = phi[1], phi[2]
        for m in range(total):
            if name == "p":
                # p holds iff mask subseteq {0}
                res[m] = (m & ~1) == 0 if pol else (m & 1) == 0
            else:
                # q is false everywhere on K_N
                res[m] = (m == 0) if pol else True
    elif op == "atom":
        kind = phi[1]
        for m in range(total):
            res[m] = eval_prop_atom(kind, m, N)
    elif op == "and":
        t1 = eval_kn_table(phi[1], N)
        t2 = eval_kn_table(phi[2], N)
        for m in range(total):
            res[m] = t1[m] and t2[m]
    elif op == "bor":
        t1 = eval_kn_table(phi[1], N)
        t2 = eval_kn_table(phi[2], N)
        for m in range(total):
            res[m] = t1[m] or t2[m]
    elif op == "cneg":
        t1 = eval_kn_table(phi[1], N)
        for m in range(total):
            res[m] = not t1[m]
    elif op == "or":
        t1 = eval_kn_table(phi[1], N)
        t2 = eval_kn_table(phi[2], N)
        # Partition m = s1 | s2, s1 & s2 == 0
        for m in range(total):
            sub = m
            ok = False
            while True:
                if t1[sub] and t2[m ^ sub]:
                    ok = True
                    break
                if sub == 0:
                    break
                sub = (sub - 1) & m
            res[m] = ok
    elif op == "X":
        t1 = eval_kn_table(phi[2], N)
        for m in range(total):
            res[m] = t1[shift_kn(m, N)]
    elif op == "U":
        t1 = eval_kn_table(phi[2], N)
        t2 = eval_kn_table(phi[3], N)
        for m in range(total):
            cur = m
            ok = False
            for _ in range(N):
                if t2[cur]:
                    ok = True
                    break
                if not t1[cur]:
                    break
                cur = shift_kn(cur, N)
            res[m] = ok
    elif op == "W":
        t1 = eval_kn_table(phi[2], N)
        t2 = eval_kn_table(phi[3], N)
        for m in range(total):
            cur = m
            all_phi1 = True
            u_ok = False
            for _ in range(N):
                if t2[cur] and all_phi1:
                    u_ok = True
                    break
                if not t1[cur]:
                    all_phi1 = False
                    break
                cur = shift_kn(cur, N)
            res[m] = all_phi1 or u_ok
    elif op == "R":
        t1 = eval_kn_table(phi[2], N)
        t2 = eval_kn_table(phi[3], N)
        for m in range(total):
            cur = m
            seen_phi1 = False
            ok = True
            for _ in range(N):
                if not seen_phi1 and not t2[cur]:
                    ok = False
                    break
                if t1[cur]:
                    seen_phi1 = True
                cur = shift_kn(cur, N)
            res[m] = ok
    else:
        raise ValueError(f"unknown op: {op}")
    _kn_cache.setdefault(N, {})[phi] = res
    return res


_kn_cache = {}


def eval_kn_single(phi, N, mask, memo):
    """Exact single-mask recursive evaluator on K_N (for larger N up to 10)."""
    key = (phi, mask)
    if key in memo:
        return memo[key]
    op = phi[0]
    if op == "const":
        ans = True if phi[1] else (mask == 0)
    elif op == "lit":
        name, pol = phi[1], phi[2]
        if name == "p":
            ans = (mask & ~1) == 0 if pol else (mask & 1) == 0
        else:
            ans = (mask == 0) if pol else True
    elif op == "atom":
        ans = eval_prop_atom(phi[1], mask, N)
    elif op == "and":
        ans = eval_kn_single(phi[1], N, mask, memo) and eval_kn_single(phi[2], N, mask, memo)
    elif op == "bor":
        ans = eval_kn_single(phi[1], N, mask, memo) or eval_kn_single(phi[2], N, mask, memo)
    elif op == "or":
        sub = mask
        ans = False
        while True:
            if eval_kn_single(phi[1], N, sub, memo) and eval_kn_single(phi[2], N, mask ^ sub, memo):
                ans = True
                break
            if sub == 0:
                break
            sub = (sub - 1) & mask
    elif op == "X":
        ans = eval_kn_single(phi[2], N, shift_kn(mask, N), memo)
    elif op == "U":
        cur = mask
        ans = False
        for _ in range(N):
            if eval_kn_single(phi[3], N, cur, memo):
                ans = True
                break
            if not eval_kn_single(phi[2], N, cur, memo):
                break
            cur = shift_kn(cur, N)
    elif op == "W":
        cur = mask
        all_1 = True
        u_ok = False
        for _ in range(N):
            if eval_kn_single(phi[3], N, cur, memo) and all_1:
                u_ok = True
                break
            if not eval_kn_single(phi[2], N, cur, memo):
                all_1 = False
                break
            cur = shift_kn(cur, N)
        ans = all_1 or u_ok
    elif op == "R":
        cur = mask
        seen_1 = False
        ans = True
        for _ in range(N):
            if not seen_1 and not eval_kn_single(phi[3], N, cur, memo):
                ans = False
                break
            if eval_kn_single(phi[2], N, cur, memo):
                seen_1 = True
            cur = shift_kn(cur, N)
    else:
        raise ValueError(op)
    memo[key] = ans
    return ans


def gen_formula(rng, depth, include_atoms=False):
    if depth == 0:
        choices = [
            ("lit", "p", True),
            ("lit", "p", False),
            ("lit", "q", True),
            ("lit", "q", False),
            ("const", True),
            ("const", False),
        ]
        if include_atoms:
            for ak in ("NE", "dep_pq", "const_p", "inc_pq", "exc_pq", "ind_pq"):
                choices.append(("atom", ak, ()))
        return rng.choice(choices)
    op = rng.choice(["and", "or", "bor", "X", "U", "W", "R", "leaf"])
    if op == "leaf":
        return gen_formula(rng, 0, include_atoms)
    q = rng.choice(["E", "A"])
    if op == "X":
        return ("X", q, gen_formula(rng, depth - 1, include_atoms))
    if op in ("U", "W", "R"):
        return (op, q, gen_formula(rng, depth - 1, include_atoms), gen_formula(rng, depth - 1, include_atoms))
    return (op, gen_formula(rng, depth - 1, include_atoms), gen_formula(rng, depth - 1, include_atoms))


def suite_1_main_lemma_exhaustive():
    rng = random.Random(150501964)
    checked_pairs = 0
    true_sat = 0
    formulas_tested = 0
    for _ in range(600):
        phi = gen_formula(rng, rng.randint(0, 3), include_atoms=False)
        c = thresh_C(phi)
        if c > 5:
            continue
        formulas_tested += 1
        # Test at N = max(1, c + 1) and also N = c + 2 when small
        ns = [c + 1]
        if c <= 3:
            ns.append(c + 2)
        for N in ns:
            tbl = eval_kn_table(phi, N)
            for s in range(1 << N):
                if s.bit_count() > c:
                    checked_pairs += 1
                    if tbl[s]:
                        true_sat += 1
                        assert tbl[s | (1 << N)], (
                            f"Main Lemma violated: N={N} c={c} s={s} phi={phi}"
                        )
        if len(_kn_cache.get(6, {})) > 200:
            _kn_cache[6].clear()
    assert formulas_tested >= 400 and true_sat > 500
    print(
        f"STATS suite_1: formulas={formulas_tested} checked_pairs={checked_pairs} sat_true={true_sat}"
    )
    print("PASS suite_1_main_lemma_exhaustive")


def ef_p_formula():
    return ("U", "E", ("const", True), ("lit", "p", True))


def suite_2_sharpness_and_nonclaim():
    efp = ef_p_formula()
    # Proposition 1a: phi_N = OR_{i=0}^{N-1} EX^i p
    for N in range(1, 7):
        phi = ("lit", "p", True)
        cur_x = ("lit", "p", True)
        for _ in range(1, N):
            cur_x = ("X", "E", cur_x)
            phi = ("or", phi, cur_x)
        assert thresh_C(phi) == N
        S = (1 << N) - 1
        Sb = S | (1 << N)
        memo = {}
        assert eval_kn_single(phi, N, S, memo) is True
        assert eval_kn_single(phi, N, Sb, memo) is False
        # Theorem 1 witness: (K_N, S) in F^a_{EF p}, (K_N, S | {b}) not in F^a_{EF p}
        for w in range(N):
            assert eval_kn_single(efp, N, 1 << w, memo) is True
        assert eval_kn_single(efp, N, 1 << N, memo) is False

    # Non-claim: psi = ~(top v (~bot & AG ~p)) defines F^c_{EF p} on all subsets of K_N (N=1..5)
    ag_np = ("W", "A", ("lit", "p", False), ("const", False))
    psi = ("cneg", ("or", ("const", True), ("and", ("cneg", ("const", False)), ag_np)))
    for N in range(1, 6):
        tbl_psi = eval_kn_table(psi, N)
        tbl_efp = eval_kn_table(efp, N)
        for m in range(1 << (N + 1)):
            # Classical EF p holds iff every w in m satisfies EF p
            cls_ok = True
            for w in range(N + 1):
                if (m >> w) & 1:
                    if not tbl_efp[1 << w]:
                        cls_ok = False
                        break
            assert tbl_psi[m] == cls_ok, f"non-claim mismatch N={N} m={m}"
    print("PASS suite_2_sharpness_and_nonclaim")


# ---------------------------------------------------------------------------
# 4-state deterministic model K from Theorem 2 (arXiv:1505.01964v2 L364)
#   W = {0,1,2,3} representing {1,2,3,4}:
#   succ: 0->3, 3->3, 1->2, 2->2;  eta(0)=eta(2)={p}, eta(1)=eta(3)=empty.
# ---------------------------------------------------------------------------


def shift_t2(mask):
    succ = (3, 2, 2, 3)
    out = 0
    for w in range(4):
        if (mask >> w) & 1:
            out |= 1 << succ[w]
    return out


def eval_t2_sync(phi, mask):
    op = phi[0]
    if op == "const":
        return True if phi[1] else (mask == 0)
    if op == "lit":
        name, pol = phi[1], phi[2]
        if name == "p":
            # p holds at states 0 and 2 -> bitmask 0b0101 = 5
            return (mask & ~5) == 0 if pol else (mask & 5) == 0
        return (mask == 0) if pol else True
    if op == "and":
        return eval_t2_sync(phi[1], mask) and eval_t2_sync(phi[2], mask)
    if op == "bor":
        return eval_t2_sync(phi[1], mask) or eval_t2_sync(phi[2], mask)
    if op == "or":
        sub = mask
        while True:
            if eval_t2_sync(phi[1], sub) and eval_t2_sync(phi[2], mask ^ sub):
                return True
            if sub == 0:
                break
            sub = (sub - 1) & mask
        return False
    if op == "X":
        return eval_t2_sync(phi[2], shift_t2(mask))
    if op == "U":
        cur = mask
        for _ in range(5):
            if eval_t2_sync(phi[3], cur):
                return True
            if not eval_t2_sync(phi[2], cur):
                return False
            cur = shift_t2(cur)
        return False
    if op == "W":
        cur = mask
        all_1 = True
        for _ in range(5):
            if eval_t2_sync(phi[3], cur) and all_1:
                return True
            if not eval_t2_sync(phi[2], cur):
                all_1 = False
                break
            cur = shift_t2(cur)
        return all_1
    if op == "R":
        cur = mask
        seen_1 = False
        for _ in range(5):
            if not seen_1 and not eval_t2_sync(phi[3], cur):
                return False
            if eval_t2_sync(phi[2], cur):
                seen_1 = True
            cur = shift_t2(cur)
        return True
    raise ValueError(op)


def eval_t2_async(phi, mask):
    # By exact definition on deterministic K: for U/W, choose k_j independently per w in mask!
    op = phi[0]
    if op == "const":
        return True if phi[1] else (mask == 0)
    if op == "lit":
        return eval_t2_sync(phi, mask)
    if op == "and":
        return eval_t2_async(phi[1], mask) and eval_t2_async(phi[2], mask)
    if op == "or":
        sub = mask
        while True:
            if eval_t2_async(phi[1], sub) and eval_t2_async(phi[2], mask ^ sub):
                return True
            if sub == 0:
                break
            sub = (sub - 1) & mask
        return False
    if op == "X":
        return eval_t2_async(phi[2], shift_t2(mask))
    if op == "U":
        # Since every path reaches a self-loop within 1 step, k_j in {0, 1, 2} covers all!
        ws = [w for w in range(4) if (mask >> w) & 1]
        if not ws:
            return True
        succ = (3, 2, 2, 3)

        def rec(idx, chosen):
            if idx == len(ws):
                psi_mask = 0
                for j, w in enumerate(ws):
                    cw = w
                    for _ in range(chosen[j]):
                        cw = succ[cw]
                    psi_mask |= 1 << cw
                if not eval_t2_async(phi[3], psi_mask):
                    return False
                # Match 1505.01964v2 Union Closure proof (dctl.tex L325) / cor:asynch-single:
                # for each j and each 0 <= i_j < k_j, K, {pi_j(i_j)} |= phi_1.
                for j2, w2 in enumerate(ws):
                    cw = w2
                    for _ in range(chosen[j2]):
                        if not eval_t2_async(phi[2], 1 << cw):
                            return False
                        cw = succ[cw]
                return True
            for k in range(3):
                chosen.append(k)
                if rec(idx + 1, chosen):
                    return True
                chosen.pop()
            return False

        return rec(0, [])
    if op == "W":
        # Per-member asynchronous weak until (intended semantics of Def. 3 / Cor. 9):
        # each state w in the team independently satisfies either G(phi_1) or U(phi_1, phi_2).
        ws = [w for w in range(4) if (mask >> w) & 1]
        if not ws:
            return True
        succ = (3, 2, 2, 3)
        for w in ws:
            # G-branch on singleton w (self-loop reached in 1 step, so i in {0, 1, 2})
            g_ok = True
            cw = w
            for _ in range(3):
                if not eval_t2_async(phi[2], 1 << cw):
                    g_ok = False
                    break
                cw = succ[cw]
            if g_ok:
                continue
            # U-branch on singleton w
            if not eval_t2_async(("U", phi[1], phi[2], phi[3]), 1 << w):
                return False
        return True
    raise ValueError(op)


def suite_3_theorem_2_and_cor1b():
    efp = ef_p_formula()
    # Theorem 2: {{1}} (mask=1) and {{2}} (mask=2) satisfy EF p synchronously,
    # while {{1, 2}} (mask=3) does NOT!
    assert eval_t2_sync(efp, 1) is True
    assert eval_t2_sync(efp, 2) is True
    assert eval_t2_sync(efp, 3) is False
    # Explicit regressions for per-member W branch mixing on K ({1, 2}, mask=3):
    # phi_1 = E[(EX ~p) W (EX p)]: 1 takes G-branch, 2 takes U-branch.
    # phi_2 = E[(EX p) W (EX ~p)]: 1 takes U-branch, 2 takes G-branch.
    w_reg_1 = ("W", "E", ("X", "E", ("lit", "p", False)), ("X", "E", ("lit", "p", True)))
    w_reg_2 = ("W", "E", ("X", "E", ("lit", "p", True)), ("X", "E", ("lit", "p", False)))
    for wr in (w_reg_1, w_reg_2):
        assert eval_t2_async(wr, 1) is True
        assert eval_t2_async(wr, 2) is True
        assert eval_t2_async(wr, 3) is True
    # Verify Corollary 9 directly on exactly 200 random U/W/X formulas over K
    rng = random.Random(240918667)
    checked = 0
    while checked < 200:
        phi = gen_formula(rng, rng.randint(0, 2), include_atoms=False)
        # skip bor and R (not in 1505.01964v2 async definition)
        s_phi = repr(phi)
        if "'bor'" in s_phi or "'R'" in s_phi:
            continue
        checked += 1
        assert eval_t2_async(phi, 3) == (
            eval_t2_async(phi, 1) and eval_t2_async(phi, 2)
        ), f"Corollary 9 mismatch: {phi}"
        assert eval_t2_async(phi, 1) == eval_t2_sync(phi, 1)
        assert eval_t2_async(phi, 2) == eval_t2_sync(phi, 2)
    assert checked == 200

    # Corollary 1b: propositional set-based generalized atoms on K_N
    atom_checked = 0
    atom_formulas = 0
    for _ in range(600):
        phi = gen_formula(rng, rng.randint(0, 2), include_atoms=True)
        c = thresh_C(phi)
        if c > 4:
            continue
        atom_formulas += 1
        N = c + 1
        tbl = eval_kn_table(phi, N)
        for s in range(1 << N):
            if s.bit_count() > c:
                atom_checked += 1
                if tbl[s]:
                    assert tbl[s | (1 << N)], (
                        f"Corollary 1b violated: N={N} c={c} s={s} phi={phi}"
                    )
    print(
        f"STATS suite_3: t2_checked={checked} cor1b_formulas={atom_formulas} cor1b_pairs={atom_checked}"
    )
    assert atom_formulas >= 150 and atom_checked >= 500
    print("PASS suite_3_theorem_2_and_cor1b")


def shift_state_kn(w, N):
    if w == N:
        return N
    return 0 if w + 1 == N else w + 1


def eval_kn_multiset(phi, team, N):
    """Direct synchronous multiset-team evaluator on K_N (team is a sorted tuple of states)."""
    op = phi[0]
    if op == "const":
        return True if phi[1] else len(team) == 0
    if op == "lit":
        name, pol = phi[1], phi[2]
        if name == "p":
            return all((w == 0) == pol for w in team)
        return True if not pol else len(team) == 0
    if op == "atom":
        mask = 0
        for w in team:
            mask |= 1 << w
        return eval_prop_atom(phi[1], mask, N)
    if op == "and":
        return eval_kn_multiset(phi[1], team, N) and eval_kn_multiset(phi[2], team, N)
    if op == "bor":
        return eval_kn_multiset(phi[1], team, N) or eval_kn_multiset(phi[2], team, N)
    if op == "or":
        k = len(team)
        for split in range(1 << k):
            t1 = tuple(team[i] for i in range(k) if (split >> i) & 1)
            t2 = tuple(team[i] for i in range(k) if not ((split >> i) & 1))
            if eval_kn_multiset(phi[1], t1, N) and eval_kn_multiset(phi[2], t2, N):
                return True
        return False
    if op == "X":
        nxt = tuple(sorted(shift_state_kn(w, N) for w in team))
        return eval_kn_multiset(phi[2], nxt, N)
    if op == "U":
        cur = team
        for _ in range(N):
            if eval_kn_multiset(phi[3], cur, N):
                return True
            if not eval_kn_multiset(phi[2], cur, N):
                return False
            cur = tuple(sorted(shift_state_kn(w, N) for w in cur))
        return False
    if op == "W":
        cur = team
        all_p1 = True
        for _ in range(N):
            if eval_kn_multiset(phi[3], cur, N) and all_p1:
                return True
            if not eval_kn_multiset(phi[2], cur, N):
                all_p1 = False
                break
            cur = tuple(sorted(shift_state_kn(w, N) for w in cur))
        return all_p1
    if op == "R":
        cur = team
        for _ in range(N):
            if not eval_kn_multiset(phi[3], cur, N):
                return False
            if eval_kn_multiset(phi[2], cur, N):
                return True
            cur = tuple(sorted(shift_state_kn(w, N) for w in cur))
        return True
    raise ValueError(op)


def eval_kn_lax_table(phi, N):
    """Exact synchronous evaluation table over subsets of W_N using lax overlapping covers."""
    total = 1 << (N + 1)
    op = phi[0]
    res = [False] * total
    if op in ("const", "lit", "atom"):
        return eval_kn_table(phi, N)
    if op == "and":
        t1 = eval_kn_lax_table(phi[1], N)
        t2 = eval_kn_lax_table(phi[2], N)
        return [t1[m] and t2[m] for m in range(total)]
    if op == "bor":
        t1 = eval_kn_lax_table(phi[1], N)
        t2 = eval_kn_lax_table(phi[2], N)
        return [t1[m] or t2[m] for m in range(total)]
    if op == "or":
        t1 = eval_kn_lax_table(phi[1], N)
        t2 = eval_kn_lax_table(phi[2], N)
        # All pairs (u1, u2) with u1 | u2 == m (3^{popcount(m)} overlapping covers)
        for m in range(total):
            ok = False
            u1 = m
            while True:
                need = m ^ u1
                extra = u1
                while True:
                    u2 = need | extra
                    if t1[u1] and t2[u2]:
                        ok = True
                        break
                    if extra == 0:
                        break
                    extra = (extra - 1) & u1
                if ok or u1 == 0:
                    break
                u1 = (u1 - 1) & m
            res[m] = ok
        return res
    if op == "X":
        t1 = eval_kn_lax_table(phi[2], N)
        return [t1[shift_kn(m, N)] for m in range(total)]
    if op == "U":
        t1 = eval_kn_lax_table(phi[2], N)
        t2 = eval_kn_lax_table(phi[3], N)
        for m in range(total):
            cur = m
            ok = False
            for _ in range(N):
                if t2[cur]:
                    ok = True
                    break
                if not t1[cur]:
                    break
                cur = shift_kn(cur, N)
            res[m] = ok
        return res
    if op == "W":
        t1 = eval_kn_lax_table(phi[2], N)
        t2 = eval_kn_lax_table(phi[3], N)
        for m in range(total):
            cur = m
            all_p1 = True
            u_ok = False
            for _ in range(N):
                if t2[cur] and all_p1:
                    u_ok = True
                    break
                if not t1[cur]:
                    all_p1 = False
                    break
                cur = shift_kn(cur, N)
            res[m] = all_p1 or u_ok
        return res
    if op == "R":
        t1 = eval_kn_lax_table(phi[2], N)
        t2 = eval_kn_lax_table(phi[3], N)
        for m in range(total):
            cur = m
            ok = True
            for _ in range(N):
                if not t2[cur]:
                    ok = False
                    break
                if t1[cur]:
                    break
                cur = shift_kn(cur, N)
            res[m] = ok
        return res
    raise ValueError(op)


def suite_4_multiset_split_sanity():
    rng = random.Random(3834561)
    # 1. Direct multiset-split evaluator agrees with set-team evaluator on multiplicity-1
    # teams, and satisfies sat(T) => sat(T + (b,)) on multiplicity >= 1 teams on K_3
    # (for |set(T)| > C(phi)) including duplicated states (0, 0, 1, 2).
    mset_checked = 0
    mset_dup_checked = 0
    mult1_teams = [(0, 1), (0, 2), (1, 2), (0, 1, 2)]
    dup_teams = [(0, 0, 1, 2), (0, 1, 1, 2), (0, 1, 2, 2)]
    for _ in range(100):
        phi = gen_formula(rng, rng.randint(0, 2), include_atoms=False)
        c = thresh_C(phi)
        tbl = eval_kn_table(phi, 3)
        for t in mult1_teams:
            m = 0
            for w in t:
                m |= 1 << w
            got = eval_kn_multiset(phi, t, 3)
            assert got == tbl[m], f"multiset != set on mult-1 team {t} phi={phi}"
            mset_checked += 1
            if len(t) > c and got:
                assert eval_kn_multiset(phi, t + (3,), 3), f"multiset sink fail {t} {phi}"
        for t in dup_teams:
            if len(set(t)) > c:
                mset_dup_checked += 1
                if eval_kn_multiset(phi, t, 3):
                    assert eval_kn_multiset(phi, t + (3,), 3), f"dup sink fail {t} {phi}"
    # 2. Direct lax overlapping-cover evaluator (incl. non-DC atoms NE, inc_pq, ind_pq)
    # verifies Main Lemma + Corollary 1b without downward closure.
    lax_checked = 0
    lax_formulas = 0
    for _ in range(300):
        phi = gen_formula(rng, rng.randint(0, 2), include_atoms=True)
        c = thresh_C(phi)
        if c > 3:
            continue
        lax_formulas += 1
        N = c + 1
        tbl = eval_kn_lax_table(phi, N)
        for s in range(1 << N):
            if s.bit_count() > c:
                lax_checked += 1
                if tbl[s]:
                    assert tbl[s | (1 << N)], f"lax Cor 1b violated: N={N} c={c} s={s} phi={phi}"
    assert lax_formulas >= 100 and lax_checked >= 200
    print(
        f"STATS suite_4: mset_mult1={mset_checked} mset_dup={mset_dup_checked} "
        f"lax_formulas={lax_formulas} lax_pairs={lax_checked}"
    )
    print("PASS suite_4_multiset_split_sanity")


def main():
    suite_0_ast_audit()
    suite_1_main_lemma_exhaustive()
    suite_2_sharpness_and_nonclaim()
    suite_3_theorem_2_and_cor1b()
    suite_4_multiset_split_sanity()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
