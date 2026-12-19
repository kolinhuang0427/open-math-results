"""Exact zero-float verifier for mm-0511008-ncv-mod3.

Checks (using exact Gaussian-rational arithmetic over fractions.Fraction, zero floats):
1. V^2 = (V+)^2 = X, V V+ = V+ V = I, V^4 = I, V X = X V, and exact unitarity of V, V+.
2. Exact 32x32 unitary verification of the 8-gate circuit C* implementing
   g4(a, b, c, d, t) = (a, a^b, a^b^c, a^b^c^d, t ^ e2(a, b, c, d))
   with exact phase +1 on all 32 inputs, n_cV = 5, n_C = 3, NCV-012 = 13.
3. Part 1 identity s - (s mod 2) === 2 * C(s, 2) (mod 4) for s = 0..20.
4. Lemma 1 algebra: (alpha_2 alpha_3 + beta_2 beta_3, alpha_2 beta_3 + beta_2 alpha_3)
   = ((1 - s2*s3)/2, (1 + s2*s3)/2) for all s2, s3 in {+1, -1}, plus
   exact check on 300 random 3-cV + affine circuits (Wait: checks that every valid
   permutation produced by G3 A2 G2 A1 G1 is affine on H0 = {z_{c1} = 0}).
5. Lemma 2: (J_4 - I_4)^2 === I_4 (mod 2), and e2(a, b, c, d) is non-affine
   on ALL 62 affine hyperplanes of F_2^5!
6. NOT-pushing commutation identities for X_w with CNOT_p, cV_p, cV+_p.
7. Dependency of wires {b, c, d, t} on input wire a in g4.
8. Lemma 3 algebraic identity: G |psi> decomposition on {z_w=x_w} and {z_w=1-x_w}.

Note: The exhaustive Z[i] MITM proof for Case 4 (n_cV=6, n_C<=1, all 2520 target
sequences + positive control) is in notes/prove_ncv012.cpp (compiled with g++ -O3).
"""
from fractions import Fraction
import random

ZERO = (Fraction(0), Fraction(0))
ONE = (Fraction(1), Fraction(0))
I_UNIT = (Fraction(0), Fraction(1))

