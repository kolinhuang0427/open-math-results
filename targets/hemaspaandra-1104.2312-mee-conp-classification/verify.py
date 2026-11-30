#!/usr/bin/env python3
"""Exact zero-float verification of Sigma_2^p-completeness of MEE(Gamma) for
finite clausal constraint languages expressing {R_{2,1}, R_{1,2}, R_{0,3}}
(in particular Gamma_{k-CNF} for all fixed k >= 3).

Verifies:
1. Irreducibility of the three ternary clausal relations R_{2,1}, R_{1,2}, R_{0,3}.
2. Exactness of the linear-size reduction from 3-DNF-QSAT_2 to MEE(Gamma):
   - Every clause of phi, psi_YES (size K), and psi_NO (size K+1) belongs to
     {R_{2,1}, R_{1,2}, R_{0,3}} (with variable identification for width-2 clauses).
   - Every one of the 3P + 4M essential private points p(T) satisfies D(p(T)) = 1
     and D(p(T) ^ e_v) = 0 for every variable v appearing in T.
   - Every one of the P choice points q_i satisfies D(q_i) = 1, is uncovered by
     all 3P + 4M essential terms, and leaves D when flipping t_1 or flipping
     (z_{i,0}, z_{i,1}) jointly to (0, 0).
3. Exact SAT equivalence checks (Glucose3) on 8 crafted YES/NO 3-DNF-QSAT_2
   instances (including repeated/complementary literals, all-alpha, all-v,
   multi-witness YES, and single-failing-v NO instances) + 50 random fuzz tests.
4. Exhaustive global width-<=3 minimum-size verification (CEGAR over all
   width-<=3 prime implicants) on 30-var and 45-var YES/NO instances, proving
   exact minimum size = K on YES and K + 1 on NO.
5. Exact AST check: zero float constants and zero ast.Div nodes.
"""

import ast
from itertools import combinations, product
import os
import random
from pysat.card import CardEnc
from pysat.solvers import Glucose3


def verify_irreducibility_ternary_clauses():
    """Verify R_{2,1}, R_{1,2}, R_{0,3}, R_{3,0} are irreducible (HS11 Ex. 3.3(1))."""
    rels = {
        "R_{2,1}": lambda a, b, c: (a == 1) or (b == 1) or (c == 0),
        "R_{1,2}": lambda a, b, c: (a == 1) or (b == 0) or (c == 0),
        "R_{0,3}": lambda a, b, c: (a == 0) or (b == 0) or (c == 0),
        "R_{3,0}": lambda a, b, c: (a == 1) or (b == 1) or (c == 1),
    }
    pts3 = list(product([0, 1], repeat=3))
    for name, fn in rels.items():
        falsifying = [pt for pt in pts3 if not fn(*pt)]
        assert len(falsifying) == 1, f"{name} should have unique falsifying tuple"
        f0 = falsifying[0]
        # Flipping any single coordinate satisfies R, so any equivalent conjunction
        # of clauses must contain a clause falsified by f0 that depends on all 3 coords.
        for coord in range(3):
            f1 = list(f0)
            f1[coord] = 1 - f1[coord]
            assert fn(*f1), f"{name} failed single-flip irreducibility at coord {coord}"


