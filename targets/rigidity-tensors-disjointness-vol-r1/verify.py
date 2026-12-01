#!/usr/bin/env python3
"""Exact-arithmetic verifier for the counterexample to `rigidity-tensors-disjointness-vol-r1`.

Verifies with 100% exact arbitrary-precision integer arithmetic (ZERO floating-point
operations anywhere in any check):
  1. The q-Pascal and Cauchy q-binomial identities for 0 <= m <= 12 and q in {2, 3, 5}.
  2. Explicit dense construction of M_{d,p}[X, Y] = 1[det_{F_p}(X - Y) != 0],
     explicit depth-2 circuit C = (A, B) with A*B == M_{d,p} entrywise, and exact
     (1/2)-volume rho_C(1/2) == r(d, p) * p^(d^2) for (d, p) in {(2, 2), (2, 3), (3, 2)}.
  3. Exact real Walsh-Hadamard orthonormal eigenbasis check M_d * chi_W == lambda_W * chi_W
     for ALL W in F_2^(d x d) at d = 2 (N = 16) and d = 3 (N = 512), including exact match
     with lambda_W = (-1)^d * 2^(d*(d-1)/2) for all W in GL_d(F_2) and
     lambda_W = (-1)^(d-1) * 2^(d*(d-1)/2) for all W of rank d - 1.
  4. Exact integer counterexample inequalities (6th powers, zero floats):
     - Primary witness M_{11, 2} (N = 2^121), pure GL_{11}(F_2) lower bound:
         |GL_{11}(F_2)|^5 * 2^330 > r(11, 2)^6 * 2^726  (ratio^6 > 3).
     - Smaller witness M_{10, 2} (N = 2^100), rank-{9, 10} lower bound:
         K_{10}^5 * 2^270 > r(10, 2)^6 * 2^600          (ratio^6 > 4).
     - Full wire-size witnesses M_{11, 2} (rank-{10, 11}) and M_{12, 2} (pure GL_{12}(F_2)):
         ||M_{d, 2}||_{S_{6/5}}^6 > (2 * r(d, 2) * 2^(d^2))^6.
     - Odd-prime witness M_{7, 5} (N = 5^49), pure GL_7(F_5) lower bound:
         |GL_7(F_5)|^5 > r(7, 5)^6 * 5^168.

Prints PASS if all checks succeed; prints FAIL and exits nonzero otherwise.
"""

from __future__ import annotations

import itertools
import sys


def qbinom(n: int, k: int, q: int) -> int:
    """Exact Gaussian binomial coefficient [n choose k]_q as a Python int."""
    if k < 0 or k > n:
        return 0
    num = 1
    den = 1
    for i in range(k):
        num *= q ** (n - i) - 1
        den *= q ** (i + 1) - 1
    if num % den != 0:
        raise AssertionError(f"Non-integer q-binomial ({n}, {k})_{q}")
    return num // den


def gl_order(d: int, q: int) -> int:
    """Exact cardinality |GL_d(F_q)| = prod_{i=0}^{d-1} (q^d - q^i)."""
    res = 1
    for i in range(d):
        res *= q**d - q**i
    return res


def subspace_count(d: int, q: int) -> int:
    """Exact total number of subspaces r(d, q) = sum_{j=0}^d [d choose j]_q."""
    return sum(qbinom(d, j, q) for j in range(d + 1))


def det_mod_p(mat: tuple[tuple[int, ...], ...], p: int) -> int:
    """Exact determinant modulo prime p via Gaussian elimination over F_p."""
    d = len(mat)
    a = [[x % p for x in row] for row in mat]
    det = 1
    for col in range(d):
        piv = None
        for row in range(col, d):
            if a[row][col] != 0:
                piv = row
                break
        if piv is None:
            return 0
        if piv != col:
            a[col], a[piv] = a[piv], a[col]
            det = (-det) % p
        val = a[col][col]
        det = (det * val) % p
        inv = pow(val, -1, p)
        for row in range(col + 1, d):
            fac = (a[row][col] * inv) % p
            if fac != 0:
                for c in range(col, d):
                    a[row][c] = (a[row][c] - fac * a[col][c]) % p
    return det


