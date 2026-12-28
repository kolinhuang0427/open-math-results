"""Exact zero-float verification suite for PROOF.md (stochastic-blind-policy is ER-complete).

Uses only stdlib exact integer/Fraction arithmetic and exact Q(sqrt(2)) field arithmetic.
"""

import ast
import fractions
import pathlib
import random

Fraction = fractions.Fraction


def fdiv(a, b):
    """Exact Fraction division a / b without ast.Div."""
    assert b != 0
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


class QSqrt2:
    """Exact field element a + b * sqrt(2) with a, b in Fraction."""

    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a = a if isinstance(a, Fraction) else Fraction(a)
        self.b = b if isinstance(b, Fraction) else Fraction(b)

    def __add__(self, o):
        o = o if isinstance(o, QSqrt2) else QSqrt2(o)
        return QSqrt2(self.a + o.a, self.b + o.b)

    def __sub__(self, o):
        o = o if isinstance(o, QSqrt2) else QSqrt2(o)
        return QSqrt2(self.a - o.a, self.b - o.b)

    def __neg__(self):
        return QSqrt2(-self.a, -self.b)

    def __mul__(self, o):
        o = o if isinstance(o, QSqrt2) else QSqrt2(o)
        return QSqrt2(self.a * o.a + 2 * self.b * o.b, self.a * o.b + self.b * o.a)

    def inv(self):
        den = self.a * self.a - 2 * self.b * self.b
        assert den != 0
        return QSqrt2(fdiv(self.a, den), fdiv(-self.b, den))

    def is_zero(self):
        return self.a == 0 and self.b == 0

    def __eq__(self, o):
        o = o if isinstance(o, QSqrt2) else QSqrt2(o)
        return self.a == o.a and self.b == o.b

    def is_nonneg(self):
        # Exact sign of a + b*sqrt(2) without floats!
        if self.a >= 0 and self.b >= 0:
            return True
        if self.a <= 0 and self.b <= 0:
            return False
        lhs = self.a * self.a
        rhs = 2 * self.b * self.b
        if self.a > 0:
            return lhs >= rhs
        return rhs >= lhs

    def is_pos(self):
        return self.is_nonneg() and not self.is_zero()


def expand_sq(terms):
    """Expand (sum coeff * tuple_of_var_indices)^2 into dict {sorted_tuple: int_coeff}."""
    out = {}
    for c1, v1 in terms:
        for c2, v2 in terms:
            key = tuple(sorted(v1 + v2))
            out[key] = out.get(key, 0) + c1 * c2
    return {k: v for k, v in out.items() if v != 0}


def build_mdp_from_etrinv(N, eq_one, eq_add, eq_inv):
    """Construct the exact MDP from PROOF.md for an ETR-INV instance (1-indexed vars 1..N).

    Actions:
      0..N-1       : pi_1..pi_N
      N..2N-1      : pi_1^lo..pi_N^lo
      2N..3N-1     : pi_1^hi..pi_N^hi
      3N           : pi_0
    """
    assert N >= 1
    k = 3 * N + 1
    poly = {}

    def add_sq(terms):
        for key, coef in expand_sq(terms).items():
            poly[key] = poly.get(key, 0) + coef

    for i in eq_one:
        add_sq([(8 * N, (i - 1,)), (-1, ())])
    for i, j, kk in eq_add:
        add_sq([(1, (i - 1,)), (1, (j - 1,)), (-1, (kk - 1,))])
    for i, j in eq_inv:
        add_sq([(64 * N * N, (i - 1, j - 1)), (-1, ())])
    for i in range(1, N + 1):
        add_sq([(16 * N, (i - 1,)), (-16 * N, (N + i - 1,)), (-1, ())])
        add_sq([(4 * N, (i - 1,)), (4 * N, (2 * N + i - 1,)), (-1, ())])

    C0 = poly.get((), 0)
    gadgets = [(coef, key) for key, coef in sorted(poly.items()) if key != () and coef != 0]
    G = len(gadgets)
    assert G >= 1

    # States: 0 = sink; for each gadget g, chain of dg+1 states.
    sink = 0
    next_id = 1
    mu = {}
    trans = {}  # (s, a) -> s_next (deterministic)
    raw_cost = {sink: 0}
    entry_states = []
    for a in range(k):
        trans[(sink, a)] = sink

    for g_idx, (coef, key) in enumerate(gadgets):
        dg = len(key)
        assert 1 <= dg <= 4
        chain = list(range(next_id, next_id + dg + 1))
        next_id += dg + 1
        entry_states.append(chain[0])
        mu[chain[0]] = Fraction(1, G)
        for s in chain:
            raw_cost[s] = 0
        for l in range(dg):
            s = chain[l]
            req_a = key[l]
            for a in range(k):
                trans[(s, a)] = chain[l + 1] if a == req_a else sink
        last_s = chain[dg]
        for a in range(k):
            trans[(last_s, a)] = sink
        pow2 = 1
        for _ in range(dg + 1):
            pow2 *= 2
        raw_cost[last_s] = pow2 * G * coef

    n = next_id
    # Non-negative shift M:
    neg_max = 0
    for s in range(n):
        if -raw_cost[s] > neg_max:
            neg_max = -raw_cost[s]
    M = C0 + neg_max
    cost = [raw_cost[s] + M for s in range(n)]
    r_thr = M - C0
    assert r_thr >= 0 and all(c >= 0 for c in cost)
    assert sum(mu.values()) == 1
    assert n <= 1 + 5 * G
    return {"n": n, "k": k, "gamma": Fraction(1, 2), "mu": mu, "trans": trans, "cost": cost, "r": Fraction(r_thr), "poly": poly}