def build_reduction(p: int, q: int, orig_clauses):
    """Build the linear-size reduction from 3-DNF-QSAT_2 to 3-DNF / Gamma_{3-CNF}.

    orig_clauses: list of m triples ((is_alpha, idx, sign), ...), where
      is_alpha=True:  idx in 0..p-1, sign in {0, 1} (1: alpha_idx, 0: ~alpha_idx)
      is_alpha=False: idx in 0..q-1, sign in {0, 1} (1: v_idx,     0: ~v_idx)
    """
    m = len(orig_clauses)
    P = p + 3  # alpha_0..alpha_{p-1}, beta_1=p, beta_2=p+1, beta_3=p+2
    t1, t2 = 0, 1

    def z(i: int, b: int) -> int:
        return 2 + 2 * i + b

    v_base = 2 + 2 * P
    y0 = v_base + q
    x_base = y0 + 1

    def x0(j: int) -> int:
        return x_base + 3 * j

    def x1(j: int) -> int:
        return x_base + 3 * j + 1

    def x2(j: int) -> int:
        return x_base + 3 * j + 2

    M = 1 + 4 * m
    sp_base = x_base + 3 * m

    def wv(r: int) -> int:
        return sp_base + 3 * r

    def uv(r: int) -> int:
        return sp_base + 3 * r + 1

    def sv(r: int) -> int:
        return sp_base + 3 * r + 2

    n_vars = sp_base + 3 * M

    def encode_lit(lit):
        is_a, idx, sign = lit
        if is_a:
            # alpha_idx -> ~z_{idx,0}, ~alpha_idx -> ~z_{idx,1}
            return (z(idx, 0), 0) if sign == 1 else (z(idx, 1), 0)
        return (v_base + idx, sign)

    b1, b2, b3 = p, p + 1, p + 2
    pre_clauses = [((y0, 1), (z(b1, 0), 0), (z(b2, 0), 0))]
    for j, (l1, l2, l3) in enumerate(orig_clauses):
        el1, el2, el3 = encode_lit(l1), encode_lit(l2), encode_lit(l3)
        pre_clauses.append(((y0, 0), (x0(j), 1), el1))
        pre_clauses.append(((x0(j), 0), (x1(j), 1), el2))
        pre_clauses.append(((x1(j), 0), (x2(j), 1), el3))
        pre_clauses.append(((y0, 0), (x2(j), 0), (z(b3, 0), 0)))
    assert len(pre_clauses) == M

    # Flipped-u_r encoding: dual CNF uses ONLY {R_{2,1}, R_{1,2}, R_{0,3}}!
    ess_terms = []
    choice_terms = []
    for i in range(P):
        ess_terms.append((f"E1_{i}", ((z(i, 1), 1), (z(i, 0), 0), (t2, 0))))
        ess_terms.append((f"E0_{i}", ((z(i, 1), 0), (z(i, 0), 1), (t2, 0))))
        ess_terms.append((f"N_{i}", ((z(i, 0), 0), (z(i, 1), 0), (t2, 1))))
        choice_terms.append((f"A_{i}", ((z(i, 1), 1), (t1, 1))))
        choice_terms.append((f"B_{i}", ((z(i, 0), 1), (t1, 1))))

    for r, (L1, L2, L3) in enumerate(pre_clauses):
        ess_terms.append((f"Q1_{r}", (L1, (wv(r), 1), (t2, 1))))
        ess_terms.append((f"Q2_{r}", ((wv(r), 0), (uv(r), 0), (t2, 1))))
        ess_terms.append((f"Q3_{r}", (L2, (uv(r), 1), (sv(r), 1))))
        ess_terms.append((f"Q4_{r}", (L3, (uv(r), 1), (sv(r), 0))))

    assert len(ess_terms) == 3 * P + 4 * M
    assert len(choice_terms) == 2 * P

    # Verify every negated term is a single clause in {R_{2,1}, R_{1,2}, R_{0,3}}
    # (and check k-CNF variable-identification padding for k = 3, 4, 5).
    for _, term in ess_terms + choice_terms + [("T*", ((t1, 1), (t2, 1)))]:
        assert 2 <= len(term) <= 3
        # In CNF negation: sign=0 -> positive literal, sign=1 -> negative literal
        pos_lits = [v for v, s in term if s == 0]
        neg_lits = [v for v, s in term if s == 1]
        if len(term) == 2:
            assert len(pos_lits) == 0 and len(neg_lits) == 2
            neg_lits = neg_lits + [neg_lits[-1]]  # variable identification -> R_{0,3}
        assert (len(pos_lits), len(neg_lits)) in {(2, 1), (1, 2), (0, 3)}
        # Every DNF term has >= 1 positive literal (so all-0 assignment satisfies phi = ~D)
        assert any(s == 1 for _, s in term)

    return {
        "p": p,
        "q": q,
        "m": m,
        "P": P,
        "M": M,
        "K": 4 * P + 4 * M,
        "n_vars": n_vars,
        "t1": t1,
        "t2": t2,
        "z": z,
        "v_base": v_base,
        "y0": y0,
        "x0": x0,
        "x1": x1,
        "x2": x2,
        "wv": wv,
        "uv": uv,
        "sv": sv,
        "pre_clauses": pre_clauses,
        "ess_terms": ess_terms,
        "choice_terms": choice_terms,
        "all_terms": [t for _, t in ess_terms] + [t for _, t in choice_terms],
    }