def rank_mod_p(mat: tuple[tuple[int, ...], ...], p: int) -> int:
    """Exact matrix rank over F_p."""
    d = len(mat)
    a = [[x % p for x in row] for row in mat]
    rk = 0
    for col in range(d):
        piv = None
        for row in range(rk, d):
            if a[row][col] != 0:
                piv = row
                break
        if piv is None:
            continue
        a[rk], a[piv] = a[piv], a[rk]
        inv = pow(a[rk][col], -1, p)
        for row in range(rk + 1, d):
            fac = (a[row][col] * inv) % p
            if fac != 0:
                for c in range(col, d):
                    a[row][c] = (a[row][c] - fac * a[rk][c]) % p
        rk += 1
    return rk


def all_subspaces_fp(d: int, p: int) -> list[tuple[tuple[int, ...], ...]]:
    """Enumerate all subspaces of F_p^d in unique RREF basis form."""
    def rref(rows: list[tuple[int, ...]]) -> tuple[tuple[int, ...], ...]:
        a = [list(r) for r in rows]
        m = len(a)
        piv = 0
        for col in range(d):
            found = None
            for r in range(piv, m):
                if a[r][col] % p != 0:
                    found = r
                    break
            if found is None:
                continue
            a[piv], a[found] = a[found], a[piv]
            inv = pow(a[piv][col] % p, -1, p)
            a[piv] = [(x * inv) % p for x in a[piv]]
            for r in range(m):
                if r != piv and a[r][col] % p != 0:
                    fac = a[r][col] % p
                    a[r] = [(a[r][c] - fac * a[piv][c]) % p for c in range(d)]
            piv += 1
        return tuple(tuple(row) for row in a[:piv])

    vecs = list(itertools.product(range(p), repeat=d))
    seen: set[tuple[tuple[int, ...], ...]] = {()}
    frontier = [()]
    for _ in range(d):
        nxt = []
        for basis in frontier:
            for v in vecs:
                nb = rref(list(basis) + [v])
                if nb not in seen:
                    seen.add(nb)
                    nxt.append(nb)
        frontier = nxt
    return sorted(seen, key=lambda b: (len(b), b))


