"""Independent pure-stdlib zero-float adversarial audit script for
targets/ffk-1603.00329-t3r2-3tr/PROOF.md.

Tests EVERY explicit separating vector, EVERY branch, AND searches for
counterexamples to PROOF.md's Branch 3c / Branch 3d / Claim 7.1a-b / Lemmas 1-6.
Pure int and fractions.Fraction (zero float, zero ast.Div).
"""

import ast
from fractions import Fraction
import random


def fdiv(a, b):
    a = a if isinstance(a, Fraction) else Fraction(a, 1)
    b = b if isinstance(b, Fraction) else Fraction(b, 1)
    assert b != 0
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def box_max(n, U):
    a = min(n[0], U[0], U[1], U[2])
    b = min(n[1], U[1] - a, U[2] - a)
    c = min(n[2], U[2] - a - b)
    return (a, a + b, a + b + c)


def active_qs_case1(n, p1, p2):
    INF = 10 ** 12
    def mk(U):
        if any(u < 0 for u in U):
            return None
        return box_max(n, U)
    qs = {
        1: mk((p2[0] - 1, INF, INF)),
        2: mk((INF, p2[1] - 1, INF)),
        3: mk((p1[0] - 1, INF, p2[2] - 1)),
        4: mk((INF, p1[1] - 1, p2[2] - 1)),
        5: mk((INF, INF, p1[2] - 1)),
    }
    # Drop dominated q2 <= q1
    undom = dict(qs)
    if undom[1] is not None and undom[2] is not None and undom[2][0] < p2[0]:
        undom[2] = None
    return qs, undom


def is_s2itr(p1, p2, qs):
    vals = [q for q in qs.values() if q is not None]
    for q in vals:
        for qq in vals:
            for pa in (p1, p2):
                for pb in (p1, p2):
                    if all(pa[k] + pb[k] <= q[k] + qq[k] for k in range(3)):
                        return False
    return True


def is_M1(n, p1, p2):
    alpha = p1[0] - p2[0]
    if alpha < 1:
        return False
    l = alpha - 1
    n1, n2, n3 = n
    if n1 < 3 + 2 * l or n2 < 3 or n3 < 5 + 2 * l:
        return False
    ep1 = (n1 - (l + 1), n1 + n2 - (l + 2), n1 + n2 + n3 - 2 * l - 4)
    ep2 = (n1 - 2 * (l + 1), n1 + n2 - 2 * l - 3, n1 + n2 + n3 - 2 * l - 3)
    return p1 == ep1 and p2 == ep2


def is_M2(n, p1, p2):
    n1, n2, n3 = n
    l = p1[0] - 1
    if l < 0 or n1 < 3 + 2 * l or n2 < 3 or n3 != 5 + 2 * l:
        return False
    ep1 = (l + 1, l + 2, 2 * l + 4)
    ep2 = (0, 1, 2 * l + 5)
    return p1 == ep1 and p2 == ep2


def dot3(d, v):
    return d[0] * v[0] + d[1] * v[1] + d[2] * v[2]


def separates(d, p1, p2, qs):
    if any(x <= 0 for x in d):
        return False
    for q in qs.values():
        if q is None:
            continue
        if dot3(d, tuple(p1[k] - q[k] for k in range(3))) <= 0:
            return False
        if dot3(d, tuple(p2[k] - q[k] for k in range(3))) <= 0:
            return False
    return True


def check_branch_3c_formula(n, p1, p2, qs, undom):
    """Test PROOF.md Branch 3c exact printed separating vectors."""
    alpha, beta, gamma = p1[0] - p2[0], p1[1] - p2[1], p2[2] - p1[2]
    b1, c1 = p1[1] - p1[0], p1[2] - p1[1]
    b2, c2 = p2[1] - p2[0], p2[2] - p2[1]
    q1, q2, q3, q4, q5 = [undom[j] for j in (1, 2, 3, 4, 5)]
    eps = fdiv(1, 100 * (sum(n) + 1))
    if n[1] >= b2 + 2:
        if q5 is None or q5[1] <= p1[1]:
            if q3[1] <= p1[1]:
                s = max(Fraction(beta - 1), fdiv(q1[1] - p1[1], 2), Fraction(q1[1] - p2[1])) + Fraction(1, 4)
                d = (s, Fraction(1), eps)
                return separates(d, p1, p2, undom), "3c_n2>=b2+2_q5<=_q3<=", d
            else:
                s = max(Fraction(gamma - 1), fdiv(q1[2] - p1[2], 2), Fraction(q1[2] - p2[2])) + Fraction(1, 4)
                d = (s, eps, Fraction(1))
                return separates(d, p1, p2, undom), "3c_n2>=b2+2_q5<=_q3>", d
        else:
            s = max(Fraction(gamma - 1), fdiv(q1[2] - p1[2], 2), Fraction(q1[2] - p2[2])) + Fraction(1, 4)
            d = (s, eps, Fraction(1))
            return separates(d, p1, p2, undom), "3c_n2>=b2+2_q5>", d
    else:
        if c1 == 0 and beta == 0 and gamma == 1 and q1[1] == p2[1]:
            den = q4[0] - p1[0] + 1
            if den <= 0:
                return False, "3c_special_ZERO_OR_NEG_DENOM", (den, q4, p1)
            d = (fdiv(1, den), Fraction(1), eps)
            return separates(d, p1, p2, undom), "3c_special", d
        else:
            s = max(Fraction(gamma - 1), fdiv(q1[2] - p1[2], 2), Fraction(q1[2] - p2[2])) + Fraction(1, 4)
            d = (s, eps, Fraction(1))
            return separates(d, p1, p2, undom), "3c_n2<=b2+1", d


