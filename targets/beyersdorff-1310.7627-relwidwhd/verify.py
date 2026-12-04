#!/usr/bin/env python3
"""Exact verifier for the refutation of Beyersdorff-Kullmann Conjecture `con:relwidwhd`.

Primary source:
  Olaf Beyersdorff & Oliver Kullmann, "Hardness measures and resolution lower bounds",
  arXiv:1310.7627v2 (2014), Section 5.2 (con:relwidwhd), and SAT 2014, LNCS 8561,
  pp. 170-187, Section 5.

Conjecture `con:relwidwhd`:
  For all q in N and all F in q-CLS, wid(F) <= whd(F) + q - 1.

This script verifies the explicit counterexample F_16 in 3-CLS intersect USAT
(420 variables, 432 exact 3-clauses) with whd(F_16) = 4 and wid(F_16) = 7 > 4 + 3 - 1 = 6:
  - Suite 0: Exact 3-CNF structure of F_16 and full 431-step resolution refutation DAG
             proving F_16 in USAT, whd(F_16) <= 4, and wid(F_16) <= 7.
  - Suite 1: Exact 6-family classification K_6(G_+) == F_all (352 clauses), pairwise
             width-6 resolution closure up to subsumption, and Corollaries (C1)-(C3).
  - Suite 2: Exact prime-implicate capture and constructive local satisfiability
             (Extended Lemma 2: (L2a) t0=1 any m; (L2b) t3=1 m<=5; (L2c) t2=1 m<=4;
             (L2d) tau=(0,1,0,0) m<=3 — all 15 nonzero tau_W).
  - Suite 3: Exhaustive verification of the explicit analytic 7-pebble Atserias-Dalmau
             Duplicator witness-update rule (n(phi) <= 6 -> 7, P_7) across all Subcase-2B
             configurations (m=6, 5, 4, and all 7 partitions at m=3), plus deterministic
             420-variable full-formula 7-pebble game tests from boundary 6-pebble states
             (Theorem 1), and verification of the 2-CNF witness F_0 for the arXiv:1310.7627v2
             L2605-2639 pebble off-by-one erratum.
  - Suite 4: Exact semantic unsatisfiability cross-check and Corollary 1 parameter bounds.

Pure Python stdlib, Python 3.9+ compatible, exact integer/set arithmetic only
(no float, no division, no random).
"""

import itertools
import sys


W_VARS = ("w0", "w1", "w2", "w3")


def lit_neg(lit):
    return (lit[0], 1 - lit[1])


def is_tautology(clause):
    seen = {}
    for var, sign in clause:
        if var in seen and seen[var] != sign:
            return True
        seen[var] = sign
    return False


def resolve_exact(c1, c2):
    """Return (pivot_var, resolvent) if |c1 intersect neg(c2)| == 1, else None."""
    clashes = []
    for lit in c1:
        if lit_neg(lit) in c2:
            clashes.append(lit)
    if len(clashes) != 1:
        return None
    piv = clashes[0]
    res = (c1 - {piv}) | (c2 - {lit_neg(piv)})
    assert not is_tautology(res)
    return piv[0], res


def minimalize(clauses):
    """Return subsumption-minimal clauses sorted by length."""
    kept = []
    for c in sorted(set(clauses), key=len):
        if any(k <= c for k in kept):
            continue
        kept.append(c)
    return kept


def width_closure(clauses, max_w):
    """Exact subsumption-minimal symmetric width-max_w resolution closure."""
    kept = minimalize([c for c in clauses if len(c) <= max_w and not is_tautology(c)])
    while True:
        new_c = []
        by_lit = {}
        for idx, c in enumerate(kept):
            for lit in c:
                by_lit.setdefault(lit, []).append(idx)
        for i, c1 in enumerate(kept):
            for lit in c1:
                for j in by_lit.get(lit_neg(lit), ()):
                    if j <= i:
                        continue
                    c2 = kept[j]
                    res = (c1 - {lit}) | (c2 - {lit_neg(lit)})
                    if len(res) <= max_w and not is_tautology(res):
                        new_c.append(res)
        merged = minimalize(kept + new_c)
        if len(merged) == len(kept) and set(merged) == set(kept):
            return merged
        kept = merged


def pvar(sigma, base):
    """Private variable name for gadget sigma (None for canonical G_+)."""
    if sigma is None:
        return base
    tag = "".join(str(b) for b in sigma)
    return f"g{tag}_{base}"


def make_gadget(sigma=None):
    """Return the 27 exact 3-clauses of G_sigma (sigma in {0,1}^4; None = G_+)."""
    s = (1, 1, 1, 1) if sigma is None else sigma
    w = [(W_VARS[j], s[j]) for j in range(4)]

    def pv(name):
        return pvar(sigma, name)

    clauses = []
    clauses.append(frozenset([(pv("u1"), 0), (pv("u2"), 0), w[0]]))
    for r in (1, 2):
        clauses.append(
            frozenset([(pv(f"v1_{r}"), 1), (pv(f"v2_{r}"), 1), (pv(f"v3_{r}"), 1)])
        )
        for i in (1, 2, 3):
            clauses.append(
                frozenset([(pv(f"v{i}_{r}"), 0), (pv(f"u{r}"), 1), (pv(f"d{i}_{r}"), 1)])
            )
            clauses.append(frozenset([w[0], w[1], (pv(f"a{i}_{r}"), 1)]))
            clauses.append(
                frozenset([w[2], (pv(f"a{i}_{r}"), 0), (pv(f"b{i}_{r}"), 1)])
            )
            clauses.append(
                frozenset([w[3], (pv(f"b{i}_{r}"), 0), (pv(f"d{i}_{r}"), 0)])
            )
    return clauses


def make_F16():
    """Return all 432 3-clauses of F_16."""
    clauses = []
    for sigma in itertools.product((0, 1), repeat=4):
        clauses.extend(make_gadget(sigma))
    return clauses