def verify_q_binomial_identities() -> None:
    """Check q-Pascal and Cauchy q-binomial identities in exact integer arithmetic."""
    for q in (2, 3, 5):
        for m in range(0, 13):
            if m >= 1:
                for j in range(0, m + 1):
                    lhs = qbinom(m, j, q)
                    rhs = qbinom(m - 1, j, q) + (q ** (m - j)) * qbinom(m - 1, j - 1, q)
                    assert lhs == rhs, f"q-Pascal failed at m={m}, j={j}, q={q}"
            cauchy_sum = sum(
                ((-1) ** j) * (q ** (j * (j - 1) // 2)) * qbinom(m, j, q)
                for j in range(0, m + 1)
            )
            expected = 1 if m == 0 else 0
            assert cauchy_sum == expected, f"Cauchy identity failed at m={m}, q={q}: {cauchy_sum}"
    print("[OK] Check 1: q-Pascal and Cauchy q-binomial identities verified for m=0..12, q in {2,3,5}.")


def verify_dense_case(d: int, p: int) -> None:
    """Build M_{d,p} and its explicit depth-2 circuit (A, B) in pure exact integer arithmetic."""
    N = p ** (d * d)
    raw = list(itertools.product(range(p), repeat=d * d))
    mats = [tuple(x[r * d : (r + 1) * d] for r in range(d)) for x in raw]

    # Build M_{d,p} entrywise
    det_nonzero = [1 if det_mod_p(Z, p) != 0 else 0 for Z in mats]
    mat_to_idx = {m: idx for idx, m in enumerate(mats)}

    M: list[list[int]] = [[0] * N for _ in range(N)]
    for i, X in enumerate(mats):
        for j, Y in enumerate(mats):
            Z = tuple(tuple((X[r][c] - Y[r][c]) % p for c in range(d)) for r in range(d))
            M[i][j] = det_nonzero[mat_to_idx[Z]]

    # Verify Booleanity and symmetry
    for i in range(N):
        for j in range(N):
            assert M[i][j] in (0, 1)
            assert M[i][j] == M[j][i]

    # Build explicit circuit C = (A, B) via subspaces V <= F_p^d and linear maps phi: V -> F_p^d
    subs = all_subspaces_fp(d, p)
    r_expected = subspace_count(d, p)
    assert len(subs) == r_expected, f"Subspace count mismatch: {len(subs)} != {r_expected}"

    # Accumulate A*B exactly using sparse support lists (pure int!)
    AB: list[list[int]] = [[0] * N for _ in range(N)]
    w = 0
    rho_exact = 0
    wire_exact = 0
    for basis in subs:
        j = len(basis)
        mu = ((-1) ** j) * (p ** (j * (j - 1) // 2))
        assert mu != 0
        # Group matrices X by their action X*v (mod p) on basis vectors v of V
        fibers: dict[tuple[tuple[int, ...], ...], list[int]] = {}
        for idx, X in enumerate(mats):
            key = tuple(
                tuple(sum(X[r][c] * v[c] for c in range(d)) % p for r in range(d))
                for v in basis
            )
            fibers.setdefault(key, []).append(idx)
        assert len(fibers) == p ** (d * j)
        expected_fiber_sz = p ** (d * (d - j))
        for idxs in fibers.values():
            assert len(idxs) == expected_fiber_sz
            w += 1
            # Column A[*, k] has value mu on idxs (nnz = expected_fiber_sz),
            # Row B[k, *] has value 1 on idxs (nnz = expected_fiber_sz).
            # Since nnz(A[*, k]) == nnz(B[k, *]) == expected_fiber_sz,
            # sqrt(nnz_A * nnz_B) == expected_fiber_sz is an EXACT integer!
            rho_exact += expected_fiber_sz
            wire_exact += 2 * expected_fiber_sz
            for i in idxs:
                row_ab = AB[i]
                for col_idx in idxs:
                    row_ab[col_idx] += mu

    assert AB == M, f"Circuit A*B != M for (d={d}, p={p})"
    assert rho_exact == r_expected * N
    assert wire_exact == 2 * r_expected * N

    # For p = 2, verify the complete real Walsh-Hadamard eigenbasis in exact integer arithmetic!
    if p == 2:
        # Precompute chi_W[X] = (-1)^<W, X> for all W, X
        # Use bitmasks for fast exact inner product mod 2
        masks = [0] * N
        for idx, x in enumerate(raw):
            m = 0
            for bit_i, val in enumerate(x):
                if val:
                    m |= 1 << bit_i
            masks[idx] = m

        row_ones = [[j for j in range(N) if M[i][j] == 1] for i in range(N)]
        # Verify exact Walsh-Hadamard orthogonality chi_{W1}^T chi_{W2} = N * delta_{W1, W2}:
        # Since chi_{W1}[X] * chi_{W2}[X] = (-1)^<W1 + W2, X> = chi_{W1 + W2}[X] over F_2,
        # checking sum_X chi_Delta[X] == N * 1[Delta == 0] for all Delta in F_2^(d x d)
        # verifies all N^2 inner products exactly; for d=2 we also check all N^2 pairs directly.
        for delta_m in masks:
            s_orth = sum(1 if (delta_m & xm).bit_count() % 2 == 0 else -1 for xm in masks)
            assert s_orth == (N if delta_m == 0 else 0)
        if d == 2:
            chis = [
                [1 if (masks[wi] & masks[xi]).bit_count() % 2 == 0 else -1 for xi in range(N)]
                for wi in range(N)
            ]
            for w1 in range(N):
                for w2 in range(N):
                    ip = sum(chis[w1][xi] * chis[w2][xi] for xi in range(N))
                    assert ip == (N if w1 == w2 else 0)

        gl_seen = 0
        rk_dm1_seen = 0
        for wi, W in enumerate(mats):
            mw = masks[wi]
            chi = [1 if (mw & masks[xi]).bit_count() % 2 == 0 else -1 for xi in range(N)]
            rk = rank_mod_p(W, 2)
            # Closed-form eigenvalue for rank rk:
            lam_formula = sum(
                qbinom(d - rk, j - rk, 2) * ((-1) ** j) * (2 ** (j * (j - 1) // 2 + d * (d - j)))
                for j in range(rk, d + 1)
            )
            if rk == d:
                gl_seen += 1
                assert lam_formula == ((-1) ** d) * (2 ** (d * (d - 1) // 2))
            elif rk == d - 1:
                rk_dm1_seen += 1
                assert lam_formula == ((-1) ** (d - 1)) * (2 ** (d * (d - 1) // 2))

            # Verify (M * chi)[i] == lam_formula * chi[i] for ALL rows i in 0..N-1 (exact int!)
            # Note: since M is Cayley, row 0 gives lambda_W, and we verify ALL rows i=0..N-1!
            for i in range(N):
                val = sum(chi[j] for j in row_ones[i])
                assert val == lam_formula * chi[i], (
                    f"Eigenvector mismatch at d={d}, W={wi}, row={i}: {val} != {lam_formula * chi[i]}"
                )

        assert gl_seen == gl_order(d, 2)
        expected_dm1 = (2**d - 1) * (gl_order(d, 2) // (2 ** (d - 1)))
        assert rk_dm1_seen == expected_dm1
        print(
            f"[OK] Check 2/3 (dense exact): (d={d}, p={p}, N={N}, w={w}) "
            f"A*B==M, rho(1/2)={rho_exact}==r*N, ALL {N} exact eigenvectors verified "
            f"(|GL|={gl_seen}, rk={d-1}: {rk_dm1_seen})."
        )
    else:
        print(
            f"[OK] Check 2 (dense exact): (d={d}, p={p}, N={N}, w={w}) "
            f"A*B==M, rho(1/2)={rho_exact}==r*N verified."
        )


def verify_counterexample_inequalities() -> None:
    """Verify exact integer counterexample inequalities (6th powers, zero floats)."""
    # 1. Primary witness: d = 11, p = 2, N = 2^121 (using ONLY W in GL_11(F_2))
    d = 11
    N_11 = 2 ** (d * d)
    r_11 = subspace_count(d, 2)
    gl_11 = gl_order(d, 2)
    assert r_11 == 8933488744
    assert gl_11 == 768105432118265670534631586896281600

    # ||M_{11,2}||_{S_{6/5}}^6 >= |GL_{11}(F_2)|^5 * (2^55)^6 = |GL_{11}(F_2)|^5 * 2^330
    # S_{R, 1/2}(M_{11,2})^6   <= (r(11, 2) * 2^121)^6       = r(11, 2)^6 * 2^726
    lhs_full = (gl_11**5) * (2 ** (3 * d * (d - 1)))
    rhs_full = (r_11 * N_11) ** 6
    assert lhs_full > rhs_full, "Primary counterexample M_{11,2} failed!"
    assert lhs_full > 3 * rhs_full, "Expected ratio^6 > 3 for M_{11,2}!"
    # Reduced form dividing out 2^330:
    assert gl_11**5 > (r_11**6) * (2 ** (3 * d * (d + 1)))
    assert gl_11**5 > 3 * (r_11**6) * (2 ** (3 * d * (d + 1)))
    print(
        f"[OK] Check 4a (PRIMARY WITNESS M_{{11,2}}, N=2^121, pure GL_11): "
        f"|GL_11|^5 > 3 * r(11,2)^6 * 2^396  (exact integer quotient = {lhs_full // rhs_full} >= 3)."
    )

    # 2. Smaller witness: d = 10, p = 2, N = 2^100 (using ranks 9 and 10, both |lambda| = 2^45)
    d10 = 10
    r_10 = subspace_count(d10, 2)
    gl_10 = gl_order(d10, 2)
    assert gl_10 % (2 ** (d10 - 1)) == 0
    rk9_10 = (2**d10 - 1) * (gl_10 // (2 ** (d10 - 1)))
    K_10 = gl_10 + rk9_10
    lhs_10 = (K_10**5) * (2 ** (3 * d10 * (d10 - 1)))
    rhs_10 = (r_10 * (2 ** (d10 * d10))) ** 6
    assert lhs_10 > rhs_10, "Witness M_{10,2} failed!"
    assert lhs_10 > 4 * rhs_10
    print(
        f"[OK] Check 4b (SMALLER WITNESS M_{{10,2}}, N=2^100, ranks 9 & 10): "
        f"K_10^5 * 2^270 > 4 * (r(10,2) * 2^100)^6  (exact integer quotient = {lhs_10 // rhs_10} >= 4)."
    )

    # 3. Full wire-size S_R(M) refutation at d = 11 (ranks 10 & 11) and d = 12 (pure GL_12)
    assert gl_11 % (2 ** (d - 1)) == 0
    K_11 = gl_11 + (2**d - 1) * (gl_11 // (2 ** (d - 1)))
    lhs_11_k = (K_11**5) * (2 ** (3 * d * (d - 1)))
    rhs_11_wire = (2 * r_11 * N_11) ** 6
    assert lhs_11_k > rhs_11_wire
    print(
        f"[OK] Check 4c (WIRE-SIZE WITNESS M_{{11,2}}, ranks 10 & 11): "
        f"||M_{{11,2}}||_{{S_{{6/5}}}}^6 > (2 * r(11,2) * 2^121)^6  (exact quotient = {lhs_11_k // rhs_11_wire})."
    )

    d12 = 12
    r_12 = subspace_count(d12, 2)
    gl_12 = gl_order(d12, 2)
    lhs_12 = (gl_12**5) * (2 ** (3 * d12 * (d12 - 1)))
    rhs_12_wire = (2 * r_12 * (2 ** (d12 * d12))) ** 6
    assert lhs_12 > 16 * rhs_12_wire
    print(
        f"[OK] Check 4d (WIRE-SIZE WITNESS M_{{12,2}}, pure GL_12): "
        f"||M_{{12,2}}||_{{S_{{6/5}}}}^6 > 16 * (2 * r(12,2) * 2^144)^6  (exact quotient = {lhs_12 // rhs_12_wire})."
    )

    # 4. Odd-prime witness: d = 7, p = 5, N = 5^49 (pure GL_7(F_5))
    d7, p5 = 7, 5
    r_75 = subspace_count(d7, p5)
    gl_75 = gl_order(d7, p5)
    lhs_75 = gl_75**5
    rhs_75 = (r_75**6) * (p5 ** (3 * d7 * (d7 + 1)))
    assert lhs_75 > rhs_75
    print(
        f"[OK] Check 4e (ODD-PRIME WITNESS M_{{7,5}}, N=5^49, pure GL_7): "
        f"|GL_7(F_5)|^5 > r(7,5)^6 * 5^168  (exact quotient = {lhs_75 // rhs_75})."
    )


def main() -> None:
    try:
        verify_q_binomial_identities()
        verify_dense_case(2, 2)
        verify_dense_case(2, 3)
        verify_dense_case(3, 2)
        verify_counterexample_inequalities()
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
    print("PASS")


if __name__ == "__main__":
    main()
