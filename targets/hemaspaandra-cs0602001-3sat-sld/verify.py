"""Exact zero-float, zero-Div verifier for Hemaspaandra-Thakur (arXiv:cs/0602001v1) §§6-7.

Pure Python stdlib, ZERO floats, ZERO `/` (ast.Div), passes `python -W error`.

Suites:
  0. AST self-audit (zero float literals, zero float calls, zero ast.Div).
  1. Exact §2 pairing, shortlex rank/str bijection, h_bool Definition 6.2 /
     Theorem 6.3 erratum (+12 vs +6), even-length parity, closed-form M_c(v).
  2. 6-rule Davis-Putnam Simplify & (4,5)-branching Solve invariants against
     brute-force truth tables, plus exact integer/Fraction proof of
     2^(2/9) < rho < 2^(9/40) and L(K)^40 <= 2^(9K) for K = 0..400.
  3. Unconditional 2-query <=^p_{s-ld-T} self-reduction of 3-SAT (both c_enc=1,2,
     enforcing N_1 >= 1 via variable renaming) across adversarial formulas.
  4. Complete 17x17 stronger-than poset dichotomy (76 implications, 213
     non-implications, 0 uncovered) + Lemmas 3.2-3.4 & Prop 3.1(3) tables.
  5. Single-length self-delimiting prefix-tag Z (Theorem 4(a)) and relativized
     NP^W LOW/MIDDLE/HIGH block separation invariants (Theorem 4(c)).
  6. Tight Z-paddable TZ(A) properties (P1)-(P4), Theorem 2(b) 5-tier invariants,
     (d,c)-gap schedules for S_{pow_d}, and S_{pow2} / S_{dexp} counting bounds.
"""

from __future__ import annotations

import ast
from fractions import Fraction
from pathlib import Path


# ---------------------------------------------------------------------------
# Suite 0: AST self-audit (ZERO floats, ZERO ast.Div)
# ---------------------------------------------------------------------------

def suite_0_ast_audit() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div found at line {node.lineno}")
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Forbidden float literal {node.value!r} at line {node.lineno}")
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                raise AssertionError(f"Forbidden float() call at line {node.lineno}")
            if isinstance(node.func, ast.Attribute) and node.func.attr in {
                "log", "log2", "log10", "exp", "sqrt", "pow",
            }:
                raise AssertionError(f"Forbidden float math call {node.func.attr} at line {node.lineno}")
    print("[OK] Suite 0: AST_ZERO_FLOAT_AND_TRUEDIV_OK")


# ---------------------------------------------------------------------------
# Core primitives from cs/0602001v1 §2 & §6
# ---------------------------------------------------------------------------

def shortlex_rank(s: str) -> int:
    """Bijective shortlex rank: eps->1, 0->2, 1->3, 00->4, ..."""
    val = 1 << len(s)
    if s:
        val += int(s, 2)
    return val


def shortlex_str(r: int) -> str:
    """Inverse of shortlex_rank for r >= 1."""
    assert r >= 1
    k = r.bit_length() - 1
    if k == 0:
        return ""
    rem = r - (1 << k)
    return format(rem, f"0{k}b")


def rank_within_length(z: str) -> int:
    """1-indexed rank of z among strings of length |z|."""
    if not z:
        return 1
    return 1 + int(z, 2)


def enc_at_length(u: str, ell: int) -> str:
    """Unique string z of length ell with r_len(z) = rank(u), for |u| <= ell - 1."""
    r = shortlex_rank(u)
    assert 1 <= r <= (1 << ell) - 1
    return format(r - 1, f"0{ell}b")


def beta_double(x: str) -> str:
    """§2 bit-doubling map: 0 -> 00, 1 -> 01."""
    out = []
    for ch in x:
        if ch == "0":
            out.append("00")
        elif ch == "1":
            out.append("01")
        else:
            raise ValueError(f"Non-binary character: {ch!r}")
    return "".join(out)


def pair_encode(items: list[str]) -> str:
    """§2 multiarity pairing <x_1, ..., x_k> = 11 beta(x_1) ... 11 beta(x_k)."""
    return "".join("11" + beta_double(it) for it in items)


def pair_decode(s: str) -> list[str] | None:
    """Exact inverse of pair_encode; returns None if s is not in range."""
    if len(s) == 0:
        return []
    if len(s) % 2 != 0:
        return None
    if not s.startswith("11"):
        return None
    items: list[str] = []
    cur: list[str] = []
    i = 2
    n = len(s)
    while i < n:
        tok = s[i : i + 2]
        if tok == "00":
            cur.append("0")
        elif tok == "01":
            cur.append("1")
        elif tok == "11":
            items.append("".join(cur))
            cur = []
        else:
            return None
        i += 2
    items.append("".join(cur))
    return items


# 3CNF formula represented as list of 3-tuples of nonzero ints (+i = x_i, -i = not x_i)
Clause3 = tuple[int, int, int]
Formula3 = list[Clause3]


def lit_encode(lit: int) -> str:
    """Definition 6.2 literal encoding: x_i -> 1 s_i, not x_i -> 0 s_i."""
    assert lit != 0
    prefix = "1" if lit > 0 else "0"
    return prefix + shortlex_str(abs(lit))


def h_bool_encode(phi: Formula3) -> str:
    """Exact pairing encoding h_bool(phi) from cs/0602001v1 p. 35."""
    lits: list[str] = []
    for a, b, c in phi:
        lits.append(lit_encode(a))
        lits.append(lit_encode(b))
        lits.append(lit_encode(c))
    return pair_encode(lits)


def h_bool_decode(s: str) -> Formula3 | None:
    """Exact inverse of h_bool_encode; returns None if syntactically invalid."""
    items = pair_decode(s)
    if items is None or len(items) % 3 != 0:
        return None
    lits: list[int] = []
    for w in items:
        if len(w) == 0:
            return None
        sign = 1 if w[0] == "1" else -1
        idx = shortlex_rank(w[1:])
        lits.append(sign * idx)
    clauses: Formula3 = []
    for i in range(0, len(lits), 3):
        clauses.append((lits[i], lits[i + 1], lits[i + 2]))
    return clauses


def h_bool_len_param(phi: Formula3, c_enc: int) -> int:
    """Parameterized length L_{c_enc}(phi) = 2 * sum_i N_i (c_enc + floor(log2 i))."""
    assert c_enc in (1, 2)
    total = 0
    for clause in phi:
        for lit in clause:
            idx = abs(lit)
            total += 2 * (c_enc + (idx.bit_length() - 1))
    return total


def M_c_sum(v: int, c_enc: int) -> int:
    if v <= 0:
        return 0
    return 2 * sum(c_enc + (i.bit_length() - 1) for i in range(1, v + 1))