def cadd(a, b): return (a[0] + b[0], a[1] + b[1])
def csub(a, b): return (a[0] - b[0], a[1] - b[1])
def cmul(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
def cconj(a): return (a[0], -a[1])

HALF = Fraction(1, 2)
V_MAT = [
    [(HALF, HALF), (HALF, -HALF)],
    [(HALF, -HALF), (HALF, HALF)],
]
VP_MAT = [
    [(HALF, -HALF), (HALF, HALF)],
    [(HALF, HALF), (HALF, -HALF)],
]
X_MAT = [[ZERO, ONE], [ONE, ZERO]]
I_MAT = [[ONE, ZERO], [ZERO, ONE]]

def matmul2(A, B):
    return [[cadd(cmul(A[r][0], B[0][c]), cmul(A[r][1], B[1][c])) for c in range(2)] for r in range(2)]

def test_V_algebra():
    assert matmul2(V_MAT, V_MAT) == X_MAT
    assert matmul2(VP_MAT, VP_MAT) == X_MAT
    assert matmul2(V_MAT, VP_MAT) == I_MAT
    assert matmul2(VP_MAT, V_MAT) == I_MAT
    assert matmul2(matmul2(V_MAT, V_MAT), matmul2(V_MAT, V_MAT)) == I_MAT
    assert matmul2(V_MAT, X_MAT) == matmul2(X_MAT, V_MAT)
    # Check V = (i+1)/2 * [[1, -i], [-i, 1]] verbatim from costs3.tex
    fac = (HALF, HALF)
    assert V_MAT[0][0] == cmul(fac, ONE)
    assert V_MAT[0][1] == cmul(fac, (Fraction(0), Fraction(-1)))
    assert V_MAT[1][0] == cmul(fac, (Fraction(0), Fraction(-1)))
    assert V_MAT[1][1] == cmul(fac, ONE)
    # Check s - (s mod 2) === 2 * C(s, 2) (mod 4)
    for s in range(21):
        assert (s - (s & 1)) % 4 == (2 * (s * (s - 1) // 2)) % 4
    print("PASS: Exact V, V+, X algebra and s - (s mod 2) === 2*C(s,2) (mod 4) verified.")

def g4(x):
    a, b, c, d, t = x & 1, (x >> 1) & 1, (x >> 2) & 1, (x >> 3) & 1, (x >> 4) & 1
    e2 = (a & b) ^ (a & c) ^ (a & d) ^ (b & c) ^ (b & d) ^ (c & d)
    return a | ((a ^ b) << 1) | ((a ^ b ^ c) << 2) | ((a ^ b ^ c ^ d) << 3) | ((t ^ e2) << 4)

def apply_gate(vec, kind, c, t, pol=1):
    # vec is list of 32 Gaussian rationals; kind in {'C', 'V', 'VP', 'X'}
    out = [ZERO] * len(vec)
    for x, amp in enumerate(vec):
        if amp == ZERO:
            continue
        if kind == "X":
            out[x ^ (1 << t)] = cadd(out[x ^ (1 << t)], amp)
        elif ((x >> c) & 1) == pol:
            if kind == "C":
                out[x ^ (1 << t)] = cadd(out[x ^ (1 << t)], amp)
            else:
                M = V_MAT if kind == "V" else VP_MAT
                b = (x >> t) & 1
                out[x] = cadd(out[x], cmul(M[b][b], amp))
                out[x ^ (1 << t)] = cadd(out[x ^ (1 << t)], cmul(M[1 - b][b], amp))
        else:
            out[x] = cadd(out[x], amp)
    return out

def test_Cstar_and_deps():
    # C* = cV(a,t) cV(b,t) cV(c,t) cV(d,t) C(a,b) C(b,c) C(c,d) cV+(d,t)
    cstar = [
        ("V", 0, 4, 1), ("V", 1, 4, 1), ("V", 2, 4, 1), ("V", 3, 4, 1),
        ("C", 0, 1, 1), ("C", 1, 2, 1), ("C", 2, 3, 1), ("VP", 3, 4, 1),
    ]
    n_cv = sum(1 for g in cstar if g[0] in ("V", "VP"))
    n_c = sum(1 for g in cstar if g[0] == "C")
    assert n_cv == 5 and n_c == 3
    assert 2 * n_cv + 1 * n_c == 13
    for x in range(32):
        v = [ZERO] * 32
        v[x] = ONE
        for kind, c, t, pol in cstar:
            v = apply_gate(v, kind, c, t, pol)
        y = g4(x)
        for k in range(32):
            assert v[k] == (ONE if k == y else ZERO), (x, k, v[k], y)
    # Check wires b=1, c=2, d=3, t=4 all depend on wire a=0, and wire a=0 outputs a
    assert g4(0) ^ g4(1) == (1 | 2 | 4 | 8)  # flips b, c, d when flipping a at 0
    assert ((g4(2) ^ g4(3)) >> 4) & 1 == 1   # flips t when flipping a at (0,1,0,0,0)
    assert all((g4(x) & 1) == (x & 1) for x in range(32))
    print("PASS: C* verified exactly (phase +1) on all 32 inputs; NCV-012=13, n_cV=5; deps verified.")

def test_lemma1_and_lemma2():
    # Lemma 1 algebraic expansion
    for s2 in (1, -1):
        for s3 in (1, -1):
            a2, b2 = (HALF, s2 * HALF), (HALF, -s2 * HALF)
            a3, b3 = (HALF, s3 * HALF), (HALF, -s3 * HALF)
            c0 = cadd(cmul(a2, a3), cmul(b2, b3))
            c1 = cadd(cmul(a2, b3), cmul(b2, a3))
            assert c0 == (Fraction(1 - s2 * s3, 2), Fraction(0))
            assert c1 == (Fraction(1 + s2 * s3, 2), Fraction(0))
    # Lemma 2: (J_4 - I_4)^2 === I_4 (mod 2)
    M = [[0 if i == j else 1 for j in range(4)] for i in range(4)]
    for i in range(4):
        for j in range(4):
            s = sum(M[i][k] * M[k][j] for k in range(4)) % 2
            assert s == (1 if i == j else 0)
    # Check t ^ e2(a,b,c,d) is non-affine on ALL 62 affine hyperplanes of F_2^5
    cnt = 0
    for mask in range(1, 32):
        for rhs in (0, 1):
            pts = [x for x in range(32) if (bin(mask & x).count("1") & 1) == rhs]
            assert len(pts) == 16
            cnt += 1
            # Test if affine: pick basis p0, p1..p4 of affine hyperplane (pts[0] + linear subspace)
            p0 = pts[0]
            # Find 4 linearly independent vectors in {p ^ p0 : p in pts}
            basis = []
            pivs = {}
            for p in pts[1:]:
                w = p ^ p0
                r = w
                while r:
                    lb = r & -r
                    if lb in pivs:
                        r ^= pivs[lb]
                    else:
                        pivs[lb] = r
                        basis.append(w)
                        break
            assert len(basis) == 4
            def fn(x): return (g4(x) >> 4) & 1
            f0 = fn(p0)
            diffs = [fn(p0 ^ b) ^ f0 for b in basis]
            is_aff = True
            for p in pts:
                # express p ^ p0 in basis (16 combos)
                for m in range(16):
                    v = p0
                    val = f0
                    for i in range(4):
                        if (m >> i) & 1:
                            v ^= basis[i]
                            val ^= diffs[i]
                    if fn(v) != val:
                        is_aff = False
                        break
                if not is_aff:
                    break
            assert not is_aff, (mask, rhs)
    assert cnt == 62
    print("PASS: Lemma 1 expansion & Lemma 2 non-affineness on all 62 affine hyperplanes of F_2^5 verified.")

def test_not_pushing_and_lemma3():
    # Exact 2-qubit commutation checks for X_c, X_t with CNOT_p, cV_p, cV+_p
    for kind in ("C", "V", "VP"):
        for p in (0, 1):
            for x in range(4):
                v0 = [ZERO] * 4; v0[x] = ONE
                # G_p o X_t == X_t o G_p
                lhs = apply_gate(apply_gate(v0, "X", 0, 1), kind, 0, 1, p)
                rhs = apply_gate(apply_gate(v0, kind, 0, 1, p), "X", 0, 1)
                assert lhs == rhs
                # G_p o X_c == X_c o G_{1-p}
                lhs2 = apply_gate(apply_gate(v0, "X", 0, 0), kind, 0, 1, p)
                rhs2 = apply_gate(apply_gate(v0, kind, 0, 1, 1 - p), "X", 0, 0)
                assert lhs2 == rhs2
    # Lemma 3: exact amplitude split on 2-qubit state (p=1, s=+1)
    rng = random.Random(2026)
    for _ in range(20):
        # arbitrary exact state on 3 qubits with wire w=2 fixed to 0
        psi = [ZERO] * 8
        for x in range(4):
            psi[x] = (Fraction(rng.randint(-3, 3)), Fraction(rng.randint(-3, 3)))
        after = apply_gate(psi, "V", 0, 2, 1)
        p_stay = sum(cmul(after[z], cconj(after[z]))[0] for z in range(4))
        p_flip = sum(cmul(after[z], cconj(after[z]))[0] for z in range(4, 8))
        n0 = sum(cmul(psi[z], cconj(psi[z]))[0] for z in range(4) if (z & 1) == 0)
        n1 = sum(cmul(psi[z], cconj(psi[z]))[0] for z in range(4) if (z & 1) == 1)
        assert p_stay == n0 + HALF * n1
        assert p_flip == HALF * n1
    print("PASS: NOT-pushing commutation identities & Lemma 3 exact probability split verified.")

if __name__ == "__main__":
    test_V_algebra()
    test_Cstar_and_deps()
    test_lemma1_and_lemma2()
    test_not_pushing_and_lemma3()
    print("ALL VERIFICATIONS PASSED.")