def verify_private_and_choice_points(inst):
    """Explicitly construct and verify all 3P+4M private points and P choice points."""
    p, m, P, M, n_vars = inst["p"], inst["m"], inst["P"], inst["M"], inst["n_vars"]
    t1, t2, z, y0 = inst["t1"], inst["t2"], inst["z"], inst["y0"]
    x0, x1, x2 = inst["x0"], inst["x1"], inst["x2"]
    wv, uv, sv = inst["wv"], inst["uv"], inst["sv"]
    pre_clauses = inst["pre_clauses"]
    ess_terms = inst["ess_terms"]
    all_terms = inst["all_terms"]

    def eval_term(pt, term):
        return all(pt[var] == sign for var, sign in term)

    def eval_D(pt):
        return any(eval_term(pt, t) for t in all_terms)

    def set_quiet_splits(pt, skip_r: int, forbidden_vars):
        forb = set(forbidden_vars)
        for r in range(M):
            if r == skip_r:
                continue
            L1, L2, L3 = pre_clauses[r]
            v1 = pt[L1[0]] == L1[1]
            v2 = pt[L2[0]] == L2[1]
            v3 = pt[L3[0]] == L3[1]
            if (not v1) and (L1[0] not in forb):
                pt[wv(r)] = 1
                pt[uv(r)] = 0
                pt[sv(r)] = 0
            elif (not v2) and (L2[0] not in forb):
                pt[wv(r)] = 0
                pt[uv(r)] = 1
                pt[sv(r)] = 1
            elif (not v3) and (L3[0] not in forb):
                pt[wv(r)] = 0
                pt[uv(r)] = 1
                pt[sv(r)] = 0
            else:
                raise AssertionError(
                    f"Clause {r} cannot be silenced avoiding {forb} (skip={skip_r})"
                )

    def check_private(label: str, term, pt):
        assert eval_term(pt, term), f"{label}: term false at private point"
        assert eval_D(pt), f"{label}: D false at private point"
        for var, _ in term:
            pt2 = pt[:]
            pt2[var] = 1 - pt2[var]
            assert not eval_D(pt2), f"{label}: flip of var {var} still in D"

    # 1. All 3P essential D_0 terms: E_{i,1}, E_{i,0}, N_i
    for i in range(P):
        for kind, vals_z, val_t2, term in [
            ("E1", (0, 1), 0, ((z(i, 1), 1), (z(i, 0), 0), (t2, 0))),
            ("E0", (1, 0), 0, ((z(i, 1), 0), (z(i, 0), 1), (t2, 0))),
            ("N", (0, 0), 1, ((z(i, 0), 0), (z(i, 1), 0), (t2, 1))),
        ]:
            pt = [0] * n_vars
            for k in range(P):
                pt[z(k, 0)] = 1
                pt[z(k, 1)] = 1
            pt[z(i, 0)] = vals_z[0]
            pt[z(i, 1)] = vals_z[1]
            pt[t1] = 0
            pt[t2] = val_t2
            pt[y0] = 1
            for j in range(m):
                pt[x0(j)] = 1
                pt[x1(j)] = 1
                pt[x2(j)] = 1
            set_quiet_splits(pt, skip_r=-1, forbidden_vars=(z(i, 0), z(i, 1), t2))
            check_private(f"{kind}_{i}", term, pt)

    def make_lit(pt, L, want: int):
        pt[L[0]] = L[1] if want else 1 - L[1]

    # 2. All 4M essential D_Phi' terms: Q_{r,1}, Q_{r,2}, Q_{r,3}, Q_{r,4}
    for r, (L1, L2, L3) in enumerate(pre_clauses):
        def config_clause(r_idx: int, val1: int, val2: int, val3: int):
            pt = [0] * n_vars
            for k in range(P):
                pt[z(k, 0)] = 1
                pt[z(k, 1)] = 1
            pt[t1] = 0
            pt[t2] = 1
            if r_idx == 0:
                make_lit(pt, L1, val1)
                make_lit(pt, L2, val2)
                make_lit(pt, L3, val3)
            else:
                j = (r_idx - 1) // 4
                sub = (r_idx - 1) % 4
                if sub == 3 and val3 == 1:
                    pt[y0] = 1
                    for jp in range(m):
                        pt[x0(jp)] = 1
                        pt[x1(jp)] = 1
                        pt[x2(jp)] = 1
                    make_lit(pt, L3, 1)
                elif sub == 3 and val1 == 0:
                    pt[y0] = 1
                    for jp in range(m):
                        pt[x0(jp)] = 1
                        pt[x1(jp)] = 1
                        pt[x2(jp)] = 1
                    make_lit(pt, L2, val2)
                elif sub == 3 and val1 == 1:
                    pt[y0] = 0
                    pt[x0(j)] = 0
                    pt[x1(j)] = 0
                    pt[x2(j)] = 1
                    make_lit(pt, pre_clauses[1 + 4 * j + 2][2], 0)
                elif sub == 0:
                    make_lit(pt, L1, val1)
                    make_lit(pt, L2, val2)
                    make_lit(pt, L3, val3)
                    pt[x1(j)] = 0
                    pt[x2(j)] = 0
                elif sub == 1:
                    pt[y0] = 1
                    make_lit(pt, L1, val1)
                    make_lit(pt, L2, val2)
                    make_lit(pt, L3, val3)
                    pt[x2(j)] = 0
                elif sub == 2:
                    pt[y0] = 1
                    pt[x0(j)] = 1
                    make_lit(pt, L1, val1)
                    make_lit(pt, L2, val2)
                    make_lit(pt, L3, val3)
            return pt

        for label, (v1, v2, v3), (w0, u0, s0), term in [
            (f"Q1_{r}", (1, 0, 0), (1, 1, 0), (L1, (wv(r), 1), (t2, 1))),
            (f"Q2_{r}", (0, 0, 0), (0, 0, 0), ((wv(r), 0), (uv(r), 0), (t2, 1))),
            (f"Q3_{r}", (0, 1, 0), (1, 1, 1), (L2, (uv(r), 1), (sv(r), 1))),
            (f"Q4_{r}", (0, 0, 1), (1, 1, 0), (L3, (uv(r), 1), (sv(r), 0))),
        ]:
            pt = config_clause(r, v1, v2, v3)
            pt[wv(r)] = w0
            pt[uv(r)] = u0
            pt[sv(r)] = s0
            set_quiet_splits(pt, skip_r=r, forbidden_vars=[var for var, _ in term])
            check_private(label, term, pt)

    # 3. All P choice points q_0 .. q_{P-1}
    for i in range(P):
        pt = [0] * n_vars
        pt[t1] = 1
        pt[t2] = 0
        pt[z(i, 0)] = 1
        pt[z(i, 1)] = 1
        # u_r = 0 for all r (already 0!) kills Q3_r and Q4_r; t2=0 kills Q1_r, Q2_r, N_k
        assert eval_D(pt), f"q_{i} not in D"
        assert not any(eval_term(pt, t) for _, t in ess_terms), f"q_{i} hit by essential"
        pt_t1 = pt[:]
        pt_t1[t1] = 0
        assert not eval_D(pt_t1), f"q_{i} flip t1 in D"
        pt_z = pt[:]
        pt_z[z(i, 0)] = 0
        pt_z[z(i, 1)] = 0
        assert not eval_D(pt_z), f"q_{i} flip z_i=(0,0) in D"