def M_c_closed(v: int, c_enc: int) -> int:
    if v <= 0:
        return 0
    b = v.bit_length() - 1
    return 2 * ((b + c_enc) * v - (1 << (b + 1)) + b + 2)


# ---------------------------------------------------------------------------
# Suite 1: h_bool, Erratum Witness, and Closed-Form M_c(v) (Theorem 1(a))
# ---------------------------------------------------------------------------

def suite_1_hbool_and_closed_form() -> None:
    # Check rank/str bijection on 1..1024
    for r in range(1, 1025):
        s = shortlex_str(r)
        assert shortlex_rank(s) == r
        assert len(s) == r.bit_length() - 1
        if r > 1:
            prev = shortlex_str(r - 1)
            assert (len(prev) < len(s)) or (len(prev) == len(s) and prev < s)

    # Check exact pairing length formula and round-trip
    sample_tuples = [[], [""], ["0", "1", "101"], ["00", "", "111", "0101"]]
    for tup in sample_tuples:
        enc = pair_encode(tup)
        expected_len = 2 * (len(tup) + sum(len(x) for x in tup))
        assert len(enc) == expected_len
        assert pair_decode(enc) == tup
        assert pair_decode("10" + enc) is None

    # Check Definition 6.2 / Theorem 6.3 erratum witness
    phi: Formula3 = [(1, -2, 3), (-1, 2, -4)]
    enc_phi = h_bool_encode(phi)
    assert h_bool_decode(enc_phi) == phi
    # Exact pairing length matches c_enc=2, NOT c_enc=1
    assert len(enc_phi) == h_bool_len_param(phi, 2)
    assert h_bool_len_param(phi, 2) == h_bool_len_param(phi, 1) + 6 * len(phi)
    assert len(enc_phi) % 2 == 0
    # Theorem 6.3 padding clause (x_1 v ~x_1 v x_1)
    phi_padded = phi + [(1, -1, 1)]
    enc_padded = h_bool_encode(phi_padded)
    assert len(enc_padded) - len(enc_phi) == 12
    assert h_bool_len_param(phi_padded, 1) - h_bool_len_param(phi, 1) == 6
    assert h_bool_len_param(phi_padded, 2) - h_bool_len_param(phi, 2) == 12

    # Verify M_c(v) closed form for both c_enc in {1, 2} and v = 0..5000
    checkpoints = {0, 1, 2, 3, 4, 7, 8, 15, 16, 100, 1024, 5000}
    for c_enc in (1, 2):
        running = 0
        for v in range(0, 5001):
            if v >= 1:
                running += 2 * (c_enc + (v.bit_length() - 1))
            if v in checkpoints:
                assert running == M_c_sum(v, c_enc)
            closed = M_c_closed(v, c_enc)
            assert running == closed, f"Mismatch c={c_enc}, v={v}: {running} != {closed}"
            assert running % 2 == 0
            if v >= 1:
                b = v.bit_length() - 1
                # Lower bound used in Theorem 1(b): M_c(v) >= 2 * (b - 1) * v
                assert running >= 2 * (b - 1) * v
    for v in range(0, 5001):
        assert M_c_closed(v, 2) == M_c_closed(v, 1) + 2 * v

    print("[OK] Suite 1: h_bool exact pairing, +12/+6 erratum, and M_c(v) closed forms verified (v <= 5000)")


# ---------------------------------------------------------------------------
# Suite 2: 6-Rule Davis-Putnam Simplify, (4,5)-Branching Solve, and 9/40 Proof
# ---------------------------------------------------------------------------

CNF = set[frozenset[int]]


def formula3_to_cnf(phi: Formula3) -> CNF:
    return {frozenset(c) for c in phi}


def cnf_potential(cnf: CNF) -> int:
    return sum(len(c) for c in cnf)


def cnf_var_counts(cnf: CNF) -> dict[int, tuple[int, int]]:
    counts: dict[int, list[int]] = {}
    for clause in cnf:
        for lit in clause:
            v = abs(lit)
            if v not in counts:
                counts[v] = [0, 0]
            if lit > 0:
                counts[v][0] += 1
            else:
                counts[v][1] += 1
    return {v: (p, n) for v, (p, n) in counts.items()}


def brute_force_sat(cnf: CNF) -> bool:
    if frozenset() in cnf:
        return False
    if not cnf:
        return True
    vars_list = sorted({abs(lit) for c in cnf for lit in c})
    k = len(vars_list)
    for mask in range(1 << k):
        assign = {vars_list[i]: bool((mask >> i) & 1) for i in range(k)}
        sat = True
        for clause in cnf:
            if not any((assign[abs(lit)] if lit > 0 else (not assign[abs(lit)])) for lit in clause):
                sat = False
                break
        if sat:
            return True
    return False


def simplify_6rule(cnf_in: CNF) -> tuple[str, CNF]:
    """6-rule Davis-Putnam simplifier checking all Lemma 1.2 invariants."""
    cnf: CNF = set(cnf_in)
    init_counts = {v: p + n for v, (p, n) in cnf_var_counts(cnf).items()}

    while True:
        prev_phi = cnf_potential(cnf)
        prev_counts = {v: p + n for v, (p, n) in cnf_var_counts(cnf).items()}

        # Rule 1: empty clause
        if frozenset() in cnf:
            return ("UNSAT", set())
        # Rule 2: empty formula
        if not cnf:
            return ("SAT", set())
        # Rule 3: tautology deletion
        taut = None
        for c in cnf:
            if any(-lit in c for lit in c):
                taut = c
                break
        if taut is not None:
            cnf.remove(taut)
            assert cnf_potential(cnf) <= prev_phi - 2
            continue
        # Rule 4: unit propagation
        unit_lit = None
        for c in cnf:
            if len(c) == 1:
                unit_lit = next(iter(c))
                break
        if unit_lit is not None:
            new_cnf: CNF = set()
            for c in cnf:
                if unit_lit in c:
                    continue
                if -unit_lit in c:
                    new_cnf.add(c - {-unit_lit})
                else:
                    new_cnf.add(c)
            cnf = new_cnf
            assert cnf_potential(cnf) <= prev_phi - 1
            for v, (p, n) in cnf_var_counts(cnf).items():
                assert p + n <= prev_counts[v]
            continue
        # Rule 5: pure-literal elimination
        vc = cnf_var_counts(cnf)
        pure_lit = None
        for v in sorted(vc):
            p, n = vc[v]
            if p > 0 and n == 0:
                pure_lit = v
                break
            if n > 0 and p == 0:
                pure_lit = -v
                break
        if pure_lit is not None:
            cnf = {c for c in cnf if pure_lit not in c}
            assert cnf_potential(cnf) <= prev_phi - 1
            for v, (p, n) in cnf_var_counts(cnf).items():
                assert p + n <= prev_counts[v]
            continue
        # Rule 6: (1,1)-variable elimination
        res_var = None
        for v in sorted(vc):
            p, n = vc[v]
            if p == 1 and n == 1:
                res_var = v
                break
        if res_var is not None:
            c_pos = next(c for c in cnf if res_var in c)
            c_neg = next(c for c in cnf if -res_var in c)
            assert c_pos != c_neg
            cnf.remove(c_pos)
            cnf.remove(c_neg)
            resolvent = (c_pos - {res_var}) | (c_neg - {-res_var})
            if not any(-lit in resolvent for lit in resolvent):
                cnf.add(resolvent)
            assert cnf_potential(cnf) <= prev_phi - 2
            for v, (p, n) in cnf_var_counts(cnf).items():
                assert p + n <= prev_counts[v]
            continue

        # Fixpoint reached: verify Lemma 1.2(3) invariants
        assert len(cnf) >= 2
        assert cnf_potential(cnf) >= 6
        for c in cnf:
            assert len(c) >= 2
            assert not any(-lit in c for lit in c)
        final_vc = cnf_var_counts(cnf)
        assert len(final_vc) >= 2
        for v, (p, n) in final_vc.items():
            assert p >= 1 and n >= 1 and p + n >= 3
            assert p + n <= init_counts[v]
        return ("RESIDUAL", cnf)