def solve_bellman_generic(mdp, pi, zero, one, div_fn, is_zero_fn):
    """Exact Gaussian elimination on (I - gamma * M_pi) x = (1 - gamma) * mu over Fraction or QSqrt2."""
    n = mdp["n"]
    k = mdp["k"]
    gam = mdp["gamma"]
    one_m_g = Fraction(1) - gam
    is_q2 = isinstance(one, QSqrt2)
    cast = (lambda fr: QSqrt2(fr)) if is_q2 else (lambda fr: fr)
    gam_c = cast(gam)
    omg_c = cast(one_m_g)

    # Build augmented matrix A | b:
    A = [[one if i == j else zero for j in range(n)] for i in range(n)]
    b = [omg_c * cast(mdp["mu"].get(i, Fraction(0))) for i in range(n)]
    trans = mdp["trans"]
    for s in range(n):
        for a in range(k):
            sb = trans[(s, a)]
            A[sb][s] = A[sb][s] - gam_c * pi[a]

    # Gaussian elimination with pivoting:
    for col in range(n):
        piv = None
        for row in range(col, n):
            if not is_zero_fn(A[row][col]):
                piv = row
                break
        assert piv is not None, "Singular I - gamma M_pi"
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            b[col], b[piv] = b[piv], b[col]
        pv = A[col][col]
        for j in range(col, n):
            A[col][j] = div_fn(A[col][j], pv)
        b[col] = div_fn(b[col], pv)
        for row in range(n):
            if row == col or is_zero_fn(A[row][col]):
                continue
            fac = A[row][col]
            for j in range(col, n):
                A[row][j] = A[row][j] - fac * A[col][j]
            b[row] = b[row] - fac * b[col]

    # Check sum(x) == 1 and J(pi) = sum x_s * c_s:
    sx = zero
    J = zero
    for s in range(n):
        sx = sx + b[s]
        J = J + b[s] * cast(Fraction(mdp["cost"][s]))
    assert sx == one, f"Occupancy sum != 1: {sx}"
    return b, J


def eval_poly(poly, pi, zero, one):
    res = zero
    for key, coef in poly.items():
        term = (QSqrt2(coef) if isinstance(one, QSqrt2) else Fraction(coef))
        for idx in key:
            term = term * pi[idx]
        res = res + term
    return res


def make_pi_from_v(N, vs, one):
    """Map v in [1/2, 2]^N to simplex policy pi in Delta_{3N+1}."""
    is_q2 = isinstance(one, QSqrt2)
    cast = (lambda fr: QSqrt2(fr)) if is_q2 else (lambda fr: fr)
    s8N = cast(Fraction(1, 8 * N))
    lo_c = cast(Fraction(1, 16 * N))
    hi_c = cast(Fraction(1, 4 * N))
    pis = [v * s8N for v in vs]
    plos = [p - lo_c for p in pis]
    phis = [hi_c - p for p in pis]
    used = cast(Fraction(0))
    for arr in (pis, plos, phis):
        for val in arr:
            used = used + val
    p0 = one - used
    return pis + plos + phis + [p0]


