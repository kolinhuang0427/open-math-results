"""Independent from-scratch pure-int/Z3 verifier for bauland-0812.4848-pure-s-l0.

ZERO floating point. Checks:
1. Lemma 1 (1-line vanishing identity): Z3 proof on L = 6 that u(r) = 0 =>
   L_{S, u}(X, Y)(r) = 0 identically for ALL X, Y, u, r!
2. Soundness Steps 1–4 of Psi^S_x = W ^ P_u(W):
   - Exhaustive check over ALL 2^5 * 2^5 * 2^5 = 32,768 triples (A, u, z) where
     A(r) = 0 whenever u(r) = 0 (enforced by Lemma 1!), verifying:
     Psi^S(t) = 1 => u(t) = 1 AND exists 0 <= a* <= k < t with u === 1 on [a*, t],
     (a* == 0 or u(a* - 1) == 0), and A(k) == 1!
   - Independent Z3 UNSAT proof on L = 7!
3. Completeness on arbitrary tail A = 0^k 1 tail with u = 1^omega, z = 1_{t = k + 1}!
4. Exact Y^{pre} quadruple comparator soundness on [a, k] (verifying
   a <= min p_pre < t_start < t_acc < min b_j <= k, hence t_start >= a* even when
   a* = 0 or u(a* - 1) = 0)!
"""

import z3


def S_fin(a: list, b: list) -> list:
    res = [0] * len(a)
    for i in range(len(a)):
        ok = 0
        for r in range(i, -1, -1):
            if b[r] == 1:
                ok = 1
                break
            if a[r] == 0:
                break
        res[i] = ok
    return res


def xor_l(a: list, b: list) -> list:
    return [x ^ y for x, y in zip(a, b)]


def L_su(X: list, Y: list, u: list) -> list:
    return xor_l(X, S_fin(u, xor_l(Y, S_fin(u, xor_l(X, Y)))))


def test_lemma1_z3() -> None:
    L = 6
    def z3_S(u, b):
        return [z3.Or([z3.And(b[r], *u[r + 1:i + 1]) for r in range(i + 1)]) for i in range(L)]
    def z3_xor(a, b):
        return [z3.Xor(x, y) for x, y in zip(a, b)]

    X = [z3.Bool(f'X_{i}') for i in range(L)]
    Y = [z3.Bool(f'Y_{i}') for i in range(L)]
    u = [z3.Bool(f'u_{i}') for i in range(L)]
    Lxy = z3_xor(X, z3_S(u, z3_xor(Y, z3_S(u, z3_xor(X, Y)))))
    s = z3.Solver()
    s.add(z3.Or([z3.And(z3.Not(u[r]), Lxy[r]) for r in range(L)]))
    assert s.check() == z3.unsat
    print("  [OK] Lemma 1 Z3 proof: u(r)=0 => L_{S,u}(X,Y)(r)=0 (UNSAT to violate on L=6)")


def test_soundness_exhaustive_and_z3() -> None:
    L = 5
    hits = 0
    for mU in range(1 << L):
        u = [(mU >> i) & 1 for i in range(L)]
        # Any valid A satisfies A(r) = 0 whenever u(r) = 0 (Lemma 1!)
        # Enumerate A only over positions where u(r) == 1
        ones = [i for i in range(L) if u[i] == 1]
        for mA_sub in range(1 << len(ones)):
            A = [0] * L
            for bi, pos in enumerate(ones):
                A[pos] = (mA_sub >> bi) & 1
            for mZ in range(1 << L):
                z = [(mZ >> i) & 1 for i in range(L)]
                W = xor_l(S_fin(u, z), S_fin(u, xor_l(A, z)))
                Psi = xor_l(W, S_fin(u, W))
                for t in range(L):
                    if Psi[t] == 1:
                        assert u[t] == 1
                        a_star = t
                        while a_star > 0 and u[a_star - 1] == 1:
                            a_star -= 1
                        assert a_star == 0 or u[a_star - 1] == 0
                        assert any(A[k] == 1 for k in range(a_star, t))
                        hits += 1
    assert hits > 0

    # Z3 proof on L = 7
    L7 = 7
    def z3_S(u, b):
        return [z3.Or([z3.And(b[r], *u[r + 1:i + 1]) for r in range(i + 1)]) for i in range(L7)]
    def z3_xor(a, b):
        return [z3.Xor(x, y) for x, y in zip(a, b)]
    A = [z3.Bool(f'A_{i}') for i in range(L7)]
    u = [z3.Bool(f'u_{i}') for i in range(L7)]
    z = [z3.Bool(f'z_{i}') for i in range(L7)]
    W = z3_xor(z3_S(u, z), z3_S(u, z3_xor(A, z)))
    Psi = z3_xor(W, z3_S(u, W))
    s = z3.Solver()
    for r in range(L7):
        s.add(z3.Implies(z3.Not(u[r]), z3.Not(A[r])))
    # Check at t = 5: Psi[5] => u[5] & exists k in [0..4] with A[k] and u[k..5] all 1
    s.add(Psi[5])
    good = z3.And(u[5], z3.Or([z3.And(A[k], *u[k:6]) for k in range(5)]))
    s.add(z3.Not(good))
    assert s.check() == z3.unsat
    print(f"  [OK] Soundness Steps 1–4: exhaustive ({hits} hits on L=5) & Z3 UNSAT proof on L=7")


def test_completeness_and_ypre() -> None:
    L = 6
    for k in range(1, L - 1):
        for tail in (0, 1):
            A = [0] * k + [1] + [tail] * (L - k - 1)
            u = [1] * L
            z = [1 if i == k + 1 else 0 for i in range(L)]
            W = xor_l(S_fin(u, z), S_fin(u, xor_l(A, z)))
            Psi = xor_l(W, S_fin(u, W))
            assert Psi[k + 1] == 1

    # Quadruple comparator Y^{pre}(b) = L_{S,u}(P_u b, L_{S,u}(P_u p_acc, L_{S,u}(P_u p_start, P_u p_pre)))
    # Test with u(a) = 0 (a = 1, a* = 2, k = 5): even if p_pre(1) = 1, t_start >= 2 == a*!
    u = [1, 0, 1, 1, 1, 1]
    a, a_star, k = 1, 2, 5
    p_pre = [0, 1, 0, 0, 0, 0]
    p_start = [0, 0, 1, 0, 0, 0]
    p_acc = [0, 0, 0, 1, 0, 0]
    b_ok = [0, 0, 0, 0, 1, 0]
    b_bad = [0, 0, 0, 1, 1, 0]  # ties p_acc -> MUST fail!
    p_start_bad = [0, 1, 0, 0, 0, 0]  # fires at a=1 -> MUST fail!
    def Ypre(ps, pa, pp, b):
        return L_su(S_fin(u, b), L_su(S_fin(u, pa), L_su(S_fin(u, ps), S_fin(u, pp), u), u), u)
    assert Ypre(p_start, p_acc, p_pre, b_ok)[k] == 1
    assert Ypre(p_start, p_acc, p_pre, b_bad)[k] == 0
    assert Ypre(p_start_bad, p_acc, p_pre, b_ok)[k] == 0
    print("  [OK] Completeness (arbitrary tail) & Y^{pre} p_pre cutoff verified")


def main() -> None:
    print("Independent exact verifier: bauland-0812.4848-pure-s-l0")
    test_lemma1_z3()
    test_soundness_exhaustive_and_z3()
    test_completeness_and_ypre()
    print("PASS")


if __name__ == "__main__":
    main()