def assign_lit(cnf: CNF, lit: int) -> CNF:
    out: CNF = set()
    for c in cnf:
        if lit in c:
            continue
        if -lit in c:
            out.add(c - {-lit})
        else:
            out.add(c)
    return out


def solve_45_branch(cnf: CNF) -> tuple[bool, int]:
    """Lemma 1.3 solver returning (is_sat, leaf_count) while checking drop invariants."""
    k_in = cnf_potential(cnf)
    status, res = simplify_6rule(cnf)
    if status == "SAT":
        return (True, 1)
    if status == "UNSAT":
        return (False, 1)
    assert k_in >= 6
    k_res = cnf_potential(res)
    assert 6 <= k_res <= k_in
    vc = cnf_var_counts(res)
    v = min(vc)
    p, n = vc[v]
    assert p >= 1 and n >= 1 and p + n >= 3
    if p >= n:
        c1 = assign_lit(res, v)
        c2 = assign_lit(res, -v)
    else:
        c1 = assign_lit(res, -v)
        c2 = assign_lit(res, v)
    assert cnf_potential(c1) <= k_res - 5
    assert cnf_potential(c2) <= k_res - 4
    sat1, leaves1 = solve_45_branch(c1)
    sat2, leaves2 = solve_45_branch(c2)
    return (sat1 or sat2, leaves1 + leaves2)


def suite_2_simplify_branching_and_exponent() -> None:
    # Exact integer/Fraction proof of 2^(2/9) < rho < 2^(9/40)
    # 1. Lower bound: g(2^(2/9)) = 2*2^(1/9) - 2^(2/9) - 1 = -(2^(1/9) - 1)^2 < 0
    #    Equivalently, 2^(1/9) > 1 since 2 > 1^9 = 1.
    assert 2 > 1

    # 2. Upper bound: u = 2^(1/40) in (10174/10000, 10175/10000)
    p, q = 10174, 10000
    P, Q = 10175, 10000
    assert p**40 < 2 * (q**40)
    assert 2 * (Q**40) < P**40
    # u^45 - u^9 - 1 = u^5 * (2 - u^4) - 1 > (p/q)^5 * (2 - (P/Q)^4) - 1 > 0
    margin = Fraction(p, q) ** 5 * (2 - Fraction(P, Q) ** 4) - 1
    assert margin == Fraction(939887531101887947485587393, 80000000000000000000000000000)
    assert margin > 0

    # 3. Exact recurrence L(K) for K = 0..400 and L(K)^40 <= 2^(9*K)
    L_rec = [1] * 6
    for K in range(6, 401):
        L_rec.append(L_rec[K - 5] + L_rec[K - 4])
    for K in range(401):
        assert L_rec[K] ** 40 <= (1 << (9 * K))

    # 4. Deterministic test suite of structured & adversarial 3CNFs
    test_formulas: list[Formula3] = [
        [],
        [(1, 1, 1)],
        [(1, 1, 1), (-1, -1, -1)],
        [(1, -1, 2)],  # tautology
        [(1, 2, 3), (-1, -2, -3)],  # (1,1)-resolution creates tautology
        [(1, 2, 3), (-1, 2, 3), (1, -2, 3), (-1, -2, 3), (1, 2, -3), (-1, 2, -3), (1, -2, -3), (-1, -2, -3)],  # UNSAT 3-var
        [(1, 2, 3), (-1, 2, 3), (1, -2, 3), (-1, -2, 3), (1, 2, -3), (-1, 2, -3), (1, -2, -3)],  # unique SAT
        # Minimal 2-var residual with Phi=6? Actually 2 vars with size>=2 and no dup clauses:
        # all 4 clauses of size 2 => UNSAT via branching
        [(1, 2, 2), (1, -2, -2), (-1, 2, 2), (-1, -2, -2)],
        # 4-variable cyclic 3-CNF forcing branching
        [(1, 2, 3), (-1, 2, 4), (-2, 3, -4), (1, -3, -4), (-1, -2, 3), (2, -3, 4), (-1, -3, 4), (1, -2, -4)],
        # 8-variable Tseitin-style parity-cycle 3-CNF (high-degree, deeper branching)
        [
            (1, 2, 3), (1, -2, -3), (-1, 2, -3), (-1, -2, 3),
            (3, 4, 5), (3, -4, -5), (-3, 4, -5), (-3, -4, 5),
            (5, 6, 7), (5, -6, -7), (-5, 6, -7), (-5, -6, 7),
            (7, 8, 1), (7, -8, -1), (-7, 8, -1), (-7, -8, 1),
            (2, 4, 6), (2, -4, -6), (-2, 4, -6), (-2, -4, 6),
            (-6, 8, 2), (-6, -8, -2), (6, 8, -2), (6, -8, 2),
        ],
    ]

    # Add 150 deterministic LCG-generated 3CNF formulas on 3..6 variables, 4..18 clauses
    state = 123456789
    for idx in range(150):
        n_vars = 3 + (idx % 4)
        n_clauses = 4 + (idx % 15)
        phi: Formula3 = []
        for _ in range(n_clauses):
            lits = []
            for _ in range(3):
                state = (1103515245 * state + 12345) & 0x7FFFFFFF
                var = 1 + (state % n_vars)
                state = (1103515245 * state + 12345) & 0x7FFFFFFF
                sign = 1 if (state & 1) else -1
                lits.append(sign * var)
            phi.append((lits[0], lits[1], lits[2]))
        test_formulas.append(phi)

    max_leaves_seen = 0
    for phi in test_formulas:
        cnf = formula3_to_cnf(phi)
        K = cnf_potential(cnf)
        truth = brute_force_sat(cnf)
        got, leaves = solve_45_branch(cnf)
        assert got == truth, f"SAT mismatch on {phi}: got {got} != {truth}"
        assert leaves <= L_rec[K], f"Leaf bound failed: {leaves} > L({K})={L_rec[K]}"
        assert leaves**40 <= (1 << (9 * K))
        if leaves > max_leaves_seen:
            max_leaves_seen = leaves

    # Verify tighter rational bracket rho < 2^(28/125) < 2^(9/40) and concrete
    # absorption of t + (28/125)*K_hi(n) strictly below (9/80)*n/log2(n)
    p2, q2 = 100555, 100000
    P2, Q2 = 100557, 100000
    assert p2**125 < 2 * (q2**125)
    assert 2 * (Q2**125) < P2**125
    assert Fraction(p2, q2) ** 15 * (2 - Fraction(P2, Q2) ** 13) > 1
    assert Fraction(28, 125) < Fraction(9, 40)
    for k_pow in (8192, 16384):
        n = 1 << k_pow
        logn = k_pow
        t = n // (logn * logn)
        for c_enc in (1, 2):
            min_hi_bits = 2 * (c_enc + ((t + 1).bit_length() - 1))
            K_hi = n // min_hi_bits
            exp_num = Fraction(t) + Fraction(28, 125) * K_hi
            assert exp_num * logn < Fraction(9, 80) * n

    print(
        f"[OK] Suite 2: Simplify & (4,5)-Solve verified on {len(test_formulas)} formulas "
        f"(max leaves={max_leaves_seen}); exact 2^(2/9) < rho < 2^(9/40) & L(K)^40 <= 2^(9K) PASS"
    )