def suite1_rational_yes():
    # v1 = 1, v1 + v1 = v3 (v3=2), v2 * v3 = 1 (v2=1/2) — hits BOTH endpoints 1/2 and 2!
    mdp = build_mdp_from_etrinv(3, [1], [(1, 1, 3)], [(2, 3)])
    vs = [Fraction(1), Fraction(1, 2), Fraction(2)]
    pi = make_pi_from_v(3, vs, Fraction(1))
    assert all(p >= 0 for p in pi) and sum(pi) == 1
    x, J = solve_bellman_generic(mdp, pi, Fraction(0), Fraction(1), fdiv, lambda z: z == 0)
    assert all(xs >= 0 for xs in x)
    assert J == mdp["r"], f"Expected J==r, got {J} vs {mdp['r']}"
    # Perturb v2 slightly: J > r strictly!
    pi_bad = make_pi_from_v(3, [Fraction(1), Fraction(51, 100), Fraction(2)], Fraction(1))
    _, J_bad = solve_bellman_generic(mdp, pi_bad, Fraction(0), Fraction(1), fdiv, lambda z: z == 0)
    assert J_bad > mdp["r"]
    print(f"PASS Suite 1: Rational boundary YES-instance (n={mdp['n']}, k={mdp['k']}, J==r, perturbed J>r)")


def suite2_irrational_sqrt2_yes():
    # v1 = v2 + v2, v1 * v2 = 1 => v1 = sqrt(2), v2 = sqrt(2)/2 (BOTH in [1/2, 2]!).
    mdp = build_mdp_from_etrinv(2, [], [(2, 2, 1)], [(1, 2)])
    zero = QSqrt2(0)
    one = QSqrt2(1)
    v1 = QSqrt2(0, 1)
    v2 = QSqrt2(0, Fraction(1, 2))
    assert (v1 - QSqrt2(Fraction(1, 2))).is_nonneg() and (QSqrt2(2) - v1).is_nonneg()
    assert (v2 - QSqrt2(Fraction(1, 2))).is_nonneg() and (QSqrt2(2) - v2).is_nonneg()
    pi = make_pi_from_v(2, [v1, v2], one)
    assert all(p.is_nonneg() for p in pi)
    assert sum(pi, zero) == one
    x, J = solve_bellman_generic(mdp, pi, zero, one, lambda a, b: a * b.inv(), lambda z: z.is_zero())
    assert all(xs.is_nonneg() for xs in x)
    assert J == QSqrt2(mdp["r"]), f"Irrational witness mismatch: J!=r"
    # Verify NO rational (v1, v2) with v1 = 2*v2 and denominator <= 40 achieves J <= r:
    for q in range(1, 41):
        for p in range(1, 2 * q + 1):
            rv2 = fdiv(Fraction(p), Fraction(q))
            if rv2 < Fraction(1, 2) or rv2 > Fraction(1):
                continue
            rv1 = 2 * rv2
            rpi = make_pi_from_v(2, [rv1, rv2], Fraction(1))
            val = eval_poly(mdp["poly"], rpi, Fraction(0), Fraction(1))
            assert val > 0
    print(f"PASS Suite 2: Exact Q(sqrt(2)) YES-instance (n={mdp['n']}, k={mdp['k']}, Bellman solved in Q(sqrt(2)), J==r; rational grid > r)")


