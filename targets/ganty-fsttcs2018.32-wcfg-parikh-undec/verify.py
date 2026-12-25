"""Exact zero-float verifier for ganty-fsttcs2018.32-wcfg-parikh-undec.

Verifies:
1. All commutative semiring axioms and non-idempotence for the concrete
   quotient semiring A = N[e_0, e_1, ...] / I_{U_toy}, where U_toy is a
   concrete deterministic halting-time function with both halting and
   non-halting inputs (including T=0, T=1, T=5, T=6, and non-halting).
2. Monomial ideal closure (Lemma 1) and power formula for w_x^m.
3. Exact semiring homomorphism axioms for phi_x : A -> N on non-halting x
   (Lemma 3).
4. Catalan recurrence, quadratic identity z F^2 - F + z = 0 mod z^14, and
   non-rationality degree check (Lemma 4).
5. Unit-rule-safe Cramer's rule identity D(z) g(z) = P(z) with D(0) = 1
   on a concrete cycle-free regular unary WCFG with unit rules (Lemma 5).
6. Exact parse-tree enumeration for G_cat up to word length 13 and exact
   agreement with the constructed right-regular witness WCFG (G_l, W_l)
   for every halting input.

Pure integer/tuple/dict Python; zero floats, zero division.
"""

from functools import lru_cache


# Concrete deterministic halting predicate Halt_le(x, t) for t >= 1:
#   x = 0: halts at step 0  (so Halt_le(0, t) for all t >= 1)
#   x = 1: halts at step 1  (so Halt_le(1, t) for all t >= 1)
#   x = 2: halts at step 5  (so Halt_le(2, t) iff t >= 5)
#   x = 3: halts at step 6  (so Halt_le(3, t) iff t >= 6)
#   x >= 4: never halts
HALT_TIME = {0: 0, 1: 1, 2: 5, 3: 6}


def halt_le(x, t):
    assert isinstance(x, int) and x >= 0
    assert isinstance(t, int) and t >= 1
    if x in HALT_TIME:
        return HALT_TIME[x] <= t
    return False


def is_surviving(alpha):
    """alpha is a canonical sorted tuple of (x, m) pairs with m >= 1."""
    for i, (x, m) in enumerate(alpha):
        assert m >= 1
        if i > 0:
            assert alpha[i - 1][0] < x
        if halt_le(x, m):
            return False
    return True


def add_multi(alpha, beta):
    d = dict(alpha)
    for x, m in beta:
        d[x] = d.get(x, 0) + m
    return tuple(sorted(d.items()))


# Canonical representation of elements of A:
#   tuple of (alpha, coeff) sorted by alpha, with alpha surviving and coeff >= 1.
def canon_A(d):
    items = []
    for alpha, c in d.items():
        if c > 0:
            assert is_surviving(alpha)
            items.append((alpha, c))
    items.sort()
    return tuple(items)


ZERO_A = ()
ONE_A = (((), 1),)


def add_A(f, g):
    d = dict(f)
    for alpha, c in g:
        d[alpha] = d.get(alpha, 0) + c
    return canon_A(d)


def mul_A(f, g):
    d = {}
    for alpha, c1 in f:
        for beta, c2 in g:
            gamma = add_multi(alpha, beta)
            if is_surviving(gamma):
                d[gamma] = d.get(gamma, 0) + c1 * c2
    return canon_A(d)


def scale_A(n, f):
    assert isinstance(n, int) and n >= 0
    if n == 0:
        return ZERO_A
    return canon_A({alpha: n * c for alpha, c in f})


def pow_A(f, m):
    assert isinstance(m, int) and m >= 0
    res = ONE_A
    for _ in range(m):
        res = mul_A(res, f)
    return res


def mono_A(alpha, c=1):
    if c == 0 or not is_surviving(alpha):
        return ZERO_A
    return ((alpha, c),)


def weight_x(x):
    if halt_le(x, 1):
        return ZERO_A
    return mono_A(((x, 1),), 1)


def phi_x(x, f):
    """Evaluation homomorphism phi_x : A -> N for non-halting x."""
    assert x not in HALT_TIME
    total = 0
    for alpha, c in f:
        if alpha == ():
            total += c
        elif len(alpha) == 1 and alpha[0][0] == x:
            total += c
    return total