def neg_clause(term):
    return [-(v + 1) if s == 1 else (v + 1) for v, s in term]


def pos_assump(term):
    return [(v + 1) if s == 1 else -(v + 1) for v, s in term]


def check_dnf_equiv(terms_a, terms_b) -> bool:
    """Exact SAT check of equivalence (OR terms_a) <=> (OR terms_b)."""
    s_b = Glucose3(bootstrap_with=[neg_clause(t) for t in terms_b])
    for t in terms_a:
        if s_b.solve(assumptions=pos_assump(t)):
            s_b.delete()
            return False
    s_b.delete()
    s_a = Glucose3(bootstrap_with=[neg_clause(t) for t in terms_a])
    for t in terms_b:
        if s_a.solve(assumptions=pos_assump(t)):
            s_a.delete()
            return False
    s_a.delete()
    return True


def eval_qsat2_exact(p: int, q: int, orig_clauses):
    """Return list of all witness alpha in {0,1}^p with forall v Phi(alpha, v) = 1."""
    witnesses = []
    for a_bits in product([0, 1], repeat=p):
        ok = True
        for v_bits in product([0, 1], repeat=q):
            if not any(
                all((a_bits[idx] if is_a else v_bits[idx]) == sign for is_a, idx, sign in cl)
                for cl in orig_clauses
            ):
                ok = False
                break
        if ok:
            witnesses.append(a_bits)
    return witnesses