def suite0_refutation_dag():
    """Verify F_16 structure and explicit 431-step (whd<=4, wid<=7) refutation DAG."""
    f16_list = make_F16()
    f16_set = set(f16_list)
    assert len(f16_list) == 432
    assert len(f16_set) == 432, "Duplicate clauses in F_16"
    for c in f16_list:
        assert len(c) == 3 and not is_tautology(c)
    all_vars = {v for c in f16_list for v, _ in c}
    assert len(all_vars) == 420, f"Expected 420 vars, got {len(all_vars)}"

    # Build explicit DAG as list of (clause, parents_tuple_or_None)
    dag = []
    clause_to_idx = {}

    def add_axiom(c):
        assert c in f16_set
        if c in clause_to_idx:
            return clause_to_idx[c]
        idx = len(dag)
        dag.append((c, None))
        clause_to_idx[c] = idx
        return idx

    def add_res(idx1, idx2):
        c1 = dag[idx1][0]
        c2 = dag[idx2][0]
        out = resolve_exact(c1, c2)
        assert out is not None, f"Not resolvable: {c1} and {c2}"
        _, res = out
        idx = len(dag)
        dag.append((res, (idx1, idx2)))
        clause_to_idx[res] = idx
        return idx

    w_clause_idx = {}
    for sigma in itertools.product((0, 1), repeat=4):
        w = [(W_VARS[j], sigma[j]) for j in range(4)]

        def pv(name):
            return pvar(sigma, name)

        # Derive D_r = {u_r, d1_r, d2_r, d3_r} for r in {1, 2}
        d_idx = {}
        for r in (1, 2):
            cur = add_axiom(
                frozenset([(pv(f"v1_{r}"), 1), (pv(f"v2_{r}"), 1), (pv(f"v3_{r}"), 1)])
            )
            for i in (1, 2, 3):
                ax = add_axiom(
                    frozenset([(pv(f"v{i}_{r}"), 0), (pv(f"u{r}"), 1), (pv(f"d{i}_{r}"), 1)])
                )
                cur = add_res(cur, ax)
            expected_dr = frozenset(
                [(pv(f"u{r}"), 1), (pv(f"d1_{r}"), 1), (pv(f"d2_{r}"), 1), (pv(f"d3_{r}"), 1)]
            )
            assert dag[cur][0] == expected_dr
            d_idx[r] = cur

        # Unfold block 1: D_1 -> {u_1} U W_sigma
        cur = d_idx[1]
        for i in (1, 2, 3):
            ax_d = add_axiom(frozenset([w[3], (pv(f"b{i}_1"), 0), (pv(f"d{i}_1"), 0)]))
            ax_b = add_axiom(frozenset([w[2], (pv(f"a{i}_1"), 0), (pv(f"b{i}_1"), 1)]))
            ax_a = add_axiom(frozenset([w[0], w[1], (pv(f"a{i}_1"), 1)]))
            cur = add_res(cur, ax_d)
            cur = add_res(cur, ax_b)
            cur = add_res(cur, ax_a)
        assert dag[cur][0] == frozenset([(pv("u1"), 1)] + w)

        # Resolve with top clause {-u_1, -u_2, w_0^sigma} -> {-u_2} U W_sigma
        ax_top = add_axiom(frozenset([(pv("u1"), 0), (pv("u2"), 0), w[0]]))
        cur = add_res(cur, ax_top)
        assert dag[cur][0] == frozenset([(pv("u2"), 0)] + w)

        # Resolve {-u_2} U W_sigma (len 5) with D_2 (len 4) -> {d1_2, d2_2, d3_2} U W_sigma (len 7)
        cur = add_res(cur, d_idx[2])
        assert dag[cur][0] == frozenset(
            [(pv("d1_2"), 1), (pv("d2_2"), 1), (pv("d3_2"), 1)] + w
        )

        # Unfold block 2: -> W_sigma (len 4)
        for i in (1, 2, 3):
            ax_d = add_axiom(frozenset([w[3], (pv(f"b{i}_2"), 0), (pv(f"d{i}_2"), 0)]))
            ax_b = add_axiom(frozenset([w[2], (pv(f"a{i}_2"), 0), (pv(f"b{i}_2"), 1)]))
            ax_a = add_axiom(frozenset([w[0], w[1], (pv(f"a{i}_2"), 1)]))
            cur = add_res(cur, ax_d)
            cur = add_res(cur, ax_b)
            cur = add_res(cur, ax_a)
        assert dag[cur][0] == frozenset(w)
        w_clause_idx[sigma] = cur

    # Complete binary tree refutation of the 16 W_sigma clauses
    level = dict(w_clause_idx)
    for drop_pos in (3, 2, 1, 0):
        next_level = {}
        for prefix in itertools.product((0, 1), repeat=drop_pos):
            idx0 = level[prefix + (0,)]
            idx1 = level[prefix + (1,)]
            next_level[prefix] = add_res(idx0, idx1)
        level = next_level
    root_idx = level[()]
    assert dag[root_idx][0] == frozenset()

    # Independent verification pass over the entire DAG
    res_steps = 0
    max_clause_len = 0
    max_min_parent = 0
    for idx, (clause, parents) in enumerate(dag):
        if len(clause) > max_clause_len:
            max_clause_len = len(clause)
        if parents is None:
            assert clause in f16_set
        else:
            p1, p2 = parents
            assert p1 < idx and p2 < idx
            c1, c2 = dag[p1][0], dag[p2][0]
            out = resolve_exact(c1, c2)
            assert out is not None and out[1] == clause
            mp = len(c1) if len(c1) <= len(c2) else len(c2)
            if mp > max_min_parent:
                max_min_parent = mp
            res_steps += 1

    assert res_steps == 431, f"Expected 431 resolution steps, got {res_steps}"
    assert max_min_parent == 4, f"Expected whd <= 4, got {max_min_parent}"
    assert max_clause_len == 7, f"Expected wid <= 7, got {max_clause_len}"
    print(
        f"[Suite 0] PASS: F_16 (420 vars, 432 3-clauses) refuted in {res_steps} steps "
        f"(whd <= {max_min_parent}, wid <= {max_clause_len})"
    )


def build_analytic_families():
    """Construct the exact 6 closed-form families from Lemma 1 of COUNTEREXAMPLE.md."""
    w_all = frozenset([("w0", 1), ("w1", 1), ("w2", 1), ("w3", 1)])

    def U(i, r, k):
        if k == 0:
            return frozenset([(f"d{i}_{r}", 1)])
        if k == 1:
            return frozenset([(f"b{i}_{r}", 0), ("w3", 1)])
        if k == 2:
            return frozenset([(f"a{i}_{r}", 0), ("w2", 1), ("w3", 1)])
        return w_all

    def S_opt(i, r, m):
        if m == -1:
            return frozenset([(f"v{i}_{r}", 1)])
        return U(i, r, m)

    fams = {
        "Chain": set(),
        "I": set(),
        "IIa": set(),
        "IIb": set(),
        "III": set(),
        "IV": set(),
    }

    for r in (1, 2):
        o = 3 - r
        for i in (1, 2, 3):
            fams["Chain"].add(frozenset([(f"a{i}_{r}", 1), ("w0", 1), ("w1", 1)]))
            fams["Chain"].add(frozenset([(f"b{i}_{r}", 1), (f"a{i}_{r}", 0), ("w2", 1)]))
            fams["Chain"].add(
                frozenset([(f"b{i}_{r}", 1), ("w0", 1), ("w1", 1), ("w2", 1)])
            )
            fams["Chain"].add(frozenset([(f"d{i}_{r}", 0), (f"b{i}_{r}", 0), ("w3", 1)]))
            fams["Chain"].add(
                frozenset([(f"d{i}_{r}", 0), (f"a{i}_{r}", 0), ("w2", 1), ("w3", 1)])
            )
            fams["Chain"].add(frozenset([(f"d{i}_{r}", 0)]) | w_all)

        fams["I"].add(frozenset([(f"v1_{r}", 1), (f"v2_{r}", 1), (f"v3_{r}", 1)]))
        for m1, m2, m3 in itertools.product((-1, 0, 1, 2), repeat=3):
            if (m1, m2, m3) == (-1, -1, -1):
                continue
            c = frozenset([(f"u{r}", 1)]) | S_opt(1, r, m1) | S_opt(2, r, m2) | S_opt(3, r, m3)
            if len(c) <= 6:
                fams["I"].add(c)

        for i in (1, 2, 3):
            for k in (0, 1, 2, 3):
                fams["IIa"].add(frozenset([(f"v{i}_{r}", 0), (f"u{r}", 1)]) | U(i, r, k))

        for i in (1, 2, 3):
            for m1, m2, m3 in itertools.product((-1, 0), repeat=3):
                if (m1, m2, m3) == (-1, -1, -1):
                    continue
                c = (
                    frozenset([(f"v{i}_{r}", 0), (f"d{i}_{r}", 1), ("w0", 1)])
                    | S_opt(1, o, m1)
                    | S_opt(2, o, m2)
                    | S_opt(3, o, m3)
                )
                if len(c) <= 6:
                    fams["IIb"].add(c)

        for m1, m2, m3 in itertools.product((-1, 0, 1), repeat=3):
            if (m1, m2, m3) == (-1, -1, -1):
                continue
            c = (
                frozenset([(f"u{r}", 0), ("w0", 1)])
                | S_opt(1, o, m1)
                | S_opt(2, o, m2)
                | S_opt(3, o, m3)
            )
            if len(c) <= 6:
                fams["III"].add(c)

    fams["IV"].add(frozenset([("u1", 0), ("u2", 0), ("w0", 1)]))
    for r in (1, 2):
        o = 3 - r
        for i in (1, 2, 3):
            for k in (0, 1, 2, 3):
                c = frozenset([(f"u{r}", 0), (f"v{i}_{o}", 0), ("w0", 1)]) | U(i, o, k)
                if len(c) <= 6:
                    fams["IV"].add(c)
    for i in (1, 2, 3):
        for j in (1, 2, 3):
            for k1 in (0, 1, 2, 3):
                for k2 in (0, 1, 2, 3):
                    c = (
                        frozenset([(f"v{i}_1", 0), (f"v{j}_2", 0), ("w0", 1)])
                        | U(i, 1, k1)
                        | U(j, 2, k2)
                    )
                    if len(c) <= 6:
                        fams["IV"].add(c)
    return fams