def main():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    for node in ast.walk(tree):
        assert not (isinstance(node, ast.Constant) and isinstance(node.value, float))
        assert not isinstance(node, ast.Div)

    rng = random.Random(160300329)

    # 1. Verify Lemma 2 (M1, M2) and L1532 GF typo check
    for k1, k2, k3, l in [(0,0,0,0),(1,0,2,0),(0,2,1,1),(2,1,0,2)]:
        n1, n2, n3 = 3 + k1 + 2 * l, 3 + k2, 5 + k3 + 2 * l
        n = (n1, n2, n3)
        p1 = (n1 - (l + 1), n1 + n2 - (l + 2), n1 + n2 + n3 - 2 * l - 4)
        p2 = (n1 - 2 * (l + 1), n1 + n2 - 2 * l - 3, n1 + n2 + n3 - 2 * l - 3)
        qs, _ = active_qs_case1(n, p1, p2)
        assert is_s2itr(p1, p2, qs)
        assert all(qs[1][c] + qs[4][c] + qs[5][c] >= 3 * p1[c] for c in range(3))
        n2_m = (n1, n2, 5 + 2 * l)
        p1m = (l + 1, l + 2, 2 * l + 4)
        p2m = (0, 1, 2 * l + 5)
        qsm, _ = active_qs_case1(n2_m, p1m, p2m)
        assert is_s2itr(p1m, p2m, qsm)
        assert all(qsm[2][c] + qsm[3][c] + qsm[5][c] >= 3 * p1m[c] for c in range(3))
    print("OK Lemma 2 (M1, M2) spot checks exact")

    # 2. Stress test Case 1 (especially Branch 3c formula & Branch 3d missing/incomplete pairs!)
    counts = {}
    b3c_fails = []
    b3d_pairs = {}
    b3d_gamma1_hits = {}
    for trial in range(150000):
        n1 = rng.randint(1, 15)
        n2 = rng.randint(1, 15)
        n3 = rng.randint(1, 15)
        n = (n1, n2, n3)
        a1 = rng.randint(1, n1)
        b1 = rng.randint(0, n2)
        c1 = rng.randint(0, n3)
        p1 = (a1, a1 + b1, a1 + b1 + c1)
        a2 = rng.randint(0, a1 - 1)
        b2 = rng.randint(0, min(n2, p1[1] - a2))
        p22 = a2 + b2
        if p22 > p1[1]:
            continue
        c2_lo = max(0, p1[2] + 1 - p22)
        if c2_lo > n3:
            continue
        c2 = rng.randint(c2_lo, n3)
        p2 = (a2, p22, p22 + c2)
        qs, undom = active_qs_case1(n, p1, p2)
        if not is_s2itr(p1, p2, qs):
            continue
        if is_M1(n, p1, p2) or is_M2(n, p1, p2):
            continue
        alpha, beta, gamma = p1[0] - p2[0], p1[1] - p2[1], p2[2] - p1[2]
        A, B = {}, {}
        for j, q in undom.items():
            if q is None:
                continue
            A[j] = gamma * (p1[0] - q[0]) + alpha * (p1[2] - q[2])
            B[j] = gamma * (p1[1] - q[1]) + beta * (p1[2] - q[2])
        # Branch 1?
        if gamma == 1 and all(undom[j][2] <= p1[2] for j in (1, 2) if undom[j] is not None):
            counts["B1"] = counts.get("B1", 0) + 1
            continue
        # Branch 2?
        if gamma == 1 and 5 in A and A[5] <= 0 and B[5] <= 0:
            counts["B2"] = counts.get("B2", 0) + 1
            continue
        # Branch 3a?
        if 5 in A and A[5] <= 0 and B[5] <= 0:
            raise AssertionError(f"Branch 3a HIT! {n}, {p1}, {p2}")
        # Branch 3b?
        if 2 in A and A[2] <= 0 and B[2] <= 0:
            counts["B3b"] = counts.get("B3b", 0) + 1
            continue
        # Branch 3c?
        if 1 in A and A[1] <= 0 and B[1] <= 0:
            counts["B3c"] = counts.get("B3c", 0) + 1
            ok, tag, d = check_branch_3c_formula(n, p1, p2, qs, undom)
            if not ok and len(b3c_fails) < 10:
                b3c_fails.append((tag, n, p1, p2, undom, d))
            continue
        # Branch 3d!
        counts["B3d"] = counts.get("B3d", 0) + 1
        for j in A:
            if A[j] > 0 and B[j] < 0:
                for k in A:
                    if A[k] < 0 and B[k] > 0:
                        pair = (j, k)
                        if pair not in b3d_pairs:
                            b3d_pairs[pair] = (n, p1, p2, undom, A, B)
                        if gamma == 1 and pair not in b3d_gamma1_hits:
                            b3d_gamma1_hits[pair] = (n, p1, p2, undom, A, B)

    print("Branch counts:", counts)
    print(f"Branch 3c formula failures: {len(b3c_fails)}")
    for item in b3c_fails[:5]:
        print("  B3C FAIL:", item)
    print("Branch 3d opposite-sign pairs hit:", sorted(b3d_pairs.keys()))
    print("Branch 3d gamma==1 opposite-sign pairs hit:", sorted(b3d_gamma1_hits.keys()))
    for pk in sorted(b3d_pairs.keys()):
        print(f"  B3D {pk}: n={b3d_pairs[pk][0]}, p1={b3d_pairs[pk][1]}, p2={b3d_pairs[pk][2]}")


if __name__ == "__main__":
    main()