def verify_sat_equivalence(inst, orig_clauses):
    """Verify exact equivalence of size-K YES cover / failure of all size-K NO covers + size-(K+1) NO cover."""
    p, q, P, K = inst["p"], inst["q"], inst["P"], inst["K"]
    t1, t2, z = inst["t1"], inst["t2"], inst["z"]
    ess_only = [t for _, t in inst["ess_terms"]]
    all_terms = inst["all_terms"]
    witnesses = eval_qsat2_exact(p, q, orig_clauses)

    # Verify all-0 assignment satisfies phi = ~D (0-validity!)
    assert not any(all(0 == sign for _, sign in t) for t in all_terms)

    if witnesses:
        for a_orig in witnesses:
            a_full = a_orig + (1, 1, 1)
            D_yes = ess_only + [((z(i, 1 - a_full[i]), 1), (t1, 1)) for i in range(P)]
            assert len(D_yes) == K
            assert check_dnf_equiv(all_terms, D_yes)
        # Also verify every non-witness alpha fails at size K (if p <= 3)
        wit_set = set(witnesses)
        for a_orig in product([0, 1], repeat=p):
            if a_orig not in wit_set:
                a_full = a_orig + (1, 1, 1)
                D_bad = ess_only + [((z(i, 1 - a_full[i]), 1), (t1, 1)) for i in range(P)]
                assert not check_dnf_equiv(all_terms, D_bad)
    else:
        for a_full in product([0, 1], repeat=P):
            D_try = ess_only + [((z(i, 1 - a_full[i]), 1), (t1, 1)) for i in range(P)]
            assert not check_dnf_equiv(all_terms, D_try)
        D_no = ess_only + [((z(i, 1), 1), (t1, 1)) for i in range(P)] + [((t1, 1), (t2, 1))]
        assert len(D_no) == K + 1
        assert check_dnf_equiv(all_terms, D_no)


def verify_global_exact_min_3dnf(inst, expected_min: int):
    """Exhaustively enumerate ALL width-<=3 prime implicants and prove exact min size via CEGAR."""
    nv, P, M, K = inst["n_vars"], inst["P"], inst["M"], inst["K"]
    all_terms = inst["all_terms"]

    s_imp = Glucose3(bootstrap_with=[neg_clause(t) for t in all_terms])
    implicants = []
    imp_set = set()
    for w in range(1, 4):
        for bits in combinations(range(nv), w):
            for vals in product([0, 1], repeat=w):
                term = tuple(zip(bits, vals))
                if any(sub in imp_set for r in range(1, w) for sub in combinations(term, r)):
                    continue
                if not s_imp.solve(assumptions=pos_assump(term)):
                    implicants.append(term)
                    imp_set.add(term)
    s_imp.delete()

    # Verify exact set of essential prime implicants has size 3P + 4M
    ess_idx = []
    for i, term in enumerate(implicants):
        s_e = Glucose3(
            bootstrap_with=[neg_clause(implicants[j]) for j in range(len(implicants)) if j != i]
        )
        if s_e.solve(assumptions=pos_assump(term)):
            ess_idx.append(i)
        s_e.delete()
    assert len(ess_idx) == 3 * P + 4 * M

    # CEGAR exact check: UNSAT at expected_min - 1, SAT at expected_min
    for bound, should_exist in [(expected_min - 1, False), (expected_min, True)]:
        hs = Glucose3()
        for i in ess_idx:
            hs.add_clause([i + 1])
        for cl in CardEnc.atmost(
            lits=list(range(1, len(implicants) + 1)), bound=bound, top_id=len(implicants)
        ).clauses:
            hs.add_clause(cl)
        found = False
        while hs.solve():
            mod = hs.get_model()
            chosen = [implicants[i] for i in range(len(implicants)) if (i + 1) in mod]
            s_chk = Glucose3(bootstrap_with=[neg_clause(t) for t in chosen])
            cex = None
            for t in all_terms:
                if s_chk.solve(assumptions=pos_assump(t)):
                    cm = s_chk.get_model()
                    cex = [1 if (v + 1) in cm else 0 for v in range(nv)]
                    break
            s_chk.delete()
            if cex is None:
                found = True
                break
            cov = [
                i + 1
                for i, pt_term in enumerate(implicants)
                if all(cex[b] == v for b, v in pt_term)
            ]
            assert cov
            hs.add_clause(cov)
        hs.delete()
        assert found == should_exist, (
            f"Global CEGAR mismatch at bound={bound}: got {found}, expected {should_exist}"
        )


