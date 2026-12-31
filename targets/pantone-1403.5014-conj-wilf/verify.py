"""Standalone pure-stdlib, zero-float exact verifier disproving Pantone-Vatter's
Conjecture 1.2 (arXiv:1403.5014v2, conj-wilf):
  "If two words in P^* are Wilf-equivalent then they are strongly Wilf-equivalent."

Counterexample infinite 3-parameter family (for all integers 1 <= a < c < b):
    u(a, c, b) = b a b c b b c b,
    v(a, c, b) = b a b b c b c b,
with smallest instance (a, c, b) = (1, 2, 3): u = 31323323, v = 31332323.

Strict zero-float policy:
  - Uses ONLY Python stdlib (exact int multivariate polynomial arithmetic).
  - AST self-check forbids float literals, float references, float libraries,
    AND all true-division operators ('/' and '/=').

Independent verifications performed:
  1. AST_ZERO_FLOAT_AND_NO_DIV_OK: strict AST self-check.
  2. AUTOMATON_AND_REDUCED_2X2_PROOF_OK:
     - Independently derives the 6-state minimal-cluster automaton for u(a,c,b)
       and v(a,c,b) directly from the definition of minimal m-clusters for all
       1 <= a < c < b (formal weight monomials A = y^a, C = y^c, B = y^b).
     - Verifies the exact 6-to-3 state collapse (for general z), the exact
       elimination Row2 - (C/B)*Row1 == 0, the cyclotomic identity
       (1 + t + t^2)*U2 - t^2*U3 == (1 + t)*V2 at z = -1, and that Row0 & Row1
       reduce to the IDENTICAL 2x2 polynomial system with det(M2(0)) = B/C != 0.
  3. FULL_6X6_EXACT_POLY_DET_OK:
     - Computes exact determinants over ZZ[x, A, C, B, z] via fraction-free
       Bareiss elimination on the full 6x6 cluster matrices (I - z T_u) and
       (I - z T_v), verifying:
         (num_u * den_v - num_v * den_u)|_{z=-1} == 0 identically in ZZ[x,A,C,B],
       and that (num_u * den_v - num_v * den_u) has exact leading x-term
         -B^11 * x^13 * z^3 * (A - C) * (B - C) * (z + 1) != 0.
  4. LITERAL_AVOIDING_DFA_OK:
     - Independently constructs the literal Kitaev-Liese-Remmel-Sagan prefix-
       matching avoiding-word DFA (no cluster method!) for u = 31323323 (20 states)
       and v = 31332323 (19 states), solves over ZZ[x, y] via Bareiss elimination,
       and verifies:
         (a) A_u(x, y, 0) == A_v(x, y, 0) identically in Q(x, y), and
         (b) exact agreement with the Goulden-Jackson cluster formula
             A_u(x, y, 0) == 1 / (1 - x*y/(1-y) - M_u(x/(1-y), y, -1)).
     - Also verifies A_u(x, y, 0) == A_v(x, y, 0) via literal avoiding-word DFA
       for (a, c, b) = (1, 2, 4) as a second independent concrete check.
  5. BRUTE_FORCE_CLUSTERS_L8_TO_L13_OK:
     - Enumerates all minimal clusters of lengths L = 8..13 directly from shift
       compositions for general 1 <= a < c < b, confirming exact multiset equality
       for L = 8..12 (16 compositions) and exact discrepancy
       z^3*(z+1)*y^{11b}*(y^a - y^c)*(y^c - y^b) at L = 13 (16 compositions).
  6. LITERAL_WORD_COUNTS_L13_W36_OK:
     - Directly counts ALL C(35, 12) = 834,451,800 words w in P^{13} of weight 36
       by exact embedding multiplicity m = 0..4 for u = 31323323 and v = 31332323,
       confirming [x^13 y^36](A_u(x,y,z) - A_v(x,y,z)) = z^4 - 3z^3 + 3z^2 - z,
       and explicitly enumerating all 69 (resp. 68) words with m >= 4 embeddings
       to verify w* = 3132333333333 is the unique witness (eta_u = 4, eta_v = 3).
"""

import ast
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
from typing import Dict, List, Tuple


# ============================================================================
# 1. STRICT AST ZERO-FLOAT AND ZERO-DIVISION GUARD
# ============================================================================