def test_semiring_axioms():
    # Build diverse sample elements including 0, 1, halted, halting, non-halting, sums, products.
    w0, w1, w2, w3, w4, w5 = [weight_x(x) for x in range(6)]
    assert w0 == ZERO_A and w1 == ZERO_A
    assert w2 != ZERO_A and w3 != ZERO_A and w4 != ZERO_A and w5 != ZERO_A

    # Non-idempotence: 1 + 1 != 1.
    assert add_A(ONE_A, ONE_A) != ONE_A

    # Lemma 1(2): monomial ideal closure.
    sample_alphas = [
        (), ((2, 1),), ((2, 4),), ((2, 5),), ((3, 3),), ((3, 6),),
        ((4, 2),), ((5, 3),), ((2, 2), (4, 1)), ((2, 3), (3, 3)),
    ]
    for a in sample_alphas:
        for b in sample_alphas:
            if is_surviving(add_multi(a, b)):
                assert is_surviving(a) and is_surviving(b)
            if not is_surviving(a) or not is_surviving(b):
                assert not is_surviving(add_multi(a, b))

    # Power formula for w_x^m.
    for x in range(6):
        wx = weight_x(x)
        for m in range(1, 10):
            got = pow_A(wx, m)
            if halt_le(x, m):
                assert got == ZERO_A
            else:
                assert got == (( ((x, m),), 1 ),)

    # Full axiom check over sample elements.
    elems = [
        ZERO_A,
        ONE_A,
        w2,
        w3,
        w4,
        w5,
        add_A(ONE_A, w2),
        add_A(w2, w4),
        add_A(pow_A(w2, 3), mul_A(w4, w5)),
        add_A(scale_A(2, pow_A(w2, 2)), scale_A(3, pow_A(w3, 4))),
        add_A(pow_A(w3, 5), mul_A(pow_A(w2, 4), w4)),
    ]
    for a in elems:
        assert add_A(a, ZERO_A) == a and add_A(ZERO_A, a) == a
        assert mul_A(a, ONE_A) == a and mul_A(ONE_A, a) == a
        assert mul_A(a, ZERO_A) == ZERO_A and mul_A(ZERO_A, a) == ZERO_A
        for b in elems:
            assert add_A(a, b) == add_A(b, a)
            assert mul_A(a, b) == mul_A(b, a)
    # Associativity and distributivity on subset.
    sub = [ZERO_A, ONE_A, w2, w4, add_A(w2, pow_A(w3, 3)), add_A(pow_A(w2, 3), mul_A(w4, w5))]
    for a in sub:
        for b in sub:
            for c in sub:
                assert add_A(add_A(a, b), c) == add_A(a, add_A(b, c))
                assert mul_A(mul_A(a, b), c) == mul_A(a, mul_A(b, c))
                assert mul_A(a, add_A(b, c)) == add_A(mul_A(a, b), mul_A(a, c))
                assert mul_A(add_A(a, b), c) == add_A(mul_A(a, c), mul_A(b, c))

    # Lemma 3: phi_x is a semiring homomorphism for non-halting x = 4, 5.
    for x in (4, 5):
        assert phi_x(x, ZERO_A) == 0
        assert phi_x(x, ONE_A) == 1
        assert phi_x(x, weight_x(x)) == 1
        for a in elems:
            for b in elems:
                assert phi_x(x, add_A(a, b)) == phi_x(x, a) + phi_x(x, b)
                assert phi_x(x, mul_A(a, b)) == phi_x(x, a) * phi_x(x, b)


def catalan_seq(num_terms):
    C = [1]
    for n in range(1, num_terms):
        C.append(sum(C[i] * C[n - 1 - i] for i in range(n)))
    return C


def poly_mul_trunc(p, q, deg_bound):
    out = [0] * (deg_bound + 1)
    for i, a in enumerate(p):
        if i > deg_bound:
            break
        for j, b in enumerate(q):
            if i + j > deg_bound:
                break
            out[i + j] += a * b
    return out