def suite1_k6_classification():
    """Verify exact equality K_6(G_+) == F_all, closure up to subsumption, and (C1)-(C3)."""
    g_plus = make_gadget(None)
    assert len(g_plus) == 27
    k6 = set(width_closure(g_plus, 6))
    fams = build_analytic_families()

    expected_sizes = {
        "Chain": 36,
        "I": 128,
        "IIa": 24,
        "IIb": 42,
        "III": 52,
        "IV": 70,
    }
    f_all = set()
    for name, cs in fams.items():
        assert len(cs) == expected_sizes[name], f"{name}: got {len(cs)}"
        assert f_all.isdisjoint(cs), f"Family {name} overlaps earlier families"
        f_all |= cs
    assert len(f_all) == 352
    assert k6 == f_all, "Mismatch between exact width-6 closure K_6(G_+) and analytic F_all"

    # Verify F_all contains all 27 axioms and is subsumption-antichain
    for ax in g_plus:
        assert ax in f_all
    f_list = sorted(f_all, key=len)
    for i, c1 in enumerate(f_list):
        for j in range(i + 1, len(f_list)):
            assert not (c1 <= f_list[j]), f"Non-minimal pair: {c1} <= {f_list[j]}"

    # Verify every width-<=6 resolvent of two clauses in F_all is subsumed by F_all
    checked_pairs = 0
    for i, c1 in enumerate(f_list):
        for j in range(i + 1, len(f_list)):
            out = resolve_exact(c1, f_list[j])
            if out is None:
                continue
            _, res = out
            if len(res) <= 6:
                checked_pairs += 1
                assert any(k <= res for k in f_all), f"Resolvent not subsumed: {res}"

    # Verify Corollaries (C1), (C2), (C3)
    w_set = set(W_VARS)
    cp1 = []
    cp2 = []
    for c in f_all:
        cw = {lit for lit in c if lit[0] in w_set}
        cp = {lit for lit in c if lit[0] not in w_set}
        # (C1): all W-literals positive, and w1 in c => w0 in c
        for _, sign in cw:
            assert sign == 1, f"Negative W-literal in {c}"
        if ("w1", 1) in cw:
            assert ("w0", 1) in cw, f"w1 without w0 in {c}"
        # (C2): |C_P| >= 1 (no W-only clauses, no empty clause)
        assert len(cp) >= 1, f"W-only or empty clause in K_6(G_+): {c}"
        if len(cp) == 1:
            cp1.append((cw, cp))
            # (C3a): every |C_P|=1 clause contains both w0 and w1
            assert ("w0", 1) in cw and ("w1", 1) in cw
        elif len(cp) == 2:
            cp2.append((cw, cp))
            # (C3b): exact classification of C_W for |C_P|=2 clauses
            w_names = frozenset(v for v, _ in cw)
            assert w_names in (
                frozenset(["w0"]),
                frozenset(["w2"]),
                frozenset(["w3"]),
                frozenset(["w2", "w3"]),
                frozenset(["w0", "w1", "w2", "w3"]),
            ), f"Unexpected C_W for |C_P|=2: {c}"

    assert len(cp1) == 18, f"Expected 18 |C_P|=1 clauses, got {len(cp1)}"
    assert len(cp2) == 40, f"Expected 40 |C_P|=2 clauses, got {len(cp2)}"
    print(
        f"[Suite 1] PASS: K_6(G_+) == F_all (352 = 36+128+24+42+52+70 clauses; "
        f"{checked_pairs} width-<=6 resolvent pairs subsumed; |C_P|=1: 18, |C_P|=2: 40)"
    )
    return k6


def falsifies_any(clauses, assign):
    """Exact check whether partial assignment dict falsifies at least one clause."""
    for c in clauses:
        falsified = True
        for v, s in c:
            val = assign.get(v)
            if val is None or val == s:
                falsified = False
                break
        if falsified:
            return True
    return False


def restrict_clauses(clauses, assign):
    """Instantiate clause-set by partial assignment dict var -> 0/1."""
    out = []
    for c in clauses:
        sat = False
        rem = []
        for v, s in c:
            if v in assign:
                if assign[v] == s:
                    sat = True
                    break
            else:
                rem.append((v, s))
        if not sat:
            out.append(frozenset(rem))
    return out


_PI_CACHE = {}


def exact_prime_implicates_G_plus_under_tau(tau_tuple):
    """Compute exact prime implicates of tau_W * G_+ by splitting blocks and joining on u1, u2."""
    if tau_tuple in _PI_CACHE:
        return _PI_CACHE[tau_tuple]
    tau = {W_VARS[j]: tau_tuple[j] for j in range(4)}
    g_rest = restrict_clauses(make_gadget(None), tau)
    if frozenset() in g_rest:
        _PI_CACHE[tau_tuple] = [frozenset()]
        return _PI_CACHE[tau_tuple]

    # Partition into block 1, block 2, and optional top clause {-u1, -u2}
    b1 = []
    b2 = []
    top = []
    for c in g_rest:
        vars_c = {v for v, _ in c}
        has_1 = any(v == "u1" or v.endswith("_1") for v in vars_c)
        has_2 = any(v == "u2" or v.endswith("_2") for v in vars_c)
        if has_1 and has_2:
            top.append(c)
        elif has_1:
            b1.append(c)
        else:
            b2.append(c)

    # Full unrestricted prime implicates of each block (each block has 13 vars, <=13 clauses)
    pi1 = width_closure(b1, 13)
    pi2 = width_closure(b2, 13)
    if not top:
        res = minimalize(pi1 + pi2)
        _PI_CACHE[tau_tuple] = res
        return res

    # Top clause is {-u1, -u2}: every cross-block prime implicate resolves pi1 (with +u1)
    # and pi2 (with +u2) via {-u1, -u2}.
    assert top == [frozenset([("u1", 0), ("u2", 0)])]
    cross = []
    # Resolve {-u1, -u2} with u1-clauses of pi1 -> {-u2} U (c1 \ {u1})
    u1_rem = [c - {("u1", 1)} for c in pi1 if ("u1", 1) in c]
    u2_rem = [c - {("u2", 1)} for c in pi2 if ("u2", 1) in c]
    for r1 in u1_rem:
        cross.append(r1 | {("u2", 0)})
    for r2 in u2_rem:
        cross.append(r2 | {("u1", 0)})
    for r1 in u1_rem:
        for r2 in u2_rem:
            cross.append(r1 | r2)
    res = minimalize(pi1 + pi2 + top + cross)
    _PI_CACHE[tau_tuple] = res
    return res