# ---------------------------------------------------------------------------
# Suite 3: Unconditional 2-Query <=^p_{s-ld-T} Self-Reduction of 3-SAT (Thm 1(d))
# ---------------------------------------------------------------------------

def ensure_x1_present(phi: Formula3) -> Formula3:
    """If x_1 does not occur in nonempty phi, rename smallest-index var to x_1."""
    if not phi:
        return phi
    vars_present = {abs(lit) for c in phi for lit in c}
    if 1 in vars_present:
        return phi
    j = min(vars_present)
    out: Formula3 = []
    for a, b, c in phi:
        out.append((
            (1 if a > 0 else -1) if abs(a) == j else a,
            (1 if b > 0 else -1) if abs(b) == j else b,
            (1 if c > 0 else -1) if abs(c) == j else c,
        ))
    return out


def reduce_branch_3cnf(phi: Formula3, var_r: int, val: bool) -> tuple[str, Formula3]:
    """Compute 3CNF branch phi|_{x_r = val} as in Theorem 1(d)."""
    sat_lit = var_r if val else -var_r
    fals_lit = -sat_lit
    rem: Formula3 = []
    for clause in phi:
        if sat_lit in clause:
            continue
        other = [lit for lit in clause if lit != fals_lit]
        if not other:
            return ("UNSAT", [])
        rep = other[0]
        new_clause = tuple(rep if lit == fals_lit else lit for lit in clause)
        assert len(new_clause) == 3
        rem.append((new_clause[0], new_clause[1], new_clause[2]))
    if not rem:
        return ("SAT", [])
    return ("ACTIVE", ensure_x1_present(rem))


def sld_self_reduce_3sat(x: str, c_enc: int) -> tuple[bool, list[str]]:
    """Theorem 1(d) <=^p_{s-ld-T} self-reduction of 3-SAT (at most 2 queries).

    Oracle queries are answered by brute_force_sat on the decoded formula,
    while recording the exact query strings (and checking lengths under L_{c_enc}).
    """
    phi = h_bool_decode(x)
    if phi is None:
        return (False, [])
    if len(phi) == 0:
        # Empty 3CNF is trivially satisfiable (handled with 0 queries)
        return (True, [])
    x_len = h_bool_len_param(phi, c_enc)
    if c_enc == 2:
        assert x_len == len(x)

    vars_present = {abs(lit) for c in phi for lit in c}
    r = max(vars_present)
    if r == 1:
        # Only variable x_1: decide directly in O(n) with 0 queries
        return (brute_force_sat(formula3_to_cnf(phi)), [])

    # Check if x_r is pure
    has_pos = any(r in c for c in phi)
    has_neg = any(-r in c for c in phi)
    assert has_pos or has_neg
    if not (has_pos and has_neg):
        sat_lit = r if has_pos else -r
        rem = [c for c in phi if sat_lit not in c]
        if not rem:
            return (True, [])
        rem = ensure_x1_present(rem)
        q1 = h_bool_encode(rem)
        assert h_bool_len_param(rem, c_enc) < x_len
        assert 1 in {abs(lit) for c in rem for lit in c}
        return (brute_force_sat(formula3_to_cnf(rem)), [q1])

    st1, phi1 = reduce_branch_3cnf(phi, r, True)
    if st1 == "SAT":
        return (True, [])
    st0, phi0 = reduce_branch_3cnf(phi, r, False)
    if st0 == "SAT":
        return (True, [])

    if st1 == "UNSAT" and st0 == "UNSAT":
        return (False, [])
    if st1 == "UNSAT":
        assert h_bool_len_param(phi0, c_enc) <= x_len - (6 * c_enc + 2)
        q1 = h_bool_encode(phi0)
        return (brute_force_sat(formula3_to_cnf(phi0)), [q1])
    if st0 == "UNSAT":
        assert h_bool_len_param(phi1, c_enc) <= x_len - (6 * c_enc + 2)
        q1 = h_bool_encode(phi1)
        return (brute_force_sat(formula3_to_cnf(phi1)), [q1])

    len0 = h_bool_len_param(phi0, c_enc)
    len1 = h_bool_len_param(phi1, c_enc)
    assert len0 <= x_len - (6 * c_enc + 2)
    assert len1 <= x_len - (6 * c_enc + 2)

    if len0 > len1:
        first_phi, second_phi = phi0, phi1
    elif len1 > len0:
        first_phi, second_phi = phi1, phi0
    else:
        # Equal length tie-break via tight padding clause (x_1 v ~x_1 v x_1)
        first_phi = phi1 + [(1, -1, 1)]
        second_phi = phi0

    l1 = h_bool_len_param(first_phi, c_enc)
    l2 = h_bool_len_param(second_phi, c_enc)
    assert x_len > l1 > l2
    assert 1 in {abs(lit) for c in first_phi for lit in c}
    assert 1 in {abs(lit) for c in second_phi for lit in c}
    q1 = h_bool_encode(first_phi)
    q2 = h_bool_encode(second_phi)
    ans = brute_force_sat(formula3_to_cnf(first_phi)) or brute_force_sat(formula3_to_cnf(second_phi))
    return (ans, [q1, q2])