def test_catalan_and_parse_trees():
    C = catalan_seq(7)
    assert C == [1, 1, 2, 5, 14, 42, 132]

    # Formal series F(z) = sum_{n=0}^6 C_n z^{2n+1} mod z^14.
    deg_bound = 13
    F = [0] * (deg_bound + 1)
    for n, cn in enumerate(C):
        F[2 * n + 1] = cn
    F2 = poly_mul_trunc(F, F, deg_bound)
    zF2 = [0] + F2[:deg_bound]
    z_poly = [0, 1] + [0] * (deg_bound - 1)
    lhs = [zF2[k] - F[k] + z_poly[k] for k in range(deg_bound + 1)]
    assert lhs == [0] * (deg_bound + 1)

    # Check degree inequality in Lemma 4(2) for d = 1..50.
    for d in range(1, 51):
        assert 2 * d + 1 > max(d, 1)

    # Exact parse-tree enumeration for G_cat: X -> aXX | a.
    @lru_cache(maxsize=None)
    def trees_of_len(m):
        if m == 1:
            return [("pi2",)]
        if m % 2 == 0 or m <= 0:
            return []
        res = []
        for m1 in range(1, m - 1):
            m2 = m - 1 - m1
            for t1 in trees_of_len(m1):
                for t2 in trees_of_len(m2):
                    res.append(("pi1", t1, t2))
        return res

    def tree_weight(tree, w):
        if tree[0] == "pi2":
            return w
        return mul_A(w, mul_A(tree_weight(tree[1], w), tree_weight(tree[2], w)))

    def eval_G_cat(x, m):
        w = weight_x(x)
        acc = ZERO_A
        for tr in trees_of_len(m):
            acc = add_A(acc, tree_weight(tr, w))
        return acc

    # Check parse-tree counts & weights for halting (0, 1, 2, 3) and non-halting (4).
    for m in range(0, 14, 2):
        assert len(trees_of_len(m)) == 0
    for n, cn in enumerate(C):
        assert len(trees_of_len(2 * n + 1)) == cn

    for x in (0, 1, 2, 3, 4):
        wx = weight_x(x)
        for m in range(14):
            got = eval_G_cat(x, m)
            if m % 2 == 0:
                assert got == ZERO_A
            else:
                n = sum(1 for k in range(1, m, 2))
                assert 2 * n + 1 == m
                expected = scale_A(C[n], pow_A(wx, m))
                assert got == expected

    # For halting x in (0, 1, 2, 3): construct exact right-regular WCFG (G_l, W_l) and verify.
    for x in (0, 1, 2, 3):
        T = HALT_TIME[x]
        wx = weight_x(x)
        if T <= 1:
            reg_rules = [(1, ZERO_A)]
        else:
            reg_rules = [(2 * n + 1, scale_A(C[n], pow_A(wx, 2 * n + 1))) for n in range(T) if 2 * n + 1 < T]
            assert len(reg_rules) >= 1
        for length, wt in reg_rules:
            assert length >= 1  # right-regular: rhs in Sigma^+
        for m in range(14):
            reg_val = ZERO_A
            for length, wt in reg_rules:
                if length == m:
                    reg_val = add_A(reg_val, wt)
            assert reg_val == eval_G_cat(x, m)

    # For non-halting x = 4: phi_4 recovers the exact Catalan series F(z) mod z^14.
    got_F = [phi_x(4, eval_G_cat(4, m)) for m in range(14)]
    assert got_F == F


def test_cramer_unit_rules():
    """Verify Lemma 5 on a concrete 2-variable cycle-free regular WCFG with unit rule:
       X1 -> X2 (wt 2) | a X1 (wt 1) | a (wt 3)
       X2 -> a^2 X2 (wt 1) | a (wt 5)
    Here Q(z) = [[z, 2], [0, z^2]], I - Q(z) = [[1 - z, -2], [0, 1 - z^2]],
    D(z) = (1 - z)(1 - z^2) = 1 - z - z^2 + z^3 (D(0) = 1),
    adj(I - Q(z)) = [[1 - z^2, 2], [0, 1 - z]], p(z) = [3z, 5z],
    P(z) = (1 - z^2)(3z) + 2(5z) = 13z - 3z^3."""
    deg_bound = 10
    # Compute g2(z) = 5z + z^2 g2(z) and g1(z) = 3z + z g1(z) + 2 g2(z) term by term.
    g1 = [0] * (deg_bound + 1)
    g2 = [0] * (deg_bound + 1)
    for m in range(deg_bound + 1):
        v2 = (5 if m == 1 else 0) + (g2[m - 2] if m >= 2 else 0)
        g2[m] = v2
        v1 = (3 if m == 1 else 0) + (g1[m - 1] if m >= 1 else 0) + 2 * g2[m]
        g1[m] = v1
    D = [1, -1, -1, 1]
    assert D[0] == 1
    P = [0, 13, 0, -3] + [0] * (deg_bound - 3)
    Dg1 = poly_mul_trunc(D, g1, deg_bound)
    assert Dg1 == P


def main():
    test_semiring_axioms()
    test_catalan_and_parse_trees()
    test_cramer_unit_rules()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