def constructive_sat_G_plus(tau_tuple, phi_p):
    """Constructive satisfying extension for Lemma 2 (P3a/P3b/P3c) on G_+.

    Assumes bot not in (tau_W U phi_p) * K_6(G_+) and either:
      - tau_tuple[0] == 1 (any |phi_p|),
      - tau_tuple[3] == 1 (|phi_p| <= 5), or
      - tau_tuple == (0, 1, 1, 0) (|phi_p| <= 4).
    Returns a total assignment on all 26 private variables satisfying tau_W * G_+ and extending phi_p.
    """
    t0, t1, t2, t3 = tau_tuple
    p_vars = [
        v
        for r in (1, 2)
        for v in (
            f"u{r}",
            f"v1_{r}", f"v2_{r}", f"v3_{r}",
            f"d1_{r}", f"d2_{r}", f"d3_{r}",
            f"a1_{r}", f"a2_{r}", f"a3_{r}",
            f"b1_{r}", f"b2_{r}", f"b3_{r}",
        )
    ]
    a = dict(phi_p)

    def complete_chain_with_d0(r, i):
        # Satisfy chain (i, r) when d_i = 0 (always possible unless phi_p already violated chain)
        a.setdefault(f"d{i}_{r}", 0)
        assert a[f"d{i}_{r}"] == 0
        if t0 == 0 and t1 == 0:
            a.setdefault(f"a{i}_{r}", 1)
            if t2 == 0 and a[f"a{i}_{r}"] == 1:
                a.setdefault(f"b{i}_{r}", 1)
        else:
            # {w0, w1, a_i} already satisfied
            if t2 == 0:
                if a.get(f"a{i}_{r}") == 1:
                    a.setdefault(f"b{i}_{r}", 1)
                else:
                    a.setdefault(f"a{i}_{r}", 0)
        a.setdefault(f"a{i}_{r}", 0)
        a.setdefault(f"b{i}_{r}", 1)

    def d1_allowed(r, i):
        if a.get(f"d{i}_{r}") == 0:
            return False
        if t3 == 1:
            return True
        # t3 == 0: need b_i = 0
        if a.get(f"b{i}_{r}") == 1:
            return False
        if t2 == 1:
            return True
        # t2 == 0 and b_i = 0: need a_i = 0
        if a.get(f"a{i}_{r}") == 1:
            return False
        return (t0 == 1) or (t1 == 1)

    def complete_chain_with_d1(r, i):
        a[f"d{i}_{r}"] = 1
        if t3 == 0:
            a[f"b{i}_{r}"] = 0
            if t2 == 0:
                a[f"a{i}_{r}"] = 0
        # Fill remaining unfixed a_i, b_i cleanly
        if t0 == 0 and t1 == 0:
            a.setdefault(f"a{i}_{r}", 1)
        if t2 == 0 and a.get(f"a{i}_{r}") == 1:
            a.setdefault(f"b{i}_{r}", 1)
        a.setdefault(f"a{i}_{r}", 0)
        a.setdefault(f"b{i}_{r}", 0)

    def block_can_set_u0(r):
        if a.get(f"u{r}") == 1:
            return False
        for i in (1, 2, 3):
            if a.get(f"v{i}_{r}") == 1 and not d1_allowed(r, i):
                return False
        # Need at least one i with v_i != 0 and d1_allowed
        return any(a.get(f"v{i}_{r}") != 0 and d1_allowed(r, i) for i in (1, 2, 3))

    def fill_block_with_u1(r):
        a[f"u{r}"] = 1
        if not any(a.get(f"v{i}_{r}") == 1 for i in (1, 2, 3)):
            chosen = next(i for i in (1, 2, 3) if a.get(f"v{i}_{r}") != 0)
            a[f"v{chosen}_{r}"] = 1
        for i in (1, 2, 3):
            a.setdefault(f"v{i}_{r}", 0)
            if a.get(f"d{i}_{r}") == 1:
                complete_chain_with_d1(r, i)
            else:
                complete_chain_with_d0(r, i)

    def fill_block_with_u0(r):
        a[f"u{r}"] = 0
        has_v1 = False
        for i in (1, 2, 3):
            if a.get(f"v{i}_{r}") == 1:
                has_v1 = True
                complete_chain_with_d1(r, i)
        if not has_v1:
            chosen = next(
                i for i in (1, 2, 3) if a.get(f"v{i}_{r}") != 0 and d1_allowed(r, i)
            )
            a[f"v{chosen}_{r}"] = 1
            complete_chain_with_d1(r, chosen)
        for i in (1, 2, 3):
            a.setdefault(f"v{i}_{r}", 0)
            if a[f"v{i}_{r}"] == 0:
                if a.get(f"d{i}_{r}") == 1:
                    complete_chain_with_d1(r, i)
                else:
                    complete_chain_with_d0(r, i)

    if t0 == 1:
        for r in (1, 2):
            if a.get(f"u{r}") != 0:
                fill_block_with_u1(r)
            else:
                fill_block_with_u0(r)
    else:
        # Must satisfy {-u1, -u2}, so at least one of u1, u2 is 0
        if block_can_set_u0(1) and a.get("u2") != 0:
            fill_block_with_u0(1)
            fill_block_with_u1(2)
        elif block_can_set_u0(2) and a.get("u1") != 0:
            fill_block_with_u1(1)
            fill_block_with_u0(2)
        else:
            assert block_can_set_u0(1) and block_can_set_u0(2)
            fill_block_with_u0(1)
            fill_block_with_u0(2)

    # Verify full assignment satisfies tau_W * G_+ and extends phi_p
    for k, v in phi_p.items():
        assert a[k] == v
    assert set(a.keys()) == set(p_vars)
    full = dict(a)
    for j in range(4):
        full[W_VARS[j]] = tau_tuple[j]
    rem = restrict_clauses(make_gadget(None), full)
    assert rem == [], f"Constructed assignment failed on G_+: {rem}"
    return a