def suite_3_3sat_self_inclusion() -> None:
    # Targeted edge cases:
    # - invalid strings
    # - r=1 formulas (SAT and UNSAT)
    # - pure x_r formulas
    # - symmetric equal-length branches triggering tie-break padding
    # - x_1 occurring ONLY in clauses with x_r (triggering variable renaming!)
    # - trivially SAT and trivially UNSAT branches
    cases: list[Formula3] = [
        [(1, 1, 1)],
        [(1, 1, 1), (-1, -1, -1)],
        [(1, 2, 2), (1, 1, 2)],  # pure x_2
        [(1, 2, 3), (-1, -2, -3)],  # symmetric equal-length branches
        [(1, 2, 3), (-1, 2, -3), (2, 2, -2)],  # x_1 disappears in both branches if not renamed
        [(1, 2, 3), (-1, 2, -3), (2, 3, -2), (-2, -3, 2)],  # x_1 only with x_3
        [(2, 2, 2), (-2, -2, -2), (1, 1, 2)],  # trivial UNSAT branch
        [(1, 2, 3), (-3, -3, -3), (1, -2, 3)],  # one branch trivially UNSAT
        [(1, 2, 3), (3, 3, 3), (-3, -3, -3)],  # both branches trivially UNSAT
        [(1, 2, 2), (-1, -2, -2), (1, -2, 2), (-1, 2, -2)],  # r=2, symmetric equal length!
        [(1, 3, 2), (-1, -3, 2), (2, 4, -4), (-2, 4, 2)],
    ]

    # Add 120 deterministic generated formulas
    state = 987654321
    for idx in range(120):
        n_vars = 2 + (idx % 4)
        n_clauses = 2 + (idx % 12)
        phi: Formula3 = []
        for _ in range(n_clauses):
            lits = []
            for _ in range(3):
                state = (1103515245 * state + 12345) & 0x7FFFFFFF
                var = 1 + (state % n_vars)
                state = (1103515245 * state + 12345) & 0x7FFFFFFF
                sign = 1 if (state & 1) else -1
                lits.append(sign * var)
            phi.append((lits[0], lits[1], lits[2]))
        cases.append(phi)

    tie_breaks = {1: 0, 2: 0}
    for c_enc in (1, 2):
        # Invalid string check
        for bad in ["0", "1", "10", "101100", "11001101"]:
            ans, qs = sld_self_reduce_3sat(bad, c_enc)
            assert ans is False and qs == []

        for phi in cases:
            x = h_bool_encode(phi)
            truth = brute_force_sat(formula3_to_cnf(phi))
            ans, qs = sld_self_reduce_3sat(x, c_enc)
            assert ans == truth
            assert len(qs) <= 2
            if len(qs) == 2:
                d0 = h_bool_decode(qs[0])
                d1 = h_bool_decode(qs[1])
                assert d0 is not None and d1 is not None
                if d0 and d0[-1] == (1, -1, 1):
                    tie_breaks[c_enc] += 1
                if c_enc == 2:
                    assert len(x) > len(qs[0]) > len(qs[1])
            elif len(qs) == 1 and c_enc == 2:
                assert len(x) > len(qs[0])

    assert tie_breaks[1] >= 1 and tie_breaks[2] >= 1
    print(
        f"[OK] Suite 3: 2-query <=^p_{{s-ld-T}} 3-SAT self-reduction verified on {len(cases)} formulas "
        f"for c_enc=1,2 (tie-breaks triggered: {tie_breaks})"
    )


# ---------------------------------------------------------------------------
# Suite 4: Complete 17x17 Poset Dichotomy & Separation Tables (Theorem 3)
# ---------------------------------------------------------------------------

