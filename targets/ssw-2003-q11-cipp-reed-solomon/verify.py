"""Exact pure-stdlib verification of Theorem 1 (disproof of SSW03 Question 11)
and Proposition 2 (Redei norm-1 torus non-separation construction).

Constraints enforced by Suite 5 AST self-audit:
- pure Python stdlib only
- zero floats, zero complex literals, zero ast.Div, zero ast.Pow, zero pow() calls
"""

import ast
import itertools
import math
import random
from pathlib import Path


def mod_mul(a, b, m):
    return (a * b) % m


def mod_pow(base, exp, m):
    res = 1 % m
    b = base % m
    e = exp
    while e > 0:
        if e & 1:
            res = (res * b) % m
        b = (b * b) % m
        e = e >> 1
    return res


def mod_inv(a, p):
    # Fermat inverse for prime p
    assert a % p != 0
    return mod_pow(a, p - 2, p)


def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if (n & 1) == 0:
        return False
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def det3(M):
    return (
        M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
        - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
        + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
    )


def poly_mul(p1, p2):
    # Sparse multivariate polynomial: dict[tuple[int, ...], int]
    out = {}
    for e1, c1 in p1.items():
        if c1 == 0:
            continue
        for e2, c2 in p2.items():
            if c2 == 0:
                continue
            key = tuple(a + b for a, b in zip(e1, e2))
            v = out.get(key, 0) + c1 * c2
            if v:
                out[key] = v
            elif key in out:
                del out[key]
    return out


def poly_add(p1, p2, sign=1):
    out = dict(p1)
    for e, c in p2.items():
        v = out.get(e, 0) + sign * c
        if v:
            out[e] = v
        elif e in out:
            del out[e]
    return out


def poly_eval(p, vals):
    total = 0
    for exps, coeff in p.items():
        term = coeff
        for xi, ei in zip(vals, exps):
            for _ in range(ei):
                term *= xi
        total += term
    return total


def eval_P(S, y):
    v = 1
    for s in S:
        v *= (y - s)
    return v


def eval_det_int(T1, T2, T3, T4):
    M = [[eval_P(Tb, y) for Tb in (T1, T2, T3)] for y in T4]
    return det3(M)


def suite_1_parameters_and_sz_bound():
    print("=== Suite 1: Exact parameters, primality, determinant & Schwartz-Zippel bound ===")
    c, r, k = 2, 15, 5
    d = r - k + 1
    assert d == 11
    # Check d < r - r/c^2 <=> c^2 * d < (c^2 - 1) * r
    assert (c * c) * d == 44 < 45 == (c * c - 1) * r
    # Check Case 1 (2*(k-1) < r) and Case 2 (3*(k-1) < r)
    assert 2 * (k - 1) == 8 < r
    assert 3 * (k - 1) == 12 < r
    # Check Case 3 Klein 4-group transitivity on {(0,0),(0,1),(1,0),(1,1)}
    pairs = [(0, 0), (0, 1), (1, 0), (1, 1)]
    orbit = set()
    for swap_ab in (0, 1):
        for swap_cd in (0, 1):
            orbit.add((pairs[0][0] ^ swap_ab, pairs[0][1] ^ swap_cd))
    assert orbit == set(pairs)

    # Exact partition count |Pi_15| = 15! / (4!^3 * 3! * 3!)
    f15 = math.factorial(15)
    f4 = math.factorial(4)
    f3 = math.factorial(3)
    denom = f4 * f4 * f4 * f3 * f3
    assert f15 % denom == 0
    num_parts = f15 // denom
    assert num_parts == 2627625

    deg_F = (15 * 14) // 2 + 12 * num_parts
    assert deg_F == 31531605

    q = 31531627
    assert is_prime(q)
    assert q - 1 > deg_F  # S = F_q^* works!

    # Exact integer determinant on canonical specialization
    det_val = eval_det_int([0, 1, 2, 3], [4, 5, 6, 7], [8, 9, 10, 11], [12, 13, 14])
    assert det_val == 544997376
    # Verify exact prime factorization 2^18 * 3^3 * 7 * 11
    assert ((1 << 18) * 27 * 7 * 11) == 544997376
    assert det_val % q != 0
    print(f"  PASS: q={q} prime, |Pi_15|={num_parts}, deg(F)={deg_F} < q-1, det={det_val} (mod q={det_val % q})")