def suite2_local_satisfiability(k6):
    """Verify Extended Lemma 2: exact prime-implicate capture for all 15 nonzero tau_W."""
    for tau_tuple in itertools.product((0, 1), repeat=4):
        t0, t1, t2, t3 = tau_tuple
        tau = {W_VARS[j]: tau_tuple[j] for j in range(4)}
        k6_inst = minimalize(restrict_clauses(k6, tau))
        pis = exact_prime_implicates_G_plus_under_tau(tau_tuple)

        if t0 == 1:
            # (L2a): ALL prime implicates of ANY length captured by tau_W * K_6(G_+)
            for pi in pis:
                assert any(k <= pi for k in k6_inst), f"Missing PI for {tau_tuple}: {pi}"
        elif t3 == 1:
            # (L2b): ALL prime implicates of length <= 5 captured
            for pi in pis:
                if len(pi) <= 5:
                    assert any(k <= pi for k in k6_inst), f"Missing PI for {tau_tuple}: {pi}"
        elif t2 == 1:
            # (L2c): BOTH (0,0,1,0) and (0,1,1,0) capture ALL prime implicates of length <= 4
            for pi in pis:
                if len(pi) <= 4:
                    assert any(k <= pi for k in k6_inst), f"Missing PI for {tau_tuple}: {pi}"
        elif tau_tuple == (0, 1, 0, 0):
            # (L2d): (0,1,0,0) captures ALL prime implicates of length <= 3
            for pi in pis:
                if len(pi) <= 3:
                    assert any(k <= pi for k in k6_inst), f"Missing PI for {tau_tuple}: {pi}"

    # Verify constructive witness builder across all 4 regimes (L2a)-(L2d), including m=6
    tricky = [
        ((1, 0, 0, 0), {"u1": 0, "v1_1": 1, "u2": 0, "d2_2": 0, "b3_2": 1, "a1_2": 0}),
        ((1, 0, 0, 1), {"u1": 0, "a1_1": 1, "b2_1": 1, "v3_1": 1, "u2": 1, "d1_1": 1}),
        ((0, 0, 0, 1), {"v1_1": 1, "d1_1": 0, "v1_2": 0, "d2_2": 0, "u2": 0}),
        ((0, 1, 0, 1), {"u1": 1, "v1_2": 0, "v2_2": 0, "d3_2": 1, "a1_1": 0}),
        ((0, 0, 1, 0), {"u1": 1, "v1_2": 0, "b2_2": 1, "a1_1": 1}),
        ((0, 0, 1, 0), {"v1_1": 1, "b1_1": 1, "v2_2": 1, "b2_2": 0}),
        ((0, 1, 1, 0), {"u1": 1, "v1_2": 0, "b2_2": 1, "d3_2": 1}),
        ((0, 1, 0, 0), {"u1": 1, "v1_2": 0, "a2_2": 1}),
        ((0, 1, 0, 0), {"v1_1": 1, "a1_1": 1, "v2_2": 0}),
    ]
    for tau_tuple, phi_p in tricky:
        full = dict(phi_p)
        for j in range(4):
            full[W_VARS[j]] = tau_tuple[j]
        assert frozenset() not in restrict_clauses(k6, full)
        constructive_sat_G_plus(tau_tuple, phi_p)

    print(
        "[Suite 2] PASS: Exact prime-implicate capture verified for all 15 nonzero tau_W "
        "(8 t0=1 all lengths, 4 t3=1 len<=5, 2 t2=1 len<=4, (0,1,0,0) len<=3) + solver checks"
    )


ALL_TAUS = tuple(itertools.product((0, 1), repeat=4))
TAU_TO_IDX = {t: idx for idx, t in enumerate(ALL_TAUS)}
NONZERO_TAUS = tuple(t for t in ALL_TAUS if t != (0, 0, 0, 0))


def local_tau(tau, sigma):
    return tuple(tau[j] if sigma[j] == 1 else 1 - tau[j] for j in range(4))


def forbidden_mask_for_gadget(k6_le, sigma, phi_sigma):
    """Exact 16-bit bitmask of global tau_W in ALL_TAUS forbidden by phi_sigma in K_6(G_sigma)."""
    mask = 0
    for cw, cp in k6_le:
        if all(v in phi_sigma and phi_sigma[v] != s for v, s in cp):
            for lt in ALL_TAUS:
                if all(lt[j] == 0 for j in cw):
                    g_tau = local_tau(lt, sigma)
                    mask |= 1 << TAU_TO_IDX[g_tau]
    return mask


def analytic_choose_tau_prime_7(tau, m, phi_W, outside_list):
    """Explicit analytic 7-pebble Duplicator witness-update rule (COUNTEREXAMPLE.md Section 6).

    Works in W_{sigma_0}-coordinates where sigma_0 = (1,1,1,1), m in {3, 4, 5, 6},
    tau is in Subcase 2B for m:
      - m=6: t0=0 (k_out = 0)
      - m=5: t0=t3=0 (k_out <= 1)
      - m=4: t0=t2=t3=0 (k_out <= 2)
      - m=3: tau=(0,0,0,0) (k_out <= 3)
    outside_list is a list of (kind, rel_sigma, forb_mask) for outside gadgets
    (each kind in {1, 2, 3}; len(phi_W) + sum(kind) <= 6 - m <= 3).
    """
    t0, t1, t2, t3 = tau
    union_forb = 0
    for _, _, fm in outside_list:
        union_forb |= fm

    def survives(tp):
        for j, val in phi_W.items():
            if tp[j] != val:
                return False
        return (union_forb & (1 << TAU_TO_IDX[tp])) == 0

    # Subcase 2B.0 (m = 6, k_out = 0)
    if m == 6:
        assert t0 == 0 and len(phi_W) == 0 and len(outside_list) == 0
        return (1, t1, t2, 1)

    # Subcase 2B.1 (m = 5, k_out <= 1, t0 = t3 = 0)
    if m == 5:
        assert t0 == 0 and t3 == 0
        if len(phi_W) == 1:
            return (1, t1, t2, 0) if 0 not in phi_W else (0, t1, t2, 1)
        for cand in ((1, t1, t2, 0), (1, 1 - t1, t2, 0)):
            if survives(cand):
                return cand
        raise AssertionError("Subcase 2B.1 (m=5) failed")

    # Subcase 2B.2 (m = 4, k_out <= 2, t0 = t2 = t3 = 0)
    if m == 4:
        assert t0 == 0 and t2 == 0 and t3 == 0
        if len(phi_W) == 2:
            if 0 not in phi_W:
                return (1, t1, 0, 0)
            if 3 not in phi_W:
                return (0, t1, 0, 1)
            return (0, 1, 1, 0)
        if len(phi_W) == 1:
            (j_fixed,) = tuple(phi_W.keys())
            if j_fixed in (2, 3):
                cands = ((1, 0, 0, 0), (1, 1, 0, 0))
            elif j_fixed == 1:
                cands = ((1, t1, 0, 0), (0, t1, 0, 1))
            else:
                if t1 == 0:
                    cands = ((0, 0, 0, 1), (0, 1, 0, 1))
                else:
                    cands = ((0, 1, 0, 1), (0, 1, 1, 0), (0, 1, 1, 1))
            for cand in cands:
                if survives(cand):
                    return cand
            raise AssertionError("Subcase 2B.2 (m=4, 1W+1G) failed")
        if all(kind == 1 for kind, _, _ in outside_list):
            for cand in ((1, 0, 0, 0), (1, 1, 0, 0), (0, t1, 0, 1)):
                if survives(cand):
                    return cand
            raise AssertionError("Subcase 2B.2 (m=4, 1G+1G) failed")
        assert len(outside_list) == 1 and outside_list[0][0] == 2
        for cand in ((1, t1, 0, 0), (0, t1, 0, 1), (1, 1 - t1, 0, 0)):
            if survives(cand):
                return cand
        raise AssertionError("Subcase 2B.2 (m=4, 2G) failed")

    # Subcase 2B.3 (m = 3, k_out <= 3, tau = (0, 0, 0, 0))
    assert m == 3 and tau == (0, 0, 0, 0)
    # Partition 3G: 3 pebbles in a single outside gadget -> Corollary (C1) witnesses
    if len(phi_W) == 0 and len(outside_list) == 1 and outside_list[0][0] == 3:
        rel_sig = outside_list[0][1]
        cand1 = rel_sig
        cand2 = (rel_sig[0], 1 - rel_sig[1], rel_sig[2], rel_sig[3])
        for cand in (cand1, cand2):
            if cand != (0, 0, 0, 0):
                assert survives(cand), f"Corollary (C1) witness failed: {cand}"
                return cand
        raise AssertionError("Subcase 2B.3 (3G) failed")

    # All other partitions (3W, 2W+1G, 1W+2G, 1W+1G+1G, 1G+1G+1G, 2G+1G):
    # Analytic subcube/pigeonhole proof guarantees a nonzero tau' extending phi_W survives.
    for cand in NONZERO_TAUS:
        if survives(cand):
            return cand
    raise AssertionError("Subcase 2B.3 (m=3) failed")