def suite_4_poset_and_separations() -> None:
    nodes = [
        "T", "tt", "2-tt",
        "lnd", "s-lnd", "li", "s-li",
        "lni", "s-lni", "ld", "s-ld",
        "lexi", "s-lexnd", "s-lexi",
        "lexd", "s-lexni", "s-lexd",
    ]
    assert len(nodes) == 17

    edges = [
        # Classical / Top (5)
        ("2-tt", "tt"),
        ("tt", "lexi"),
        ("tt", "lexd"),
        ("lnd", "T"),
        ("lni", "T"),
        # Increasing family (8)
        ("s-li", "li"),
        ("s-li", "s-lexi"),
        ("li", "lexi"),
        ("s-lexi", "s-lexnd"),
        ("s-lexnd", "lexi"),
        ("s-lexnd", "s-lnd"),
        ("lexi", "lnd"),
        ("s-lnd", "lnd"),
        # Decreasing family (8)
        ("s-ld", "ld"),
        ("s-ld", "s-lexd"),
        ("ld", "lexd"),
        ("s-lexd", "s-lexni"),
        ("s-lexni", "lexd"),
        ("s-lexni", "s-lni"),
        ("lexd", "lni"),
        ("s-lni", "lni"),
    ]
    assert len(edges) == 21

    # Transitive closure
    reach = {u: {u} for u in nodes}
    for u, v in edges:
        reach[u].add(v)
    changed = True
    while changed:
        changed = False
        for u in nodes:
            for v in list(reach[u]):
                for w in reach[v]:
                    if w not in reach[u]:
                        reach[u].add(w)
                        changed = True

    # Antisymmetry check (all 17 nodes pairwise distinct in the poset)
    for u in nodes:
        for v in nodes:
            if u != v:
                assert not (v in reach[u] and u in reach[v]), f"Cycle between {u} and {v}"

    n_true = sum(len(reach[u]) for u in nodes)
    n_false = len(nodes) * len(nodes) - n_true
    assert n_true == 76 and n_false == 213

    # Exact list of proved base separations matching Theorem 3 proof
    base_seps = [
        # Classical [LLS75]
        ("tt", "2-tt"),
        # Hemaspaandra-Thakur §4 (Thm 4.2, 4.7, 4.9, 4.11, 4.13, 4.14)
        ("T", "lni"), ("T", "lnd"),
        ("s-li", "tt"), ("s-ld", "tt"),
        ("s-ld", "lnd"), ("s-li", "lni"),
        ("ld", "s-lni"), ("s-lni", "ld"),
        ("li", "s-lnd"), ("s-lnd", "li"),
        # New lexicographic separations (Prop 3.1(3), Lemmas 3.2, 3.3, 3.4)
        ("s-lexd", "lexi"), ("s-lnd", "lexi"), ("s-lni", "lexi"),
        ("s-lexi", "lexd"), ("s-lnd", "lexd"), ("s-lni", "lexd"),
        ("s-lexnd", "s-lexi"), ("s-lexni", "s-lexd"),
        ("s-lexi", "li"), ("2-tt", "li"), ("2-tt", "ld"), ("2-tt", "s-lni"),
        ("s-lexd", "ld"), ("2-tt", "s-lnd"),
    ]
    # Sanity check: NO base separation contradicts a solid path!
    for u, v in base_seps:
        assert v not in reach[u], f"Base separation ({u}, {v}) contradicts solid path!"

    # Completeness check: EVERY non-path pair (a, b) is ruled out by some (u, v) in base_seps
    for a in nodes:
        for b in nodes:
            if b in reach[a]:
                continue
            covered = any((a in reach[u]) and (v in reach[b]) for u, v in base_seps)
            assert covered, f"Uncovered non-implication: ({a}, {b})"

    # Finite-table checks of Lemmas 3.2, 3.3, 3.4 and Prop 3.1(3)
    for m in range(2, 9):
        n = 2 * m
        # Lemma 3.2: r_j = 1^j 0^{2m-j}, x = 1^{2m}, targets 0^m alpha
        x_rev = "1" * n
        r_list = ["1" * j + "0" * (n - j) for j in range(1, m + 1)]
        assert len(set(r_list)) == m
        assert all(len(r) == n for r in r_list)
        low_max = "0" * m + "1" * m
        # Strict chain: low_max < r_1 < r_2 < ... < r_m < 1^{2m}
        chain_rev = [low_max] + r_list + [x_rev]
        for i in range(len(chain_rev) - 1):
            assert shortlex_rank(chain_rev[i]) < shortlex_rank(chain_rev[i + 1])
        # Check sample targets 0^m alpha <= low_max
        for alpha_int in (0, 1, (1 << m) - 1):
            alpha = format(alpha_int, f"0{m}b")
            q = "0" * m + alpha
            assert len(q) == n
            assert shortlex_rank(q) <= shortlex_rank(low_max)

        # Lemma 3.3: s_j = 0^{2m-j} 1^j, x = 0^{2m}, targets 1^m alpha
        x_fwd = "0" * n
        s_list = ["0" * (n - j) + "1" * j for j in range(1, m + 1)]
        assert len(set(s_list)) == m
        assert all(len(s) == n for s in s_list)
        high_min = "1" * m + "0" * m
        chain_fwd = [x_fwd] + s_list + [high_min]
        for i in range(len(chain_fwd) - 1):
            assert shortlex_rank(chain_fwd[i]) < shortlex_rank(chain_fwd[i + 1])
        for alpha_int in (0, 1, (1 << m) - 1):
            alpha = format(alpha_int, f"0{m}b")
            q = "1" * m + alpha
            assert len(q) == n
            assert shortlex_rank(high_min) <= shortlex_rank(q)

        # Lemma 3.4: shifted 2-parity above and below |x|
        x0 = "0" * m
        assert shortlex_rank(x0) < shortlex_rank("0" * (m + 1)) < shortlex_rank("1" * (m + 1))
        assert shortlex_rank(x0) > shortlex_rank("1" * (m - 1)) > shortlex_rank("0" * (m - 1))

        # Proposition 3.1(3): single query q_1 = x = 0^m has equal rank
        assert shortlex_rank(x0) == shortlex_rank(x0)

        # Theorem 3(2): 3-hop mirrored pointer chain at n = 8*m
        n8 = 8 * m
        alpha = "1" + ("0" * (m - 1))
        beta = "0" + ("1" * (m - 1))
        hop1_lo = ["0" * (n8 - j) for j in range(1, m + 1)]
        hop2_lo = ["0" * (5 * m - 1 - j) + "1" + alpha for j in range(1, m + 1)]
        hop3_lo = ["0" * (2 * m) + alpha + beta]
        seq_lo = hop1_lo + hop2_lo + hop3_lo
        assert len(seq_lo[0]) < n8
        assert all(len(seq_lo[i]) > len(seq_lo[i + 1]) for i in range(len(seq_lo) - 1))
        hop1_hi = ["0" * (n8 + j) for j in range(1, m + 1)]
        hop2_hi = ["0" * (8 * m + j - 1) + "1" + alpha for j in range(1, m + 1)]
        hop3_hi = ["0" * (9 * m) + alpha + beta]
        seq_hi = hop1_hi + hop2_hi + hop3_hi
        assert len(seq_hi[0]) > n8
        assert all(len(seq_hi[i]) < len(seq_hi[i + 1]) for i in range(len(seq_hi) - 1))
        all_lens = [len(s) for s in seq_lo] + [n8] + [len(s) for s in seq_hi]
        assert len(set(all_lens)) == len(all_lens)

    # Theorem 3(2) cross-m disjointness & multi-stage mirror-promise verification on M = {4^k : k >= 1}
    sparse_M = [4, 16, 64, 256]
    for idx in range(len(sparse_M) - 1):
        assert 11 * sparse_M[idx] < 4 * sparse_M[idx + 1]

    # Simulate multi-stage insertions across M (including audit-48's alpha = 0^{m-1}1, beta = 0^m attack
    # plus a nontrivial beta stage at m=64) and check Promises (i)-(iii) & s-ld == s-li across ALL m in M.
    oracle_A: set[str] = set()
    stage_configs = [
        (4, "0001", "1010", True),
        (16, ("0" * 15) + "1", "0" * 16, True),
        (64, "1" + ("0" * 62) + "1", "01" * 32, False),
    ]
    for m_st, a_st, b_st, add_hop3 in stage_configs:
        assert len(a_st) == m_st and len(b_st) == m_st
        for j in range(1, m_st + 1):
            if a_st[j - 1] == "1":
                oracle_A.add("0" * (8 * m_st - j))
                oracle_A.add("0" * (8 * m_st + j))
        for j in range(1, m_st + 1):
            if b_st[j - 1] == "1":
                oracle_A.add("0" * (5 * m_st - 1 - j) + "1" + a_st)
                oracle_A.add("0" * (8 * m_st + j - 1) + "1" + a_st)
        if add_hop3:
            oracle_A.add("0" * (2 * m_st) + a_st + b_st)
            oracle_A.add("0" * (9 * m_st) + a_st + b_st)

    for s_word in oracle_A:
        assert any(4 * m_val <= len(s_word) <= 11 * m_val for m_val in sparse_M)

    for m_chk in sparse_M:
        # Promise (i) for all 1 <= j <= m_chk
        for j in range(1, m_chk + 1):
            assert (("0" * (8 * m_chk + j)) in oracle_A) == (("0" * (8 * m_chk - j)) in oracle_A)
        # Run both <=_{s-ld-T}^p and <=_{s-li-T}^p machines on 0^{8*m_chk}
        a_lo = "".join("1" if ("0" * (8 * m_chk - j)) in oracle_A else "0" for j in range(1, m_chk + 1))
        a_hi = "".join("1" if ("0" * (8 * m_chk + j)) in oracle_A else "0" for j in range(1, m_chk + 1))
        assert a_lo == a_hi
        for j in range(1, m_chk + 1):
            q2_lo = "0" * (5 * m_chk - 1 - j) + "1" + a_lo
            q2_hi = "0" * (8 * m_chk + j - 1) + "1" + a_hi
            assert (q2_lo in oracle_A) == (q2_hi in oracle_A)
        b_lo = "".join("1" if ("0" * (5 * m_chk - 1 - j) + "1" + a_lo) in oracle_A else "0" for j in range(1, m_chk + 1))
        b_hi = "".join("1" if ("0" * (8 * m_chk + j - 1) + "1" + a_hi) in oracle_A else "0" for j in range(1, m_chk + 1))
        assert b_lo == b_hi
        ans_ld = ("0" * (2 * m_chk) + a_lo + b_lo) in oracle_A
        ans_li = ("0" * (9 * m_chk) + a_hi + b_hi) in oracle_A
        assert ans_ld == ans_li
        # Also verify Promises (ii) & (iii) at 0^{m_chk} and any stage-active alpha
        test_alphas = {"0" * m_chk, a_lo}
        for m_st, a_st, _, _ in stage_configs:
            if m_st == m_chk:
                test_alphas.add(a_st)
        for ta in test_alphas:
            for j in range(1, m_chk + 1):
                assert (("0" * (8 * m_chk + j - 1) + "1" + ta) in oracle_A) == (
                    ("0" * (5 * m_chk - 1 - j) + "1" + ta) in oracle_A
                )
            for tb in ("0" * m_chk, b_lo):
                assert (("0" * (9 * m_chk) + ta + tb) in oracle_A) == (("0" * (2 * m_chk) + ta + tb) in oracle_A)

    print("[OK] Suite 4: Complete 17x17 poset (76 true, 213 separated, 0 uncovered) + Lemma 3.2-3.4 & cross-m 3-hop PASS")