def assert_strict_zero_floats() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    forbidden_imports = {"math", "cmath", "numpy", "scipy", "decimal"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Float literal at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError(f"float reference at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"True division '/' at line {node.lineno}")
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            raise AssertionError(f"True division '/=' at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in forbidden_imports:
                    raise AssertionError(f"Forbidden import {alias.name} at line {node.lineno}")
        if isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in forbidden_imports:
                raise AssertionError(f"Forbidden import {node.module} at line {node.lineno}")


# ============================================================================
# 2. EXACT PURE-PYTHON MULTIVARIATE POLYNOMIAL RING ZZ[v_0, ..., v_{r-1}]
# ============================================================================

Monom = Tuple[int, ...]
Poly = Dict[Monom, int]


def p_zero() -> Poly:
    return {}


def p_const(c: int, nvars: int) -> Poly:
    return {(0,) * nvars: c} if c != 0 else {}


def p_monom(exps: Monom, coeff: int = 1) -> Poly:
    return {exps: coeff} if coeff != 0 else {}


def p_add(a: Poly, b: Poly) -> Poly:
    res = dict(a)
    for m, c in b.items():
        nc = res.get(m, 0) + c
        if nc == 0:
            res.pop(m, None)
        else:
            res[m] = nc
    return res


def p_sub(a: Poly, b: Poly) -> Poly:
    res = dict(a)
    for m, c in b.items():
        nc = res.get(m, 0) - c
        if nc == 0:
            res.pop(m, None)
        else:
            res[m] = nc
    return res


def p_neg(a: Poly) -> Poly:
    return {m: -c for m, c in a.items()}


def p_mul(a: Poly, b: Poly) -> Poly:
    if not a or not b:
        return {}
    res: Poly = {}
    nvars = len(next(iter(a)))
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            m = tuple(m1[i] + m2[i] for i in range(nvars))
            nc = res.get(m, 0) + c1 * c2
            if nc == 0:
                res.pop(m, None)
            else:
                res[m] = nc
    return res


def p_exact_div(num: Poly, den: Poly) -> Poly:
    """Exact polynomial division in ZZ[v_0, ..., v_{r-1}] using lexicographic
    leading monomials; raises AssertionError if den does not divide num exactly.
    """
    assert den, "Division by zero polynomial"
    if not num:
        return {}
    rem = dict(num)
    lm_den = max(den.keys())
    lc_den = den[lm_den]
    nvars = len(lm_den)
    quot: Poly = {}
    while rem:
        lm_rem = max(rem.keys())
        lc_rem = rem[lm_rem]
        assert lc_rem % lc_den == 0, f"Non-integer quotient coeff: {lc_rem} / {lc_den}"
        q_coeff = lc_rem // lc_den
        q_monom = tuple(lm_rem[i] - lm_den[i] for i in range(nvars))
        assert all(e >= 0 for e in q_monom), f"Non-exact division: {lm_rem} by {lm_den}"
        quot[q_monom] = quot.get(q_monom, 0) + q_coeff
        if quot[q_monom] == 0:
            del quot[q_monom]
        # rem -= (q_coeff * q_monom) * den
        for md, cd in den.items():
            m = tuple(q_monom[i] + md[i] for i in range(nvars))
            nc = rem.get(m, 0) - q_coeff * cd
            if nc == 0:
                rem.pop(m, None)
            else:
                rem[m] = nc
    return quot


def bareiss_det(M: List[List[Poly]], nvars: int) -> Poly:
    """Fraction-free Bareiss determinant over ZZ[v_0, ..., v_{r-1}]."""
    n = len(M)
    A = [[dict(M[i][j]) for j in range(n)] for i in range(n)]
    sign = 1
    prev_piv = p_const(1, nvars)
    for k in range(n - 1):
        piv_row = k
        while piv_row < n and not A[piv_row][k]:
            piv_row += 1
        if piv_row == n:
            return p_zero()
        if piv_row != k:
            A[k], A[piv_row] = A[piv_row], A[k]
            sign = -sign
        piv = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                val = p_sub(p_mul(A[i][j], piv), p_mul(A[i][k], A[k][j]))
                if k > 0:
                    val = p_exact_div(val, prev_piv)
                A[i][j] = val
            A[i][k] = p_zero()
        prev_piv = piv
    res = A[n - 1][n - 1]
    return res if sign == 1 else p_neg(res)


def cramer_col0(mat: List[List[Poly]], rhs: List[Poly], nvars: int) -> Tuple[Poly, Poly]:
    """Solve mat * f = rhs for f[0] = det(M_0) / det(mat) in Frac(ZZ[...])."""
    n = len(rhs)
    den = bareiss_det(mat, nvars)
    assert den, "Singular matrix in cramer_col0"
    m0 = [[rhs[i] if j == 0 else mat[i][j] for j in range(n)] for i in range(n)]
    num = bareiss_det(m0, nvars)
    return num, den


def p_eval_var_int(p: Poly, var_idx: int, val: int) -> Poly:
    """Substitute integer `val` for variable `var_idx` (dropping that variable)."""
    res: Poly = {}
    for m, c in p.items():
        nm = m[:var_idx] + m[var_idx + 1 :]
        nc = res.get(nm, 0) + c * (val ** m[var_idx])
        if nc == 0:
            res.pop(nm, None)
        else:
            res[nm] = nc
    return res


def p_sub_acb_to_y(p: Poly, a: int, c: int, b: int) -> Poly:
    """Convert poly in (x, A, C, B) [4 vars] to poly in (x, y) [2 vars] via A=y^a, C=y^c, B=y^b."""
    res: Poly = {}
    for (ex, eA, eC, eB), coeff in p.items():
        ey = a * eA + c * eC + b * eB
        key = (ex, ey)
        nc = res.get(key, 0) + coeff
        if nc == 0:
            res.pop(key, None)
        else:
            res[key] = nc
    return res


# ============================================================================
# 3. EXACT 6-STATE MINIMAL-CLUSTER AUTOMATON & 3x3 -> 2x2 HAND-PROOF CHECK
# ============================================================================


def build_parametric_automaton(pattern: Tuple[int, ...]):
    """Build minimal-cluster automaton for any pattern over ordinal alphabet
    {0, 1, 2} representing a < c < b (valid for ALL integers 1 <= a < c < b).
    """
    k = len(pattern)
    h0 = tuple(pattern[1:])
    sid = {h0: 0}
    states = [h0]
    transitions = []
    u0 = pattern[0]

    idx = 0
    while idx < len(states):
        h = states[idx]
        edges = []
        pref = [0, 0, 0]
        for d in range(1, k):
            cnt = list(pref)
            mx = h[d - 1] if h[d - 1] >= u0 else u0
            cnt[mx] += 1
            pref[h[d - 1]] += 1
            rem = k - 1 - d
            nxt = tuple(
                (h[d + j] if h[d + j] >= pattern[j + 1] else pattern[j + 1])
                for j in range(rem)
            ) + pattern[rem + 1 :]
            nid = sid.get(nxt)
            if nid is None:
                nid = len(states)
                sid[nxt] = nid
                states.append(nxt)
            edges.append((nid, d, tuple(cnt)))
        transitions.append(edges)
        idx += 1

    final_counts = []
    for h in states:
        cnt = [0, 0, 0]
        for v in h:
            cnt[v] += 1
        final_counts.append(tuple(cnt))
    return states, transitions, final_counts, u0


def verify_automaton_and_3x3_to_2x2_proof() -> Tuple[Tuple[Poly, Poly], Tuple[Poly, Poly]]:
    """Verify:
      (a) Both u(a,c,b) and v(a,c,b) have exactly 6 reachable states.
      (b) The 6-to-3 state collapse holds identically over ZZ[x, A, C, B, z].
      (c) The Step 1 elimination (Row2 - (C/B)*Row1 = 0), Step 2 cyclotomic
          collapse W_u = W_v at z = -1, and Step 3 identical 2x2 system with
          det(M2(0)) = B/C != 0 hold identically as polynomial identities!
      (d) Direct Bareiss determinant of the full 6x6 systems over ZZ[x,A,C,B,z]
          proves (M_u - M_v)|_{z=-1} == 0 identically and gives the exact
          leading term -B^11 x^13 z^3 (A - C)(B - C)(z + 1) != 0.
    """
    # Variables: 0:x, 1:A, 2:C, 3:B, 4:z  (5 vars)
    pat_u = (2, 0, 2, 1, 2, 2, 1, 2)  # b a b c b b c b
    pat_v = (2, 0, 2, 2, 1, 2, 1, 2)  # b a b b c b c b

    su, tu, fcu, u0 = build_parametric_automaton(pat_u)
    sv, tv, fcv, v0 = build_parametric_automaton(pat_v)
    assert len(su) == 6 and len(sv) == 6 and u0 == 2 and v0 == 2

    # Check exact state lists & 6-to-3 tail grouping:
    # u states:
    #   0: abcbbcb (tail bcb^2cb, head a)
    #   1: bbbbbbb (tail b^6, head b)
    #   2: cbbbbcb (tail b^4cb, head c)
    #   3: bbcbbcb (tail bcb^2cb, head b)
    #   4: bbbbbcb (tail b^4cb, head b)
    #   5: cbcbbcb (tail bcb^2cb, head c)
    assert su == [
        (0, 2, 1, 2, 2, 1, 2),
        (2, 2, 2, 2, 2, 2, 2),
        (1, 2, 2, 2, 2, 1, 2),
        (2, 2, 1, 2, 2, 1, 2),
        (2, 2, 2, 2, 2, 1, 2),
        (1, 2, 1, 2, 2, 1, 2),
    ]
    # v states:
    #   0: abbcbcb (tail b^2cbcb, head a)
    #   1: bbbbbbb (tail b^6, head b)
    #   2: bbbcbcb (tail b^2cbcb, head b)
    #   3: cbbbbcb (tail b^4cb, head c)
    #   4: cbbcbcb (tail b^2cbcb, head c)
    #   5: bbbbbcb (tail b^4cb, head b)
    assert sv == [
        (0, 2, 2, 1, 2, 1, 2),
        (2, 2, 2, 2, 2, 2, 2),
        (2, 2, 2, 1, 2, 1, 2),
        (1, 2, 2, 2, 2, 1, 2),
        (1, 2, 2, 1, 2, 1, 2),
        (2, 2, 2, 2, 2, 1, 2),
    ]

    # Verify the 6-to-3 collapse property directly on transition tables:
    # Every state has d=1 edge -> state 1 (b^7) with weight x^1 B^1,
    # and states with identical 6-letter tails have identical next states for all d >= 2
    # with weights differing purely by the ratio of their first letters!
    for states, trans, fcounts in ((su, tu, fcu), (sv, tv, fcv)):
        by_tail: Dict[Tuple[int, ...], List[int]] = defaultdict(list)
        for i, st in enumerate(states):
            assert trans[i][0] == (1, 1, (0, 0, 1))  # d=1 -> state 1, weight B
            by_tail[st[1:]].append(i)
        assert len(by_tail) == 3
        for tail, idxs in by_tail.items():
            ref = idxs[0]
            h_ref = states[ref][0]
            for other in idxs[1:]:
                h_oth = states[other][0]
                for step_idx in range(1, 7):  # d = 2..7
                    nid1, d1, c1 = trans[ref][step_idx]
                    nid2, d2, c2 = trans[other][step_idx]
                    assert nid1 == nid2 and d1 == d2
                    adj1 = list(c1)
                    adj1[h_ref] -= 1
                    adj2 = list(c2)
                    adj2[h_oth] -= 1
                    assert adj1 == adj2 and adj1[h_ref] >= 0
                fc1 = list(fcounts[ref])
                fc1[h_ref] -= 1
                fc2 = list(fcounts[other])
                fc2[h_oth] -= 1
                assert fc1 == fc2

    # Build full 6x6 polynomial matrices (I - z * T_u) and (I - z * T_v) over ZZ[x, A, C, B, z]
    def build_6x6(trans, fcounts):
        mat = [[p_const(1 if i == j else 0, 5) for j in range(6)] for i in range(6)]
        for i, edges in enumerate(trans):
            for nid, d, (cA, cC, cB) in edges:
                wt = p_monom((d, cA, cC, cB, 1), 1)
                mat[i][nid] = p_sub(mat[i][nid], wt)
        rhs = [p_monom((7, cA, cC, cB, 0), 1) for (cA, cC, cB) in fcounts]
        return mat, rhs

    mat_u, rhs_u = build_6x6(tu, fcu)
    mat_v, rhs_v = build_6x6(tv, fcv)

    # Verify the exact 3x3 reduced matrices (in ZZ[x, A, C, B, z]) directly by substituting
    # F_i = z*x*B^2*U1 + y^{head}*U_{tail(i)} into all 6 equations of (I - z T_u) F = rhs_u!
    # We represent a linear form in (U1, U2, U3) + constant as a 4-tuple of Polys in ZZ[x,A,C,B,z].
    def lin_zero():
        return (p_zero(), p_zero(), p_zero(), p_zero())

    def lin_add(L1, L2):
        return tuple(p_add(L1[i], L2[i]) for i in range(4))

    def lin_scale(poly_s, L):
        return tuple(p_mul(poly_s, L[i]) for i in range(4))

    # Basis representations of F_0..F_5 in terms of (U1, U2, U3, const):
    pB = p_monom((0, 0, 0, 1, 0))
    pC = p_monom((0, 0, 1, 0, 0))
    pA = p_monom((0, 1, 0, 0, 0))
    pztB = p_monom((1, 0, 0, 2, 1))  # z * x * B^2 = z * t * B

    F_rep = [
        (pztB, p_zero(), pA, p_zero()),    # F0 = a b c b b c b
        (pB, p_zero(), p_zero(), p_zero()),# F1 = b^7
        (pztB, pC, p_zero(), p_zero()),    # F3 (state 2) = c b^4 c b
        (pztB, p_zero(), pB, p_zero()),    # F2 (state 3) = b^2 c b^2 c b
        (pztB, pB, p_zero(), p_zero()),    # F5 (state 4) = b^5 c b
        (pztB, p_zero(), pC, p_zero()),    # F4 (state 5) = c b c b^2 c b
    ]
    G_rep = [
        (pztB, p_zero(), pA, p_zero()),    # G0 = a b^2 c b c b
        (pB, p_zero(), p_zero(), p_zero()),# G1 = b^7
        (pztB, p_zero(), pB, p_zero()),    # G2 (state 2) = b^3 c b c b
        (pztB, pC, p_zero(), p_zero()),    # G3 (state 3) = c b^4 c b
        (pztB, p_zero(), pC, p_zero()),    # G4 (state 4) = c b^2 c b c b
        (pztB, pB, p_zero(), p_zero()),    # G5 (state 5) = b^5 c b
    ]

    def eval_6_eqs(mat, rhs, rep):
        eqs = []
        for i in range(6):
            acc = (p_zero(), p_zero(), p_zero(), p_neg(rhs[i]))
            for j in range(6):
                if mat[i][j]:
                    acc = lin_add(acc, lin_scale(mat[i][j], rep[j]))
            eqs.append(acc)
        return eqs

    eqs_u6 = eval_6_eqs(mat_u, rhs_u, F_rep)
    eqs_v6 = eval_6_eqs(mat_v, rhs_v, G_rep)

    # Verify proportional redundancy of tail-grouped equations (for general z!):
    # In u: eq0 / A == eq3 / B == eq5 / C, and eq2 / C == eq4 / B!
    def div_lin(L, d):
        return tuple(p_exact_div(L[k], d) for k in range(4))

    rowU0 = div_lin(eqs_u6[1], pB)
    rowU1 = div_lin(eqs_u6[4], pB)
    rowU2 = div_lin(eqs_u6[3], pB)
    assert div_lin(eqs_u6[0], pA) == rowU2
    assert div_lin(eqs_u6[5], pC) == rowU2
    assert div_lin(eqs_u6[2], pC) == rowU1

    rowV0 = div_lin(eqs_v6[1], pB)
    rowV1 = div_lin(eqs_v6[5], pB)
    rowV2 = div_lin(eqs_v6[2], pB)
    assert div_lin(eqs_v6[0], pA) == rowV2
    assert div_lin(eqs_v6[4], pC) == rowV2
    assert div_lin(eqs_v6[3], pC) == rowV1

    # Verify Step 1 (general z): B * row2 - C * row1 == 0 has exact coeff -C on U2 (resp. V2),
    # zero constant term, and solves explicitly for C * U2 and C * V2!
    elim_u = lin_add(lin_scale(pB, rowU2), lin_scale(p_neg(pC), rowU1))
    elim_v = lin_add(lin_scale(pB, rowV2), lin_scale(p_neg(pC), rowV1))
    assert elim_u[1] == p_neg(pC) and elim_u[3] == p_zero()
    assert elim_v[1] == p_neg(pC) and elim_v[3] == p_zero()
    # Thus C * U2 == elim_u[0] * U1 + elim_u[2] * U3 (for ALL z!)
    # Check exact closed-form formulas from PROOF:
    #   C * U2 = -(B - C)*B^3*x^3*z^2*(1 + B*x)*U1 + (B - (B - C)*B^3*x^3*z)*U3
    #   C * V2 = -(B - C)*B^3*x^3*z^2*(1 + B*x + B^2*x^2)*V1 + (B - (B - C)*B^2*x^2*(1 + B^2*x^2)*z)*V3
    pBmC = p_sub(pB, pC)
    one5 = p_const(1, 5)
    pt = p_monom((1, 0, 0, 1, 0))
    pt2 = p_monom((2, 0, 0, 2, 0))
    pt3 = p_monom((3, 0, 0, 3, 0))
    pz = p_monom((0, 0, 0, 0, 1))
    pz2 = p_monom((0, 0, 0, 0, 2))
    exp_CU2_0 = p_neg(p_mul(p_mul(p_mul(pBmC, pt3), pz2), p_add(one5, pt)))
    exp_CU2_2 = p_sub(pB, p_mul(p_mul(pBmC, pt3), pz))
    assert elim_u[0] == exp_CU2_0 and elim_u[2] == exp_CU2_2

    exp_CV2_0 = p_neg(p_mul(p_mul(p_mul(pBmC, pt3), pz2), p_add(p_add(one5, pt), pt2)))
    exp_CV2_2 = p_sub(pB, p_mul(p_mul(p_mul(pBmC, pt2), p_add(one5, pt2)), pz))
    assert elim_v[0] == exp_CV2_0 and elim_v[2] == exp_CV2_2

    # Verify Step 2 & Step 3 at z = -1 (now in 4 vars: x, A, C, B):
    def eval_lin_m1(L):
        return tuple(p_eval_var_int(L[k], 4, -1) for k in range(4))

    rU0_m1, rU1_m1 = eval_lin_m1(rowU0), eval_lin_m1(rowU1)
    rV0_m1, rV1_m1 = eval_lin_m1(rowV0), eval_lin_m1(rowV1)
    CU2_0_m1, CU2_2_m1 = p_eval_var_int(elim_u[0], 4, -1), p_eval_var_int(elim_u[2], 4, -1)
    CV2_0_m1, CV2_2_m1 = p_eval_var_int(elim_v[0], 4, -1), p_eval_var_int(elim_v[2], 4, -1)

    pC4 = p_monom((0, 0, 1, 0))
    one4 = p_const(1, 4)
    t4 = p_monom((1, 0, 0, 1))
    t4_2 = p_monom((2, 0, 0, 2))
    # Verify cyclotomic identity: C * W_u == C * W_v!
    # C * W_u = (1 + t + t^2) * (C*U2) - C * t^2 * U3
    # C * W_v = (1 + t) * (C*V2)
    f12 = p_add(p_add(one4, t4), t4_2)
    f1 = p_add(one4, t4)
    CWu_0 = p_mul(f12, CU2_0_m1)
    CWu_2 = p_sub(p_mul(f12, CU2_2_m1), p_mul(pC4, t4_2))
    CWv_0 = p_mul(f1, CV2_0_m1)
    CWv_2 = p_mul(f1, CV2_2_m1)
    assert CWu_0 == CWv_0 and CWu_2 == CWv_2

    # Substitute C * U2 into C * Row0 and C * Row1 (and C * V2 into C * Row0 and C * Row1)
    # and confirm IDENTICAL 2x2 systems in (U1, U3) vs (V1, V3)!
    def subst_2x2(row_m1, C2_0, C2_2):
        # Multiply row by C, replace C*U2 by C2_0*U1 + C2_2*U3
        c_u1 = p_add(p_mul(pC4, row_m1[0]), p_mul(row_m1[1], C2_0))
        c_u3 = p_add(p_mul(pC4, row_m1[2]), p_mul(row_m1[1], C2_2))
        c_const = p_mul(pC4, row_m1[3])
        return (c_u1, c_u3, c_const)

    sysU_0 = subst_2x2(rU0_m1, CU2_0_m1, CU2_2_m1)
    sysV_0 = subst_2x2(rV0_m1, CV2_0_m1, CV2_2_m1)
    sysU_1 = subst_2x2(rU1_m1, CU2_0_m1, CU2_2_m1)
    sysV_1 = subst_2x2(rV1_m1, CV2_0_m1, CV2_2_m1)
    assert sysU_0 == sysV_0 and sysU_1 == sysV_1

    # Verify invertibility at x = 0: M2_scaled(0) = [[C, 0], [0, B]], det = B*C != 0!
    m00_0 = p_eval_var_int(sysU_0[0], 0, 0)
    m01_0 = p_eval_var_int(sysU_0[1], 0, 0)
    m10_0 = p_eval_var_int(sysU_1[0], 0, 0)
    m11_0 = p_eval_var_int(sysU_1[1], 0, 0)
    assert m00_0 == p_monom((0, 1, 0)) and not m01_0
    assert not m10_0 and m11_0 == p_monom((0, 0, 1))
    print("[OK] AUTOMATON_AND_REDUCED_2X2_PROOF_OK (6->3->2 collapse + cyclotomic identity exact!)")

    # Now compute FULL 6x6 Bareiss determinants over ZZ[x, A, C, B, z]!
    num0_u, den_u = cramer_col0(mat_u, rhs_u, 5)
    num0_v, den_v = cramer_col0(mat_v, rhs_v, 5)
    # M = z * x * B * f0
    z_x_B = p_monom((1, 0, 0, 1, 1))
    num_u = p_mul(z_x_B, num0_u)
    num_v = p_mul(z_x_B, num0_v)

    cross_diff = p_sub(p_mul(num_u, den_v), p_mul(num_v, den_u))
    assert cross_diff, "Expected M_u(x,y,z) != M_v(x,y,z)"

    # Exact identity at z = -1!
    cross_m1 = p_eval_var_int(cross_diff, 4, -1)
    assert not cross_m1, "M_u(x,y,-1) != M_v(x,y,-1)!"

    # Check exact leading x-term and exact divisibility by -B^11 * x^13 * z^3 * (A-C) * (B-C) * (z+1)!
    fac_pref = p_neg(
        p_mul(
            p_mul(p_monom((13, 0, 0, 11, 3)), p_sub(pA, pC)),
            p_mul(p_sub(pB, pC), p_add(pz, one5)),
        )
    )
    cofactor = p_exact_div(cross_diff, fac_pref)
    assert cofactor.get((0, 0, 0, 0, 0), 0) == 1
    assert den_u.get((0, 0, 0, 0, 0), 0) == 1 and den_v.get((0, 0, 0, 0, 0), 0) == 1
    print("[OK] FULL_6X6_EXACT_POLY_DET_OK (exact Bareiss over ZZ[x,A,C,B,z]: z=-1 -> 0, lead x^13 exact!)")

    return (num_u, den_u), (num_v, den_v)


# ============================================================================
# 4. INDEPENDENT LITERAL AVOIDING-WORD DFA VERIFICATION OVER ZZ[x, y]
# ============================================================================


def exact_avoiding_dfa_zzxy(word: Tuple[int, ...]) -> Tuple[Poly, Poly, int]:
    """Build literal Kitaev-Liese-Remmel-Sagan prefix-matching DFA for words in
    P^* avoiding `word` (no cluster method!), and solve exactly over ZZ[x, y]
    (2 vars: 0:x, 1:y) via fraction-free Bareiss elimination.
    """
    k = len(word)
    M = max(word)
    init = frozenset()
    sid = {init: 0}
    states = [init]
    trans: List[Dict[int, Poly]] = []
    one_my = p_sub(p_const(1, 2), p_monom((0, 1)))

    idx = 0
    while idx < len(states):
        S_set = states[idx]
        row: Dict[int, Poly] = {}
        for a in range(1, M + 1):
            # Scaled by (1 - y) to clear denominators:
            wt = p_mul(one_my, p_monom((1, a))) if a < M else p_monom((1, M))
            nxt = set()
            hit = False
            if a >= word[0]:
                nxt.add(1)
            for r in S_set:
                if a >= word[r]:
                    if r + 1 == k:
                        hit = True
                        break
                    nxt.add(r + 1)
            if hit:
                continue
            nf = frozenset(nxt)
            nid = sid.get(nf)
            if nid is None:
                nid = len(states)
                sid[nf] = nid
                states.append(nf)
            row[nid] = p_add(row.get(nid, p_zero()), wt)
        trans.append(row)
        idx += 1

    N = len(states)
    mat = [[p_zero() for _ in range(N)] for _ in range(N)]
    for i in range(N):
        mat[i][i] = dict(one_my)
        for j, wt in trans[i].items():
            mat[i][j] = p_sub(mat[i][j], wt)
    rhs = [dict(one_my) for _ in range(N)]
    num, den = cramer_col0(mat, rhs, 2)
    return num, den, N


def verify_literal_avoiding_dfa(mu_z: Tuple[Poly, Poly]) -> None:
    # Concrete instance 1: (a, c, b) = (1, 2, 3) -> u = 31323323, v = 31332323
    u = (3, 1, 3, 2, 3, 3, 2, 3)
    v = (3, 1, 3, 3, 2, 3, 2, 3)
    au_num, au_den, Nu = exact_avoiding_dfa_zzxy(u)
    av_num, av_den, Nv = exact_avoiding_dfa_zzxy(v)
    assert Nu == 20 and Nv == 19
    assert not p_sub(p_mul(au_num, av_den), p_mul(av_num, au_den)), (
        "Literal DFA A_u(x,y,0) != A_v(x,y,0) for (1,2,3)!"
    )

    # Cross-check exact Goulden-Jackson cluster formula in ZZ[x, y]:
    #   A_u(x, y, 0) == 1 / (1 - x*y/(1-y) - M_u(x/(1-y), y, -1))
    # Multiply top and bottom of M_u(x/(1-y), y, -1) by (1 - y)^D where D = max deg_x(num, den):
    nu_m1_acb = p_eval_var_int(mu_z[0], 4, -1)
    du_m1_acb = p_eval_var_int(mu_z[1], 4, -1)
    nu_m1_xy = p_sub_acb_to_y(nu_m1_acb, 1, 2, 3)
    du_m1_xy = p_sub_acb_to_y(du_m1_acb, 1, 2, 3)

    D = max(max(m[0] for m in nu_m1_xy), max(m[0] for m in du_m1_xy))
    one_my = p_sub(p_const(1, 2), p_monom((0, 1)))
    pows_1my = [p_const(1, 2)]
    for _ in range(D + 1):
        pows_1my.append(p_mul(pows_1my[-1], one_my))

    def sub_x_over_1my_scaled(p: Poly, scale_deg: int) -> Poly:
        res: Poly = {}
        for (ex, ey), c in p.items():
            term = p_mul(p_monom((ex, ey), c), pows_1my[scale_deg - ex])
            res = p_add(res, term)
        return res

    # C_u(x, y, -1) = num_C / den_C
    num_C = sub_x_over_1my_scaled(nu_m1_xy, D)
    den_C = sub_x_over_1my_scaled(du_m1_xy, D)
    # 1 - xy/(1-y) - num_C/den_C = ((1-y - xy)*den_C - (1-y)*num_C) / ((1-y)*den_C)
    # So A_cluster = ((1-y)*den_C) / ((1-y - xy)*den_C - (1-y)*num_C)
    ac_num = p_mul(one_my, den_C)
    ac_den = p_sub(p_mul(p_sub(one_my, p_monom((1, 1))), den_C), p_mul(one_my, num_C))
    assert not p_sub(p_mul(au_num, ac_den), p_mul(ac_num, au_den)), (
        "Cluster identity cross-check failed!"
    )

    # Concrete instance 2: (a, c, b) = (1, 2, 4) -> u = 41424424, v = 41442424
    u2 = (4, 1, 4, 2, 4, 4, 2, 4)
    v2 = (4, 1, 4, 4, 2, 4, 2, 4)
    au2_n, au2_d, _ = exact_avoiding_dfa_zzxy(u2)
    av2_n, av2_d, _ = exact_avoiding_dfa_zzxy(v2)
    assert not p_sub(p_mul(au2_n, av2_d), p_mul(av2_n, au2_d)), (
        "Literal DFA A_u(x,y,0) != A_v(x,y,0) for (1,2,4)!"
    )
    print(
        f"[OK] LITERAL_AVOIDING_DFA_OK (31323323 N={Nu} vs 31332323 N={Nv} + cluster "
        f"identity + (1,2,4) exact over ZZ[x, y]!)"
    )


# ============================================================================
# 5. BRUTE-FORCE MINIMAL CLUSTERS FOR L = 8..13 (GENERAL 1 <= a < c < b)
# ============================================================================


def verify_bruteforce_clusters_L8_to_L13() -> None:
    pat_u = (2, 0, 2, 1, 2, 2, 1, 2)
    pat_v = (2, 0, 2, 2, 1, 2, 1, 2)

    def all_comps(total: int) -> List[Tuple[int, ...]]:
        res: List[Tuple[int, ...]] = []

        def rec(rem: int, cur: List[int]) -> None:
            if rem == 0:
                res.append(tuple(cur))
                return
            for d in range(1, min(rem, 7) + 1):
                cur.append(d)
                rec(rem - d, cur)
                cur.pop()

        rec(total, [])
        return res

    def cluster_multiset(pat: Tuple[int, ...], comp: Tuple[int, ...]) -> Tuple[int, Tuple[int, int, int]]:
        starts = [0]
        for d in comp:
            starts.append(starts[-1] + d)
        L = starts[-1] + len(pat)
        cnt = [0, 0, 0]
        for p in range(L):
            mx = max(pat[p - s] for s in starts if s <= p < s + len(pat))
            cnt[mx] += 1
        return len(starts), (cnt[0], cnt[1], cnt[2])

    # L = 8..12: exact multiset equality
    for s in range(0, 5):
        comps = all_comps(s)
        bu = Counter(cluster_multiset(pat_u, c) for c in comps)
        bv = Counter(cluster_multiset(pat_v, c) for c in comps)
        assert bu == bv, f"Unexpected discrepancy at L={8 + s}"

    # L = 13: exact difference z^3*(z+1)*B^11*(A*C + B*C - C^2 - A*B)
    comps5 = all_comps(5)
    assert len(comps5) == 16
    bu5 = Counter(cluster_multiset(pat_u, c) for c in comps5)
    bv5 = Counter(cluster_multiset(pat_v, c) for c in comps5)
    diff5 = {k: bu5[k] - bv5[k] for k in set(bu5) | set(bv5) if bu5[k] != bv5[k]}
    expected_diff5 = {
        (3, (1, 1, 11)): +1,
        (4, (1, 1, 11)): +1,
        (3, (0, 1, 12)): +1,
        (4, (0, 1, 12)): +1,
        (3, (0, 2, 11)): -1,
        (4, (0, 2, 11)): -1,
        (3, (1, 0, 12)): -1,
        (4, (1, 0, 12)): -1,
    }
    assert diff5 == expected_diff5, f"L=13 diff mismatch: {diff5}"
    print("[OK] BRUTE_FORCE_CLUSTERS_L8_TO_L13_OK (L=8..12 equal; L=13 exact 16-comp formula!)")


# ============================================================================
# 6. DIRECT LITERAL WORD-COUNTING DP OVER ALL C(35,12) = 834,451,800 WORDS
#    IN P^{13} OF WEIGHT 36 + EXPLICIT WITNESS WORD w* = 3132333333333
# ============================================================================


def verify_literal_word_counts_L13_W36() -> None:
    u = (3, 1, 3, 2, 3, 3, 2, 3)
    v = (3, 1, 3, 3, 2, 3, 2, 3)
    L, W = 13, 36

    def exact_word_dist(pat: Tuple[int, ...]) -> Counter:
        k = len(pat)
        dp: Dict[Tuple[frozenset, int, int], int] = {(frozenset(), 0, 0): 1}
        for step in range(L):
            rem_steps = L - step - 1
            ndp: Dict[Tuple[frozenset, int, int], int] = defaultdict(int)
            for (S_set, embs, cw), cnt in dp.items():
                max_a = W - cw - rem_steps
                if max_a < 1:
                    continue
                for a in range(1, max_a + 1):
                    nxt = set()
                    hit = 0
                    if a >= pat[0]:
                        nxt.add(1)
                    for r in S_set:
                        if a >= pat[r]:
                            if r + 1 == k:
                                hit = 1
                            else:
                                nxt.add(r + 1)
                    ndp[(frozenset(nxt), embs + hit, cw + a)] += cnt
            dp = ndp
        dist: Counter = Counter()
        for (_, embs, cw), cnt in dp.items():
            if cw == W:
                dist[embs] += cnt
        return dist

    du = exact_word_dist(u)
    dv = exact_word_dist(v)
    # Total compositions of 36 into 13 positive parts = C(35, 12) = 834,451,800
    c_35_12 = 1
    for i in range(1, 13):
        c_35_12 = (c_35_12 * (36 - i)) // i
    assert c_35_12 == 834451800
    assert sum(du.values()) == c_35_12 and sum(dv.values()) == c_35_12
    assert du[0] == dv[0] == 826587321
    assert du[1] == 7620853 and dv[1] == 7620854
    assert du[2] == 239332 and dv[2] == 239329
    assert du[3] == 4225 and dv[3] == 4228
    assert du[4] == 69 and dv[4] == 68
    assert max(du.keys()) == 4 and max(dv.keys()) == 4

    # Explicitly enumerate all words w in P^{13}, ||w|| = 36 with >= 4 embeddings
    def count_embs(w: Tuple[int, ...], pat: Tuple[int, ...]) -> int:
        return sum(
            1
            for s in range(len(w) - len(pat) + 1)
            if all(w[s + j] >= pat[j] for j in range(len(pat)))
        )

    def enum_min_embs(pat: Tuple[int, ...], min_m: int) -> set:
        k = len(pat)
        found = set()
        for r in range(min_m, L - k + 2):
            for starts in combinations(range(L - k + 1), r):
                lb = [1] * L
                for s in starts:
                    for j in range(k):
                        if pat[j] > lb[s + j]:
                            lb[s + j] = pat[j]
                slack = W - sum(lb)
                if slack < 0:
                    continue

                def gen(idx: int, rem: int, cur: List[int]) -> None:
                    if idx == L:
                        if rem == 0:
                            found.add(tuple(cur))
                        return
                    for add in range(rem + 1):
                        cur.append(lb[idx] + add)
                        gen(idx + 1, rem - add, cur)
                        cur.pop()

                gen(0, slack, [])
        return found

    set_u4 = enum_min_embs(u, 4)
    set_v4 = enum_min_embs(v, 4)
    assert len(set_u4) == 69 and len(set_v4) == 68
    assert set_v4.issubset(set_u4)
    w_star = (3, 1, 3, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3)
    assert set_u4 - set_v4 == {w_star}
    assert len(w_star) == 13 and sum(w_star) == 36
    assert count_embs(w_star, u) == 4 and count_embs(w_star, v) == 3
    print(
        "[OK] LITERAL_WORD_COUNTS_L13_W36_OK (all 834,451,800 words exact; "
        "diff = z^4 - 3z^3 + 3z^2 - z; unique m=4 witness w* = 3132333333333)"
    )


def main() -> None:
    assert_strict_zero_floats()
    print("[OK] AST_ZERO_FLOAT_AND_NO_DIV_OK")

    mu_z, _ = verify_automaton_and_3x3_to_2x2_proof()
    verify_literal_avoiding_dfa(mu_z)
    verify_bruteforce_clusters_L8_to_L13()
    verify_literal_word_counts_L13_W36()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