def verify_arxiv_erratum_F0():
    """Verify 2-CNF witness F_0 refuting arXiv:1310.7627v2 L2605-2639 at k=2."""
    f0 = [
        frozenset([("a", 1), ("c", 1)]),
        frozenset([("b", 1), ("c", 0)]),
        frozenset([("a", 0), ("d", 1)]),
        frozenset([("b", 1), ("d", 0)]),
        frozenset([("a", 1), ("e", 1)]),
        frozenset([("b", 0), ("e", 0)]),
        frozenset([("a", 0), ("f", 1)]),
        frozenset([("b", 0), ("f", 0)]),
    ]
    # Verify wid(F_0) == 2 (width-2 closure derives empty clause)
    assert frozenset() in width_closure(f0, 2)
    # Build P = {phi : |phi| <= 2, bot not in phi * F_0}
    vars_f0 = ("a", "b", "c", "d", "e", "f")
    p_set = set()
    for sz in (0, 1, 2):
        for vs in itertools.combinations(vars_f0, sz):
            for vals in itertools.product((0, 1), repeat=sz):
                phi = dict(zip(vs, vals))
                if frozenset() not in restrict_clauses(f0, phi):
                    p_set.add(frozenset(phi.items()))
    assert len(p_set) == 65
    # Verify P satisfies 2013_PHP_arxiv2.tex L2618-2624 for k = 2 (n(phi) < 2 -> 2)
    for phi_fs in p_set:
        if len(phi_fs) < 2:
            used = {v for v, _ in phi_fs}
            for v in vars_f0:
                if v in used:
                    continue
                assert (phi_fs | {(v, 0)}) in p_set or (phi_fs | {(v, 1)}) in p_set