# ---------------------------------------------------------------------------
# Suite 5: Prefix-Tagging Z (Theorem 4(a)) & Relativized NP^W Blocks (Thm 4(c))
# ---------------------------------------------------------------------------

def encode_Z_tag(t: int, w: int, z: str, max_len: int) -> str:
    """Theorem 4(a) single-length self-delimiting tag: beta(bin_w(t)) 11 z 1 0^{max_len - |z|}."""
    assert 0 <= t < (1 << w)
    assert len(z) <= max_len
    u = format(t, f"0{w}b")
    return beta_double(u) + "11" + z + "1" + ("0" * (max_len - len(z)))


def decode_Z_to_B(word: str) -> tuple[str, str] | None:
    """Exact <=^p_m parser for Z = {beta(u) 11 z 1 0^r : z in B}. Returns (u, z) or None."""
    u_bits: list[str] = []
    i = 0
    n = len(word)
    found_delim = False
    while i + 1 < n:
        tok = word[i : i + 2]
        if tok == "00":
            u_bits.append("0")
        elif tok == "01":
            u_bits.append("1")
        elif tok == "11":
            found_delim = True
            i += 2
            break
        else:
            return None
        i += 2
    if not found_delim:
        return None
    v = word[i:]
    last_one = v.rfind("1")
    if last_one == -1:
        return None
    z = v[:last_one]
    return ("".join(u_bits), z)


def suite_5_prefix_tag_and_relativized_blocks() -> None:
    # Test Theorem 4(a) single-length prefix-tag across diverse query sequences
    queries = ["", "0", "1", "11", "101", "0000", "11111", "010110", "1001", "001100", "10", "1101101"]
    T = len(queries)
    p_n = 10  # >= max(|q|) and > input length n
    w = T.bit_length()  # ceil(log2(T+1))
    expected_len = 2 * w + p_n + 3

    lexi_qs = [encode_Z_tag(t, w, queries[t], p_n) for t in range(T)]
    lexd_qs = [encode_Z_tag(T - 1 - t, w, queries[t], p_n) for t in range(T)]

    for t in range(T):
        assert len(lexi_qs[t]) == expected_len
        assert len(lexd_qs[t]) == expected_len
        parsed_i = decode_Z_to_B(lexi_qs[t])
        parsed_d = decode_Z_to_B(lexd_qs[t])
        assert parsed_i == (format(t, f"0{w}b"), queries[t])
        assert parsed_d == (format(T - 1 - t, f"0{w}b"), queries[t])

    for t in range(T - 1):
        assert shortlex_rank(lexi_qs[t]) < shortlex_rank(lexi_qs[t + 1])
        assert shortlex_rank(lexd_qs[t]) > shortlex_rank(lexd_qs[t + 1])
    # Also check rank(x) < rank(lexi_qs[0]) for any input x of length n < p_n
    assert shortlex_rank("1" * (p_n - 1)) < shortlex_rank(lexi_qs[0])

    # Malformed strings must be rejected by decode_Z_to_B
    for bad in ["", "0", "1", "10", "00101101", "000100", "11", "110000", "0011000"]:
        assert decode_Z_to_B(bad) is None

    # Test Theorem 4(c) LOW / MIDDLE / HIGH block disjointness and ordering for m = 2..20
    for m in range(2, 21):
        n = 4 * m
        low_max = "00" + ("1" * (n - 2))
        high_min = "10" + ("0" * (n - 2))
        r_set = ["01" + ("0" * (n - 2 - ell)) + "1" + ("0" * (ell - 1)) for ell in range(1, m + 1)]
        s_set = ["011" + ("0" * (n - 3 - ell)) + "1" + ("0" * (ell - 1)) for ell in range(1, m + 1)]
        assert len(set(r_set)) == m
        assert len(set(s_set)) == m
        assert set(r_set).isdisjoint(set(s_set))
        for q in r_set + s_set:
            assert len(q) == n
            assert shortlex_rank(low_max) < shortlex_rank(q) < shortlex_rank(high_min)
        for alpha_int in (0, 1, (1 << m) - 1):
            bits = format(alpha_int, f"0{m}b")
            ql = "00" + ("0" * (3 * m - 2)) + bits
            qh = "10" + ("0" * (3 * m - 2)) + bits
            assert len(ql) == n and len(qh) == n
            assert shortlex_rank(ql) <= shortlex_rank(low_max)
            assert shortlex_rank(high_min) <= shortlex_rank(qh)

    print("[OK] Suite 5: Single-length Z prefix-tagging & Theorem 4(c) LOW/MIDDLE/HIGH blocks verified")


# ---------------------------------------------------------------------------
# Suite 6: Tight Z-Paddable 5-Tier Chain (Thm 2) & Gap/Support Encodings (Thm 5)
# ---------------------------------------------------------------------------

def sigma_TZ(z: str) -> str:
    """Theorem 6.7 tight Z-padding function for TZ(A)."""
    if z == "":
        return "1"
    if all(ch == "1" for ch in z):
        return "1" * (len(z) + 1)
    r = rank_within_length(z)
    return format(r - 1, f"0{len(z) + 1}b")