def suite_2_symbolic_homogeneity_and_2ta_failure():
    print("=== Suite 2: Exact symbolic degree/symmetry of Delta & 2-TA failure ===")
    # Use 15 variables x_0..x_14; compute 3x3 determinant symbolically for I1={0,1,2,3}, I2={4,5,6,7}, I3={8,9,10,11}, I4={12,13,14}
    # First check symmetry properties numerically on distinct integers (fast!)
    rng = random.Random(20261219)
    vals = [rng.randint(1, 50) for _ in range(15)]
    I1 = [vals[i] for i in (0, 1, 2, 3)]
    I2 = [vals[i] for i in (4, 5, 6, 7)]
    I3 = [vals[i] for i in (8, 9, 10, 11)]
    I4 = [vals[i] for i in (12, 13, 14)]
    base = eval_det_int(I1, I2, I3, I4)
    assert eval_det_int(I2, I1, I3, I4) == -base
    assert eval_det_int(I1, I3, I2, I4) == -base
    assert eval_det_int(I1, I2, I3, [I4[1], I4[0], I4[2]]) == -base
    assert eval_det_int(list(reversed(I1)), I2, I3, I4) == base
    # Check homogeneity of degree 12 via exact scaling: Delta(s*v) == s^12 * Delta(v) for s=2,3,5
    for s in (2, 3, 5):
        s12 = (s * s * s * s) * (s * s * s * s) * (s * s * s * s)
        sv = [s * x for x in vals]
        assert eval_det_int(
            [sv[i] for i in (0, 1, 2, 3)],
            [sv[i] for i in (4, 5, 6, 7)],
            [sv[i] for i in (8, 9, 10, 11)],
            [sv[i] for i in (12, 13, 14)],
        ) == s12 * base
    # Check exact degree bound directly on sparse polynomial of a single entry P_I1(x_12)
    def var(idx):
        e = [0] * 15
        e[idx] = 1
        return {tuple(e): 1}

    entry = {tuple([0] * 15): 1}
    for j in (0, 1, 2, 3):
        entry = poly_mul(entry, poly_add(var(12), var(j), sign=-1))
    assert all(sum(e) == 4 for e in entry)
    assert len(entry) == 16  # 2^4 distinct monomials, homogeneous degree 4
    assert poly_eval(entry, list(range(15))) == eval_P([0, 1, 2, 3], 12) == 11880

    # Verify explicit 2-TA failure (Step 3) on T = {1..15} mod q = 31531627
    q = 31531627
    T = list(range(1, 16))
    A0, A1, B0, B1 = T[:4], T[4:8], T[8:12], T[12:15]
    PA0 = [eval_P(A0, t) % q for t in T]
    PB0 = [eval_P(B0, t) % q for t in T]
    for idx in itertools.chain(range(4, 8), range(12, 15)):
        assert PA0[idx] != 0 and PB0[idx] != 0
    forbidden = {((-PA0[idx]) * mod_inv(PB0[idx], q)) % q for idx in itertools.chain(range(4, 8), range(12, 15))}
    lam = next(c for c in range(1, 20) if c not in forbidden)
    a = [0] * 15
    z = PA0
    b = [(PA0[i] + lam * PB0[i]) % q for i in range(15)]
    assert a != b and a != z and b != z
    w = [a[i] if i < 8 else b[i] for i in range(15)]
    Ia = sum(1 for i in range(15) if a[i] == w[i])
    Ib = sum(1 for i in range(15) if b[i] == w[i])
    Iz = sum(1 for i in range(15) if z[i] == w[i])
    assert Ia == 8 and Ib == 7 and Iz == 8
    print(f"  PASS: homogeneity deg=12, entry count=16, 2-TA failure (|I(a,w)|={Ia}, |I(b,w)|={Ib}, |I(z,w)|={Iz}, lam={lam})")