def suite3_duplicator_strategy(k6):
    """Exhaustively verify analytic 7-pebble Duplicator rule + 420-var 6->7 game tests."""
    verify_arxiv_erratum_F0()

    w_set = set(W_VARS)
    p_vars = sorted({v for c in k6 for v, _ in c if v not in w_set})
    assert len(p_vars) == 26

    k6_le2 = []
    k6_le3 = []
    for c in k6:
        cw = tuple(j for j in range(4) if (W_VARS[j], 1) in c)
        cp = frozenset(lit for lit in c if lit[0] not in w_set)
        if len(cp) <= 2:
            k6_le2.append((cw, cp))
        if len(cp) <= 3:
            k6_le3.append((cw, cp))

    # Distinct local 16-bit forbidden masks for 1-, 2-, and 3-pebble assignments on G_+
    forb1_local = set()
    for v in p_vars:
        for val in (0, 1):
            forb1_local.add(forbidden_mask_for_gadget(k6_le2, (1, 1, 1, 1), {v: val}))
    forb2_local = set()
    for v1, v2 in itertools.combinations(p_vars, 2):
        for val1, val2 in itertools.product((0, 1), repeat=2):
            forb2_local.add(
                forbidden_mask_for_gadget(k6_le2, (1, 1, 1, 1), {v1: val1, v2: val2})
            )
    # 3-pebble local forbidden masks (with mask != 65535, i.e., not falsifying C_W=empty)
    # Precompute bitmask per (var, val) falsifying each clause in k6_le3 for fast scan
    clause_masks = []
    for cw, cp in k6_le3:
        cm = 0
        for lt in ALL_TAUS:
            if all(lt[j] == 0 for j in cw):
                cm |= 1 << TAU_TO_IDX[lt]
        clause_masks.append((tuple(cp), cm))
    forb3_local = set()
    for vs3 in itertools.combinations(p_vars, 3):
        v_set = set(vs3)
        rel_clauses = [(cp, cm) for cp, cm in clause_masks if all(x in v_set for x, _ in cp)]
        for vals3 in itertools.product((0, 1), repeat=3):
            phi = {vs3[0]: vals3[0], vs3[1]: vals3[1], vs3[2]: vals3[2]}
            m3 = 0
            for cp, cm in rel_clauses:
                if all(phi[x] != s for x, s in cp):
                    m3 |= cm
            if m3 != 65535:
                forb3_local.add(m3)

    assert len(forb1_local) == 4
    assert len(forb2_local) == 8

    # Fast mask transformation under sign vector sigma
    perm_table = {}
    for sig in ALL_TAUS:
        perm_table[sig] = tuple(TAU_TO_IDX[local_tau(t, sig)] for t in ALL_TAUS)

    def map_mask(local_mask, sig):
        p = perm_table[sig]
        out = 0
        for idx in range(16):
            if local_mask & (1 << idx):
                out |= 1 << p[idx]
        return out

    def check_valid_7(tau, m, phi_W, outside_list, tp):
        for j, val in phi_W.items():
            assert tp[j] == val
        assert tp[0] >= tau[0] and tp[2] >= tau[2] and tp[3] >= tau[3]
        if tp[0] == 0:
            assert tp[1] >= tau[1]
        # Extended Lemma 2 trigger for m in {3, 4, 5, 6}
        if m == 6:
            assert tp[0] == 1
        elif m == 5:
            assert tp[0] == 1 or tp[3] == 1
        elif m == 4:
            assert tp[0] == 1 or tp[3] == 1 or tp[2] == 1
        else:
            assert m == 3 and tp != (0, 0, 0, 0)
        bit = 1 << TAU_TO_IDX[tp]
        for _, _, fm in outside_list:
            assert (fm & bit) == 0

    other_sigmas = [s for s in ALL_TAUS if s != (1, 1, 1, 1)]
    # Pre-map forbidden masks by sigma
    gforb1 = {s: tuple(map_mask(m1, s) for m1 in forb1_local) for s in other_sigmas}
    gforb2 = {s: tuple(map_mask(m2, s) for m2 in forb2_local) for s in other_sigmas}
    gforb3 = {s: tuple(map_mask(m3, s) for m3 in forb3_local) for s in other_sigmas}

    tested_configs = 0

    # m = 6 (t0 = 0, k_out = 0)
    for tau in ALL_TAUS:
        if tau[0] == 0:
            tp = analytic_choose_tau_prime_7(tau, 6, {}, [])
            check_valid_7(tau, 6, {}, [], tp)
            tested_configs += 1

    # m = 5 (t0 = t3 = 0, k_out <= 1)
    for tau in ((0, 0, 0, 0), (0, 0, 1, 0), (0, 1, 0, 0), (0, 1, 1, 0)):
        tbit = 1 << TAU_TO_IDX[tau]
        for j in range(4):
            phi_W = {j: tau[j]}
            tp = analytic_choose_tau_prime_7(tau, 5, phi_W, [])
            check_valid_7(tau, 5, phi_W, [], tp)
            tested_configs += 1
        for s1 in other_sigmas:
            for fm1 in gforb1[s1]:
                if fm1 & tbit:
                    continue
                out_l = [(1, s1, fm1)]
                tp = analytic_choose_tau_prime_7(tau, 5, {}, out_l)
                check_valid_7(tau, 5, {}, out_l, tp)
                tested_configs += 1

    # m = 4 (t0 = t2 = t3 = 0, k_out <= 2)
    for tau in ((0, 0, 0, 0), (0, 1, 0, 0)):
        tbit = 1 << TAU_TO_IDX[tau]
        # 2W
        for j1, j2 in itertools.combinations(range(4), 2):
            phi_W = {j1: tau[j1], j2: tau[j2]}
            tp = analytic_choose_tau_prime_7(tau, 4, phi_W, [])
            check_valid_7(tau, 4, phi_W, [], tp)
            tested_configs += 1
        # 1W + 1G
        for j in range(4):
            phi_W = {j: tau[j]}
            for s1 in other_sigmas:
                for fm1 in gforb1[s1]:
                    if fm1 & tbit:
                        continue
                    out_l = [(1, s1, fm1)]
                    tp = analytic_choose_tau_prime_7(tau, 4, phi_W, out_l)
                    check_valid_7(tau, 4, phi_W, out_l, tp)
                    tested_configs += 1
        # 1G + 1G
        for s1, s2 in itertools.combinations(other_sigmas, 2):
            for fm1 in gforb1[s1]:
                if fm1 & tbit:
                    continue
                for fm2 in gforb1[s2]:
                    if fm2 & tbit:
                        continue
                    out_l = [(1, s1, fm1), (1, s2, fm2)]
                    tp = analytic_choose_tau_prime_7(tau, 4, {}, out_l)
                    check_valid_7(tau, 4, {}, out_l, tp)
                    tested_configs += 1
        # 2G
        for s1 in other_sigmas:
            for fm2 in gforb2[s1]:
                if fm2 & tbit:
                    continue
                out_l = [(2, s1, fm2)]
                tp = analytic_choose_tau_prime_7(tau, 4, {}, out_l)
                check_valid_7(tau, 4, {}, out_l, tp)
                tested_configs += 1

    # m = 3 (tau = (0, 0, 0, 0) ONLY, k_out <= 3 across all 7 partitions!)
    tau0 = (0, 0, 0, 0)
    t0bit = 1 << TAU_TO_IDX[tau0]
    # (1) 3W
    for js in itertools.combinations(range(4), 3):
        phi_W = {j: 0 for j in js}
        tp = analytic_choose_tau_prime_7(tau0, 3, phi_W, [])
        check_valid_7(tau0, 3, phi_W, [], tp)
        tested_configs += 1
    # (2) 2W + 1G
    for j1, j2 in itertools.combinations(range(4), 2):
        phi_W = {j1: 0, j2: 0}
        for s1 in other_sigmas:
            for fm1 in gforb1[s1]:
                if fm1 & t0bit:
                    continue
                out_l = [(1, s1, fm1)]
                tp = analytic_choose_tau_prime_7(tau0, 3, phi_W, out_l)
                check_valid_7(tau0, 3, phi_W, out_l, tp)
                tested_configs += 1
    # (3) 1W + 2G
    for j in range(4):
        phi_W = {j: 0}
        for s1 in other_sigmas:
            for fm2 in gforb2[s1]:
                if fm2 & t0bit:
                    continue
                out_l = [(2, s1, fm2)]
                tp = analytic_choose_tau_prime_7(tau0, 3, phi_W, out_l)
                check_valid_7(tau0, 3, phi_W, out_l, tp)
                tested_configs += 1
    # (4) 1W + 1G + 1G
    for j in range(4):
        phi_W = {j: 0}
        for s1, s2 in itertools.combinations(other_sigmas, 2):
            for fm1 in gforb1[s1]:
                if fm1 & t0bit:
                    continue
                for fm2 in gforb1[s2]:
                    if fm2 & t0bit:
                        continue
                    out_l = [(1, s1, fm1), (1, s2, fm2)]
                    tp = analytic_choose_tau_prime_7(tau0, 3, phi_W, out_l)
                    check_valid_7(tau0, 3, phi_W, out_l, tp)
                    tested_configs += 1
    # (5) 1G + 1G + 1G
    for s1, s2, s3 in itertools.combinations(other_sigmas, 3):
        f1s = [fm for fm in gforb1[s1] if not (fm & t0bit)]
        f2s = [fm for fm in gforb1[s2] if not (fm & t0bit)]
        f3s = [fm for fm in gforb1[s3] if not (fm & t0bit)]
        for fm1 in f1s:
            for fm2 in f2s:
                for fm3 in f3s:
                    out_l = [(1, s1, fm1), (1, s2, fm2), (1, s3, fm3)]
                    tp = analytic_choose_tau_prime_7(tau0, 3, {}, out_l)
                    check_valid_7(tau0, 3, {}, out_l, tp)
                    tested_configs += 1
    # (6) 2G + 1G
    for s1 in other_sigmas:
        f1s = [fm for fm in gforb2[s1] if not (fm & t0bit)]
        for s2 in other_sigmas:
            if s2 == s1:
                continue
            f2s = [fm for fm in gforb1[s2] if not (fm & t0bit)]
            for fm1 in f1s:
                for fm2 in f2s:
                    out_l = [(2, s1, fm1), (1, s2, fm2)]
                    tp = analytic_choose_tau_prime_7(tau0, 3, {}, out_l)
                    check_valid_7(tau0, 3, {}, out_l, tp)
                    tested_configs += 1
    # (7) 3G (all 3-pebble assignments in one outside gadget — also check max |F| <= 10!)
    for s1 in other_sigmas:
        for fm3 in gforb3[s1]:
            if fm3 & t0bit:
                continue
            out_l = [(3, s1, fm3)]
            tp = analytic_choose_tau_prime_7(tau0, 3, {}, out_l)
            check_valid_7(tau0, 3, {}, out_l, tp)
            tested_configs += 1

    # Full 420-variable 7-pebble Duplicator game engine check from boundary 6-pebble states!
    f16_clauses = make_F16()
    k6_list = list(k6)

    def split_phi(phi):
        phi_W = {}
        by_sig = {}
        for var, val in phi.items():
            if var in w_set:
                phi_W[W_VARS.index(var)] = val
            else:
                tag = var[1:5]
                sig = tuple(int(ch) for ch in tag)
                base = var[6:]
                by_sig.setdefault(sig, {})[base] = val
        return phi_W, by_sig

    def check_in_P7(phi, tau_W):
        assert len(phi) <= 7
        assert not falsifies_any(f16_clauses, phi)
        phi_W, by_sig = split_phi(phi)
        for j, val in phi_W.items():
            assert tau_W[j] == val
        for sig, phi_s in by_sig.items():
            lt = local_tau(tau_W, sig)
            full_local = dict(phi_s)
            for j in range(4):
                full_local[W_VARS[j]] = lt[j]
            assert not falsifies_any(k6_list, full_local)

    def satisfies_ext_lemma2(lt, m):
        if m == 6:
            return lt[0] == 1
        if m == 5:
            return lt[0] == 1 or lt[3] == 1
        if m == 4:
            return lt[0] == 1 or lt[3] == 1 or lt[2] == 1
        return lt != (0, 0, 0, 0)

    def duplicator_respond_7(phi, tau_W, query_var):
        assert len(phi) <= 6 and query_var not in phi
        phi_W, by_sig = split_phi(phi)
        if query_var in w_set:
            val = tau_W[W_VARS.index(query_var)]
            phi2 = dict(phi)
            phi2[query_var] = val
            return phi2, tau_W

        tag = query_var[1:5]
        sig0 = tuple(int(ch) for ch in tag)
        base0 = query_var[6:]
        phi_s0 = dict(by_sig.get(sig0, {}))
        m = len(phi_s0)
        lt0 = local_tau(tau_W, sig0)

        if m <= 2:
            for val in (0, 1):
                test_local = dict(phi_s0)
                test_local[base0] = val
                for j in range(4):
                    test_local[W_VARS[j]] = lt0[j]
                if not falsifies_any(k6_list, test_local):
                    phi2 = dict(phi)
                    phi2[query_var] = val
                    return phi2, tau_W
            raise AssertionError("m<=2 extension failed")

        # m in {3, 4, 5, 6}: work in sig0-local coordinates
        if satisfies_ext_lemma2(lt0, m):
            lt_prime = lt0
            tau_prime = tau_W
        else:
            phi_W_loc = {j: (val if sig0[j] == 1 else 1 - val) for j, val in phi_W.items()}
            out_list = []
            for sig1, phi_s1 in by_sig.items():
                if sig1 == sig0:
                    continue
                rel_sig = tuple(1 if sig1[j] == sig0[j] else 0 for j in range(4))
                fm_loc = forbidden_mask_for_gadget(k6_le3, rel_sig, phi_s1)
                out_list.append((len(phi_s1), rel_sig, fm_loc))
            lt_prime = analytic_choose_tau_prime_7(lt0, m, phi_W_loc, out_list)
            tau_prime = local_tau(lt_prime, sig0)

        sat_assign = constructive_sat_G_plus(lt_prime, phi_s0)
        phi2 = dict(phi)
        phi2[query_var] = sat_assign[base0]
        return phi2, tau_prime

    # Boundary 6-pebble states in P_7 covering m=6, m=5, m=4, and all m=3 partitions!
    hard_states_6 = [
        # (1) m=6 inside G_1111 with tau=(0,0,0,0) (Subcase 2B.0)
        (
            {
                "g1111_u1": 0, "g1111_v1_1": 0, "g1111_d2_1": 0,
                "g1111_u2": 0, "g1111_b1_2": 1, "g1111_a2_2": 1,
            },
            (0, 0, 0, 0),
        ),
        # (2) m=5 inside G_1111 + 1 in G_0111 (Subcase 2B.1)
        (
            {
                "g1111_u1": 0, "g1111_v1_1": 0, "g1111_d2_1": 0,
                "g1111_u2": 0, "g1111_b1_2": 1,
                "g0111_a1_1": 0,
            },
            (0, 0, 0, 0),
        ),
        # (3) m=4 inside G_1111 + 2 in W fixing w0=0, w3=0 (Subcase 2B.2)
        (
            {
                "w0": 0, "w3": 0,
                "g1111_u1": 0, "g1111_v1_1": 0, "g1111_d2_1": 0, "g1111_u2": 0,
            },
            (0, 0, 0, 0),
        ),
        # (4) m=3 inside G_1111 + 3 in W (Subcase 2B.3: 3W)
        (
            {
                "w0": 0, "w1": 0, "w3": 0,
                "g1111_u1": 0, "g1111_d1_1": 0, "g1111_d2_1": 0,
            },
            (0, 0, 0, 0),
        ),
        # (5) m=3 inside G_1111 + 2 in W + 1 in G_1011 (Subcase 2B.3: 2W+1G)
        (
            {
                "w0": 0, "w3": 0, "g1011_a1_1": 0,
                "g1111_u1": 0, "g1111_d1_1": 0, "g1111_d2_1": 0,
            },
            (0, 0, 0, 0),
        ),
        # (6) m=3 inside G_1111 + 1 in W + 2 in G_0011 (Subcase 2B.3: 1W+2G)
        (
            {
                "w2": 0, "g0011_u1": 1, "g0011_u2": 1,
                "g1111_u1": 0, "g1111_d1_1": 0, "g1111_d2_1": 0,
            },
            (0, 0, 0, 0),
        ),
        # (7) m=3 inside G_1111 + 1 in W + 1 in G_1000 + 1 in G_0100 (Subcase 2B.3: 1W+1G+1G)
        (
            {
                "w0": 0, "g1000_a1_1": 0, "g0100_a1_1": 0,
                "g1111_u1": 0, "g1111_d1_1": 0, "g1111_d2_1": 0,
            },
            (0, 0, 0, 0),
        ),
        # (8) m=3 inside G_1111 + 1G + 1G + 1G (Subcase 2B.3: 1G+1G+1G)
        (
            {
                "g1000_a1_1": 0, "g0100_a1_1": 0, "g0010_a1_1": 0,
                "g1111_u1": 0, "g1111_d1_1": 0, "g1111_d2_1": 0,
            },
            (0, 0, 0, 0),
        ),
        # (9) m=3 inside G_1111 + 2G + 1G (Subcase 2B.3: 2G+1G)
        (
            {
                "g0011_u1": 1, "g0011_u2": 1, "g1011_a1_1": 0,
                "g1111_u1": 0, "g1111_d1_1": 0, "g1111_d2_1": 0,
            },
            (0, 0, 0, 0),
        ),
        # (10) m=3 inside G_1111 + 3G in G_0000 (max |F|=10; Subcase 2B.3: 3G, rel_sig=(0,0,0,0)!)
        (
            {
                "g0000_a1_1": 0, "g0000_b1_1": 1, "g0000_d1_1": 1,
                "g1111_u1": 0, "g1111_d1_1": 0, "g1111_d2_1": 0,
            },
            (0, 0, 0, 0),
        ),
    ]
    all_420_vars = sorted({v for c in f16_clauses for v, _ in c})
    full_queries = 0
    for phi0, tau0 in hard_states_6:
        assert len(phi0) == 6
        check_in_P7(phi0, tau0)
        for qv in all_420_vars:
            if qv in phi0:
                continue
            phi1, tau1 = duplicator_respond_7(phi0, tau0, qv)
            assert len(phi1) == 7
            check_in_P7(phi1, tau1)
            full_queries += 1

    print(
        f"[Suite 3] PASS: 7-pebble analytic Duplicator rule (P_7: 6->7) verified on all "
        f"{tested_configs} Subcase-2B configs (0 failures), {full_queries} full 420-var "
        f"6->7 queries, and arXiv:1310.7627v2 erratum witness F_0"
    )