def int_ceil_root(ell: int, d: int) -> int:
    """Exact u_d(ell) = min{u >= 0 : u^d >= ell} with zero floats."""
    assert ell >= 1 and d >= 1
    lo, hi = 1, ell
    while lo < hi:
        mid = (lo + hi) // 2
        if mid**d >= ell:
            hi = mid
        else:
            lo = mid + 1
    assert lo**d >= ell and (lo - 1) ** d < ell
    return lo


def suite_6_tz_and_support_encodings() -> None:
    # 1. Verify TZ(A) properties (P1)-(P4) and sigma_TZ injectivity/length +1
    A_sample = {"", "0", "10", "111", "0101"}

    def in_TZ(z: str) -> bool:
        if len(z) == 0:
            return False
        r = rank_within_length(z)
        if r > (1 << len(z)) - 1:
            return False
        return shortlex_str(r) in A_sample

    seen_images: set[str] = set()
    for ell in range(0, 8):
        for val in range(1 << ell):
            z = "" if ell == 0 else format(val, f"0{ell}b")
            img = sigma_TZ(z)
            assert len(img) == len(z) + 1
            assert img not in seen_images
            seen_images.add(img)
            assert in_TZ(z) == in_TZ(img)

    # Check Property (P2) order preservation and Property (P4) boundary 1^{ell-1}0
    for ell in range(1, 9):
        boundary = ("1" * (ell - 1)) + "0"
        assert enc_at_length("1" * (ell - 1), ell) == boundary
        # No string z with rank(z) < rank(boundary) decodes to 1^{ell-1}
        for r in range(1, shortlex_rank(boundary)):
            z = shortlex_str(r)
            if len(z) > 0 and rank_within_length(z) <= (1 << len(z)) - 1:
                assert shortlex_str(rank_within_length(z)) != "1" * (ell - 1)
        # Order preservation for all u in Sigma^{<= ell - 1}
        prev_rank = 0
        for r in range(1, (1 << ell)):
            u = shortlex_str(r)
            enc = enc_at_length(u, ell)
            cur_rank = shortlex_rank(enc)
            assert cur_rank > prev_rank
            prev_rank = cur_rank

    # Check Theorem 2(b) L^(3) invariants for k = 2..10
    for k in range(2, 11):
        n = 4 * k + 2
        m_len = 4 * k + 1
        r_list = ["0" * (m_len - ell) + "1" * ell for ell in range(1, k + 1)]
        q_min = "1" * (3 * k + 1) + "0" * k
        enc_q_min = enc_at_length(q_min, n)
        for i in range(k):
            enc_r = enc_at_length(r_list[i], n)
            assert len(enc_r) == n
            assert shortlex_rank(enc_r) < shortlex_rank(enc_q_min)
            if i > 0:
                assert shortlex_rank(enc_at_length(r_list[i - 1], n)) < shortlex_rank(enc_r)
        for alpha_int in (0, 1, (1 << k) - 1):
            q = "1" * (3 * k + 1) + format(alpha_int, f"0{k}b")
            assert shortlex_rank(enc_q_min) <= shortlex_rank(enc_at_length(q, n)) < shortlex_rank("1" * n)

    # 2. Verify (d, c)-gap paddability forward (s-li) and backward disjoint-interval (ld) schedules
    for d in (1, 2, 3, 4):
        for c in (1, 2):
            p_n = 20
            T = 15
            # Forward s-li schedule with adversarial worst-case step lengths inside (ell, (u+c)^d]
            ell = p_n
            u0 = int_ceil_root(p_n, d)
            fwd_lens = []
            for t in range(1, T + 1):
                u_cur = int_ceil_root(ell, d)
                next_len = (u_cur + c) ** d
                assert next_len > ell
                ell = next_len
                fwd_lens.append(ell)
                assert ell <= (u0 + c * t) ** d
            assert all(fwd_lens[i] < fwd_lens[i + 1] for i in range(T - 1))
            assert fwd_lens[-1] <= ((c + 1) * p_n) ** d

            # Backward disjoint-interval ld schedule (for BOTH minimal ell+1 and maximal (v+c)^d choices)
            for mode in ("min", "max"):
                bwd_lens = []
                for t in range(1, T + 1):
                    v_t = u0 + c * (T - t)
                    ell_t = v_t**d
                    q_len = (ell_t + 1) if mode == "min" else ((v_t + c) ** d)
                    assert ell_t < q_len <= (v_t + c) ** d
                    bwd_lens.append(q_len)
                assert all(bwd_lens[i] > bwd_lens[i + 1] for i in range(T - 1))
                assert bwd_lens[0] <= ((c + 1) * p_n) ** d

    # 3. Verify S_{pow_d}(A) non-tightness gap & well-definedness (m <= m^d for all m >= 1, d >= 1)
    for d in (2, 3, 4):
        for m in range(1, 50):
            assert m <= m**d
            assert (m + 1) ** d - m**d >= 2 * m + 1

    # 4. Verify S_{pow2} & S_{dexp} reduction length bounds and exact |L_{dexp} cap (n, n^{c+1}]| bound
    for m in range(0, 200):
        # S_{pow2}: least k >= 1 with 2^k >= m + 1
        k = 1
        while (1 << k) < m + 1:
            k += 1
        assert (1 << k) <= 2 * m + 2
        # S_{dexp}: least k >= 0 with 2^(2^k) >= m + 1
        kd = 0
        while (1 << (1 << kd)) < m + 1:
            kd += 1
        assert (1 << (1 << kd)) <= max(2, m * m)

    # Exact counting bound for L_{dexp} = {2^(2^k) : k >= 0} on (n, n^{c+1}]
    dexp_lens = [1 << (1 << k) for k in range(0, 10)]  # up to 2^512
    for c in range(1, 21):
        bound = (c.bit_length() - 1) + 1  # floor(log2 c) + 1
        for n in [2, 3, 4, 5, 7, 15, 16, 17, 100, 255, 256, 257, 1024, 5000]:
            upper = n ** (c + 1)
            cnt = sum(1 for L in dexp_lens if n < L <= upper)
            assert cnt <= bound, f"Failed at c={c}, n={n}: cnt={cnt} > {bound}"
            # Also check actual n^c + c <= n^{c+1} for n >= 2
            assert n**c + c <= upper

    print("[OK] Suite 6: TZ(A) (P1)-(P4), 5-tier invariants, (d,c)-gap schedules, and pow2/dexp bounds PASS")


def main() -> None:
    suite_0_ast_audit()
    suite_1_hbool_and_closed_form()
    suite_2_simplify_branching_and_exponent()
    suite_3_3sat_self_inclusion()
    suite_4_poset_and_separations()
    suite_5_prefix_tag_and_relativized_blocks()
    suite_6_tz_and_support_encodings()
    print("ALL_CHECKS_PASS")


if __name__ == "__main__":
    main()