def suite3_repeated_unsat_outofbox():
    # (a) Self-inverse v1*v1 = 1 (repeated index i=j), v1+v1 = v2:
    mdp_a = build_mdp_from_etrinv(2, [], [(1, 1, 2)], [(1, 1)])
    pi_a = make_pi_from_v(2, [Fraction(1), Fraction(2)], Fraction(1))
    _, Ja = solve_bellman_generic(mdp_a, pi_a, Fraction(0), Fraction(1), fdiv, lambda z: z == 0)
    assert Ja == mdp_a["r"]

    # (b) Contradictory UNSAT: v1=1, v2=1, v1+v2=v1 (no real solution anywhere):
    mdp_b = build_mdp_from_etrinv(2, [1, 2], [(1, 2, 1)], [])
    rng = random.Random(11073090)
    for _ in range(20):
        raw = [rng.randrange(1, 10) for _ in range(mdp_b["k"])]
        tot = Fraction(sum(raw))
        pi = [fdiv(Fraction(r), tot) for r in raw]
        _, Jb = solve_bellman_generic(mdp_b, pi, Fraction(0), Fraction(1), fdiv, lambda z: z == 0)
        assert Jb > mdp_b["r"]

    # (c) Out-of-box UNSAT: v1+v1=v2, v2+v1=v3, v3*v3=1 => unique positive root v1=1/3 < 1/2!
    mdp_c = build_mdp_from_etrinv(3, [], [(1, 1, 2), (2, 1, 3)], [(3, 3)])
    # Plug in v1=1/3, v2=2/3, v3=1 (with pi_1^lo clamped to 0 since pi_1^lo >= 0 is required):
    pi_1 = Fraction(1, 3 * 8 * 3)
    pi_2 = Fraction(2, 3 * 8 * 3)
    pi_3 = Fraction(1, 8 * 3)
    pi_1_lo = Fraction(0)
    pi_2_lo = pi_2 - Fraction(1, 16 * 3)
    pi_3_lo = pi_3 - Fraction(1, 16 * 3)
    pi_1_hi = Fraction(1, 4 * 3) - pi_1
    pi_2_hi = Fraction(1, 4 * 3) - pi_2
    pi_3_hi = Fraction(1, 4 * 3) - pi_3
    rest = pi_1 + pi_2 + pi_3 + pi_1_lo + pi_2_lo + pi_3_lo + pi_1_hi + pi_2_hi + pi_3_hi
    pi_c = [pi_1, pi_2, pi_3, pi_1_lo, pi_2_lo, pi_3_lo, pi_1_hi, pi_2_hi, pi_3_hi, Fraction(1) - rest]
    assert all(p >= 0 for p in pi_c) and sum(pi_c) == 1
    _, Jc = solve_bellman_generic(mdp_c, pi_c, Fraction(0), Fraction(1), fdiv, lambda z: z == 0)
    assert Jc > mdp_c["r"], "Out-of-box v1=1/3 must violate J <= r!"
    print("PASS Suite 3: Self-inv repeated-index, contradictory UNSAT, and out-of-box v1=1/3 blocked")


def suite4_exact_identity_random():
    mdp = build_mdp_from_etrinv(2, [1], [(1, 2, 1)], [(1, 2)])
    rng = random.Random(2382563)
    for _ in range(25):
        raw = [rng.randrange(0, 8) for _ in range(mdp["k"])]
        if sum(raw) == 0:
            raw[0] = 1
        tot = Fraction(sum(raw))
        pi = [fdiv(Fraction(r), tot) for r in raw]
        x, J = solve_bellman_generic(mdp, pi, Fraction(0), Fraction(1), fdiv, lambda z: z == 0)
        assert all(xs >= 0 for xs in x)
        P_val = eval_poly(mdp["poly"], pi, Fraction(0), Fraction(1))
        assert J - mdp["r"] == P_val and P_val >= 0
    print("PASS Suite 4: Exact identity J(pi) - r == P(pi) >= 0 on 25 random simplex policies")


def suite5_ast_audit():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("f" + "loat", "com" + "plex"):
            bad.append(("bad_const", node.lineno))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow, ast.Mod)):
            bad.append(("bad_op", node.lineno, type(node.op).__name__))
        elif isinstance(node, ast.Name) and node.id in ("f" + "loat", "com" + "plex"):
            bad.append(("bad_name", node.lineno))
    assert not bad, f"AST_BAD: {bad}"
    print("PASS Suite 5: AST_BAD: []")


def main():
    suite1_rational_yes()
    suite2_irrational_sqrt2_yes()
    suite3_repeated_unsat_outofbox()
    suite4_exact_identity_random()
    suite5_ast_audit()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