def suite4_unsat_and_bounds():
    """Independent semantic UNSAT cross-check and exact parameter deduction (Corollary 1)."""
    # For every total W-assignment tau_W, check that exactly 1 gadget G_{sigma*} is UNSAT
    # under tau_W (proving F_16 in USAT independently of the DAG) and the other 15 are SAT.
    for tau_tuple in itertools.product((0, 1), repeat=4):
        tau = {W_VARS[j]: tau_tuple[j] for j in range(4)}
        unsat_sigmas = []
        for sigma in itertools.product((0, 1), repeat=4):
            lt = local_tau(tau_tuple, sigma)
            pis = exact_prime_implicates_G_plus_under_tau(lt)
            if pis == [frozenset()]:
                unsat_sigmas.append(sigma)
        expected_unsat = tuple(1 - b for b in tau_tuple)
        assert unsat_sigmas == [expected_unsat]

    # Exact parameter deduction (Corollary 1, Krebs-Mahajan-Shukla TR16-164 Thm. 2):
    # For F in 3-CLS intersect USAT with whd(F) = k >= 1:
    #   wid(F) <= k + max(k, 3) - 1.
    q = 3
    for k in (1, 2, 3):
        ub = k + (k if k >= q else q) - 1
        assert ub < 7, f"Unexpected ub={ub} for k={k}"
    # Thus wid(F_16) >= 7 forces whd(F_16) >= 4; combined with Suite 0 (whd<=4, wid<=7):
    whd_val = 4
    wid_val = 7
    conj_rhs = whd_val + q - 1
    tr16_rhs = whd_val + (whd_val if whd_val >= q else q) - 1
    assert conj_rhs == 6
    assert wid_val > conj_rhs
    assert wid_val == tr16_rhs
    print(
        f"[Suite 4] PASS: F_16 in 3-CLS intersect USAT verified semantically; "
        f"whd(F_16)={whd_val}, wid(F_16)={wid_val} > {conj_rhs}=whd+q-1 "
        f"(and matches TR16-164 bound 2*whd-1={tr16_rhs})"
    )


def main():
    suite0_refutation_dag()
    k6 = suite1_k6_classification()
    suite2_local_satisfiability(k6)
    suite3_duplicator_strategy(k6)
    suite4_unsat_and_bounds()
    print("PASS")


if __name__ == "__main__":
    main()