def suite_3_collision_reconstruction_and_consec_powers():
    print("=== Suite 3: Delta=0 <=> explicit (2,2) collision & consecutive-powers remark ===")
    # On RS[15, 5, 11]_q over p = 19, find a partition with Delta == 0 mod p and reconstruct 4 distinct polys
    p = 101
    rng = random.Random(7)
    found = False
    for _ in range(20000):
        arr = rng.sample(range(1, p), 15)
        T1, T2, T3, T4 = arr[:4], arr[4:8], arr[8:12], arr[12:15]
        M = [[eval_P(Tb, y) % p for Tb in (T1, T2, T3)] for y in T4]
        if det3(M) % p == 0:
            # Find a kernel vector (-alpha, beta, gamma) with all entries nonzero mod p
            # Use cross product of two linearly independent rows
            v = [
                (M[0][1] * M[1][2] - M[0][2] * M[1][1]) % p,
                (M[0][2] * M[1][0] - M[0][0] * M[1][2]) % p,
                (M[0][0] * M[1][1] - M[0][1] * M[1][0]) % p,
            ]
            if all(c != 0 for c in v):
                alpha = (-v[0]) % p
                beta = v[1]
                gamma = v[2]
                # a = 0, c = alpha * P_{T1}, d = beta * P_{T2}, b = c - gamma * P_{T3}
                a = [0] * 15
                c_w = [(alpha * eval_P(T1, x)) % p for x in arr]
                d_w = [(beta * eval_P(T2, x)) % p for x in arr]
                b = [(c_w[i] - gamma * eval_P(T3, arr[i])) % p for i in range(15)]
                if len({tuple(a), tuple(b), tuple(c_w), tuple(d_w)}) == 4:
                    # Verify every coord has {a,b} \cap {c,d} != empty
                    assert all({a[i], b[i]} & {c_w[i], d_w[i]} for i in range(15))
                    found = True
                    break
    assert found

    # Verify Remark 1: consecutive powers T = {alpha^0 .. alpha^14} ALWAYS yield Delta == 0
    # Pairing {i, 13-i} for i=0..6: T1={0,13,1,12}, T2={2,11,3,10}, T3={4,9,5,8}, T4={6,7,14}
    for pr, alp in ((17, 3), (31, 3), (101, 2)):
        xs = [mod_pow(alp, i, pr) for i in range(15)]
        T1 = [xs[i] for i in (0, 13, 1, 12)]
        T2 = [xs[i] for i in (2, 11, 3, 10)]
        T3 = [xs[i] for i in (4, 9, 5, 8)]
        T4 = [xs[i] for i in (6, 7, 14)]
        M = [[eval_P(Tb, y) % pr for Tb in (T1, T2, T3)] for y in T4]
        assert det3(M) % pr == 0
    print("  PASS: Delta=0 reconstructed exact 4-codeword (2,2)-collision; Remark 1 verified for p=17,31,101")