def main():
    verify_irreducibility_ternary_clauses()

    crafted_cases = [
        # (name, p, q, orig_clauses, expected_yes)
        (
            "NO_m1",
            1,
            1,
            [((True, 0, 1), (False, 0, 1), (False, 0, 1))],
            False,
        ),
        (
            "YES_m2_rep",
            1,
            1,
            [
                ((True, 0, 1), (False, 0, 1), (False, 0, 1)),
                ((True, 0, 1), (False, 0, 0), (False, 0, 0)),
            ],
            True,
        ),
        (
            "NO_m2_rep",
            1,
            1,
            [
                ((True, 0, 1), (False, 0, 1), (False, 0, 1)),
                ((True, 0, 0), (False, 0, 0), (False, 0, 0)),
            ],
            False,
        ),
        (
            "YES_p1_q2_m4",
            1,
            2,
            [
                ((True, 0, 1), (False, 0, 1), (False, 1, 1)),
                ((True, 0, 1), (False, 0, 0), (False, 1, 1)),
                ((True, 0, 1), (False, 0, 1), (False, 1, 0)),
                ((True, 0, 1), (False, 0, 0), (False, 1, 0)),
            ],
            True,
        ),
        (
            "NO_single_failing_v",
            1,
            2,
            [
                ((True, 0, 1), (False, 0, 1), (False, 1, 1)),
                ((True, 0, 1), (False, 0, 0), (False, 1, 1)),
                ((True, 0, 1), (False, 0, 1), (False, 1, 0)),
                ((True, 0, 0), (False, 0, 0), (False, 1, 0)),
            ],
            False,
        ),
        (
            "YES_p2_q1_distinct",
            2,
            1,
            [
                ((True, 0, 1), (True, 1, 0), (False, 0, 1)),
                ((True, 0, 1), (True, 1, 0), (False, 0, 0)),
            ],
            True,
        ),
        (
            "YES_all_alpha",
            3,
            1,
            [
                ((True, 0, 1), (True, 1, 0), (True, 2, 1)),
                ((True, 0, 0), (True, 1, 1), (True, 2, 0)),
            ],
            True,
        ),
        (
            "NO_contradictory_lit",
            1,
            2,
            [
                ((True, 0, 1), (False, 0, 1), (False, 0, 0)),
                ((False, 0, 1), (False, 1, 1), (False, 1, 0)),
            ],
            False,
        ),
    ]

    for name, p, q, cls, exp_yes in crafted_cases:
        wits = eval_qsat2_exact(p, q, cls)
        assert bool(wits) == exp_yes, f"{name} QSAT_2 truth mismatch"
        inst = build_reduction(p, q, cls)
        verify_private_and_choice_points(inst)
        verify_sat_equivalence(inst, cls)
        if name in {"NO_m1", "YES_m2_rep", "NO_m2_rep"}:
            verify_global_exact_min_3dnf(inst, inst["K"] if exp_yes else inst["K"] + 1)

    # 50 deterministic random 3-DNF-QSAT_2 fuzz tests
    rng = random.Random(20261130)
    for _ in range(50):
        p = rng.randint(1, 3)
        q = rng.randint(1, 3)
        m = rng.randint(1, 6)
        pool = [(True, i) for i in range(p)] + [(False, j) for j in range(q)]
        cls = []
        for _ in range(m):
            chosen = [rng.choice(pool) for _ in range(3)]
            cls.append(tuple((is_a, idx, rng.randint(0, 1)) for is_a, idx in chosen))
        inst = build_reduction(p, q, cls)
        verify_private_and_choice_points(inst)
        verify_sat_equivalence(inst, cls)

    # Exact zero-float / zero-truediv AST audit
    with open(os.path.abspath(__file__), "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    floats = [
        n.value
        for n in ast.walk(tree)
        if isinstance(n, ast.Constant) and isinstance(n.value, float)
    ]
    truedivs = [n for n in ast.walk(tree) if isinstance(n, ast.Div)]
    assert not floats, f"Float constants forbidden: {floats}"
    assert not truedivs, f"True division forbidden: {len(truedivs)}"

    print("PASS")


if __name__ == "__main__":
    main()