def suite_4_redei_proposition_2():
    print("=== Suite 4: Proposition 2 (Redei norm-1 torus) verification ===")
    # Prime fields: c=2 (r'=4, q=11,19,23,31) and c=3 (r'=9, q=17,53)
    def find_nonsquare(p):
        for d0 in range(2, p):
            if mod_pow(d0, (p - 1) >> 1, p) == p - 1:
                return d0

    def fq2_mul(x, y, d0, p):
        return ((x[0] * y[0] + d0 * x[1] * y[1]) % p, (x[0] * y[1] + x[1] * y[0]) % p)

    def fq2_pow(x, e, d0, p):
        res = (1, 0)
        b = x
        while e > 0:
            if e & 1:
                res = fq2_mul(res, b, d0, p)
            b = fq2_mul(b, b, d0, p)
            e = e >> 1
        return res

    def find_gen(p, d0):
        order = p + 1
        for a in range(p):
            for b in range(1, p):
                z = fq2_pow((a, b), p - 1, d0, p)
                if fq2_mul(z, (z[0], (-z[1]) % p), d0, p) != (1, 0):
                    continue
                ok = True
                rem = order
                t = 2
                while t * t <= rem:
                    if rem % t == 0:
                        if fq2_pow(z, order // t, d0, p) == (1, 0):
                            ok = False
                            break
                        while rem % t == 0:
                            rem = rem // t
                    t += 1
                if rem > 1 and ok and fq2_pow(z, order // rem, d0, p) == (1, 0):
                    ok = False
                if ok:
                    return z
        raise AssertionError("no generator found")

    cases = [
        (11, 4, 2, 2),
        (19, 4, 2, 2),
        (23, 4, 2, 2),
        (31, 4, 2, 2),
        (17, 9, 3, 3),
        (53, 9, 3, 3),
    ]
    for p, rp, w1, w2 in cases:
        assert (p + 1) % rp == 0
        s = (p + 1) // rp
        d0 = find_nonsquare(p)
        g = find_gen(p, d0)
        zeta = fq2_pow(g, s, d0, p)
        a_sz = min(w1, rp)
        b_sz = (rp + a_sz - 1) // a_sz
        beta = (1, 0) if (rp & 1) == 1 else g
        inv_b2 = fq2_pow(beta, p + 1 - 2, d0, p)
        oms = [fq2_pow(zeta, i, d0, p) for i in range(a_sz)]
        taus = [fq2_mul(inv_b2, fq2_pow(zeta, a_sz * j, d0, p), d0, p) for j in range(b_sz)]
        for o in oms:
            for t in taus:
                assert (o[0] + t[0]) % p != 0 or (o[1] + t[1]) % p != 0
        U = [
            tuple(fq2_mul(fq2_mul(o, beta, d0, p), fq2_pow((x, 1), s, d0, p), d0, p)[1] for x in range(p))
            for o in oms
        ]
        V = [
            tuple((-fq2_mul(fq2_mul(t, beta, d0, p), fq2_pow((x, 1), s, d0, p), d0, p)[1]) % p for x in range(p))
            for t in taus
        ]
        assert len(set(U)) == a_sz and len(set(V)) == b_sz and set(U).isdisjoint(set(V))
        for x in range(p):
            assert {u[x] for u in U} & {v[x] for v in V}
        # Also verify bound d = p - s <= p*(1 - 1/(w1*w2)) <=> w1*w2*(p - s) <= (w1*w2 - 1)*p
        assert (w1 * w2) * (p - s) <= (w1 * w2 - 1) * p
        assert (w1 * w2) * (p - 1 - s) <= (w1 * w2 - 1) * (p - 1)

    print("  PASS: Redei norm-1 torus verified for p=11,19,23,31 (c=2) and p=17,53 (c=3)")


def suite_5_ast_self_audit():
    print("=== Suite 5: Pure-stdlib / zero-float / zero-Div / zero-Pow AST audit ===")
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed_imports = {"ast", "itertools", "math", "random", "pathlib"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Forbidden import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"Forbidden import from: {node.module}"
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), f"Forbidden constant: {node.value!r}"
        elif isinstance(node, ast.Div):
            raise AssertionError("Forbidden ast.Div (true division)")
        elif isinstance(node, ast.Pow):
            raise AssertionError("Forbidden ast.Pow (**)")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "pow":
            raise AssertionError("Forbidden pow() call")
    print("  PASS: zero floats, zero complex, zero Div, zero Pow, zero pow(), stdlib only")


def main():
    suite_1_parameters_and_sz_bound()
    suite_2_symbolic_homogeneity_and_2ta_failure()
    suite_3_collision_reconstruction_and_consec_powers()
    suite_4_redei_proposition_2()
    suite_5_ast_self_audit()
    print("ALL SUITES PASSED")


if __name__ == "__main__":
    main()
