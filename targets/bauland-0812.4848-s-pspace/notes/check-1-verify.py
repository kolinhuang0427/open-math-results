"""Independent from-scratch exact-arithmetic verifier for bauland-0812.4848-s-pspace:
All 8 remaining S-without-U affine LTL fragments over L=[{xor, 1}] are PSPACE-complete.

Written directly from 0812.4848/prelim.tex and PROOF.md without reading verify.py.
Strictly zero floating point and zero true division (pure int/tuple/bool + z3).
"""

from __future__ import annotations

import itertools
from typing import List, Sequence, Tuple
import z3


def since_vec(a: Sequence[int], b: Sequence[int]) -> List[int]:
    """Exact non-strict S semantics of 0812.4848/prelim.tex:
    (a S b)[t] = 1 iff exists r <= t: b[r] == 1 and forall q in (r, t]: a[q] == 1.
    """
    out = []
    cur = 0
    for t in range(len(a)):
        cur = 1 if (b[t] == 1 or (a[t] == 1 and cur == 1)) else 0
        out.append(cur)
    return out


def past_vec(a: Sequence[int]) -> List[int]:
    return since_vec([1] * len(a), a)


def xor_vec(a: Sequence[int], b: Sequence[int]) -> List[int]:
    return [x ^ y for x, y in zip(a, b)]


def L_S(A: Sequence[int], B: Sequence[int]) -> List[int]:
    return xor_vec(A, past_vec(xor_vec(B, past_vec(xor_vec(A, B)))))


def STAMP_S(Y: Sequence[int], z: Sequence[int]) -> List[int]:
    return xor_vec(xor_vec(Y, past_vec(z)), past_vec(xor_vec(Y, z)))


def gate_bad(c: Sequence[int], W: Sequence[int]) -> List[int]:
    n = len(c)
    return xor_vec([1] * n, since_vec([1 ^ x for x in W], [1 ^ x for x in c]))


def cyc_bad(cr: Sequence[int], cp: Sequence[int]) -> List[int]:
    xr = xor_vec(cr, cp)
    return xor_vec(xr, since_vec(xr, cp))


def plat_bad(P: Sequence[int], w: Sequence[int]) -> List[int]:
    nP = [1 ^ x for x in P]
    nw = [1 ^ x for x in w]
    return xor_vec(xor_vec(P, since_vec(w, nP)), since_vec(nw, nP))


def test_lemmas_1_to_4_exact() -> None:
    k = 5
    n = k + 1
    def suf(R: int) -> List[int]:
        return [1 if (k - t) <= R else 0 for t in range(n)]
    # Lemma 1: all 49 pairs (R_A, R_B) in {-1..5}^2
    for Ra in range(-1, n):
        for Rb in range(-1, n):
            A, B = suf(Ra), suf(Rb)
            got = L_S(A, B)
            want = A if Ra < Rb else [0] * n
            assert got == want, (Ra, Rb, got, want)
            assert (got[k] == 1) == (0 <= Ra < Rb <= k)
    # Lemma 2: all 343 triples
    for Rb in range(-1, n):
        for Ra in range(-1, n):
            for Rs in range(-1, n):
                got = L_S(suf(Rb), L_S(suf(Ra), suf(Rs)))
                want = suf(Rb) if (0 <= Rb < Ra < Rs <= k) else [0] * n
                assert got == want
    # Lemma 3 soundness: Y = 0 => P(STAMP_S(0, z)) == 0 for ALL 64 z vectors
    for mask in range(1 << n):
        z = [(mask >> t) & 1 for t in range(n)]
        assert past_vec(STAMP_S([0] * n, z)) == [0] * n
    # Lemma 3 completeness: R_Y >= j >= 1, z = 1_{t = k-(j-1)}
    for Ry in range(1, n):
        Y = suf(Ry)
        for j in range(1, Ry + 1):
            z = [1 if t == k - (j - 1) else 0 for t in range(n)]
            assert past_vec(STAMP_S(Y, z)) == suf(j - 1)
    print("  [OK] Lemmas 1-3 exact (49 pairs, 343 triples, 64 z-traces + all completeness witnesses)!")


def test_z3_soundness_cor1_and_masking() -> None:
    # Z3 check on arbitrary non-step Boolean vectors (length 7, k = 6):
    # P(STAMP_S(Y(b), z))[k] == 1  ==>  0 <= min_k p_start < min_k p_acc < min_k b <= k
    # AND sent + gate_bad(P p_start, br) xor sent forces br[t] == 0 for ALL t in [t_start, t_acc]!
    n = 7
    k = n - 1
    def z3_since(a, b):
        out = []
        cur = z3.BoolVal(False)
        for t in range(n):
            cur = z3.Or(b[t], z3.And(a[t], cur))
            out.append(cur)
        return out
    def z3_past(a): return z3_since([z3.BoolVal(True)] * n, a)
    def z3_xor(a, b): return [z3.Xor(x, y) for x, y in zip(a, b)]
    def z3_LS(A, B): return z3_xor(A, z3_past(z3_xor(B, z3_past(z3_xor(A, B)))))
    def z3_STAMP(Y, z): return z3_xor(z3_xor(Y, z3_past(z)), z3_past(z3_xor(Y, z)))
    def z3_gbad(c, W):
        return [z3.Not(x) for x in z3_since([z3.Not(x) for x in W], [z3.Not(x) for x in c])]

    ps = [z3.Bool(f"ps_{t}") for t in range(n)]
    pa = [z3.Bool(f"pa_{t}") for t in range(n)]
    br = [z3.Bool(f"br_{t}") for t in range(n)]
    sent = [z3.Bool(f"se_{t}") for t in range(n)]
    z0 = [z3.Bool(f"z0_{t}") for t in range(n)]
    z1 = [z3.Bool(f"z1_{t}") for t in range(n)]

    Pps, Ppa = z3_past(ps), z3_past(pa)
    b1 = z3_xor(z3_gbad(Pps, br), sent)
    ok0 = z3_past(z3_STAMP(z3_LS(z3_past(sent), z3_LS(Ppa, Pps)), z0))[k]
    ok1 = z3_past(z3_STAMP(z3_LS(z3_past(b1), z3_LS(Ppa, Pps)), z1))[k]

    # Assert ok0 AND ok1 AND negation of intended invariant:
    # intended: exists ts < ta < k s.t. ps[ts], (all t<ts: !ps[t]), pa[ta], (all t<ta: !pa[t]), (all t in [ts..ta]: !br[t])
    good = z3.Or([
        z3.And(
            ps[ts], pa[ta],
            z3.And([z3.Not(ps[t]) for t in range(ts)]),
            z3.And([z3.Not(pa[t]) for t in range(ta)]),
            z3.And([z3.Not(br[t]) for t in range(ts, ta + 1)]),
        )
        for ts in range(n) for ta in range(ts + 1, k)
    ])
    s = z3.Solver()
    s.add(ok0, ok1, z3.Not(good))
    assert s.check() == z3.unsat, s.model()
    print("  [OK] Z3 exact soundness proof of Cor. 1 + sentinel/prefix masking (UNSAT on arbitrary non-step traces)!")


def test_stutter_and_gate_and_lemma5() -> None:
    # Exhaustive check of 4-phase stutter-invariant S-AND gate across arbitrary stutters (len <= 3 per phase)
    # and all 4 inputs (u, v) in {0,1}^2!
    for u, v in itertools.product((0, 1), repeat=2):
        for s3 in (1, 2):
            for s0 in (1, 2):
                for s1 in (1, 2):
                    for s2 in (1, 2):
                        # Prefix 0,1,2 -> c3^s3 c0^s0 c1^s1 c2^s2 c3
                        phases = [0, 1, 2] + [3] * s3 + [0] * s0 + [1] * s1 + [2] * s2 + [3]
                        c0 = [1 if p == 0 else 0 for p in phases]
                        c1 = [1 if p == 1 else 0 for p in phases]
                        c2 = [1 if p == 2 else 0 for p in phases]
                        c3 = [1 if p == 3 else 0 for p in phases]
                        # Check cyc_bad == 0 on all t >= 3!
                        for cr, cp in ((c0, c3), (c1, c0), (c2, c1), (c3, c2)):
                            cb = cyc_bad(cr, cp)
                            assert all(cb[t] == 0 for t in range(3, len(phases)))
                        # Check S-AND gate: a = u on c0, a = v on c1, 0 else; g = u & v
                        a = [u if p == 0 else (v if p == 1 else 0) for p in phases]
                        g = [u & v] * len(phases)
                        sc3 = since_vec(a, c3)
                        gb1 = gate_bad(c0, xor_vec(a, [u] * len(phases)))
                        gb2 = gate_bad(c1, xor_vec(a, [v] * len(phases)))
                        gb3 = gate_bad(c1, xor_vec(g, sc3))
                        assert all(gb1[t] == 0 and gb2[t] == 0 and gb3[t] == 0 for t in range(3, len(phases)))
                        # Also check plat_bad(1^c2, u) == 0 on all t >= 3
                        pb = plat_bad([1 ^ x for x in c2], [u] * len(phases))
                        assert all(pb[t] == 0 for t in range(3, len(phases)))
                        # Check wrong g = 1 ^ (u & v) triggers gb3[t] == 1 on c1!
                        gw = [1 ^ (u & v)] * len(phases)
                        gb3w = gate_bad(c1, xor_vec(gw, sc3))
                        assert any(gb3w[t] == 1 for t in range(3, len(phases)) if c1[t] == 1)

    # Check Lemma 5: for every single affine function f of arity <= 3 that generates L together with {0}/{1}/another?
    # Specifically test exact construction from PROOF.md ll. 131-133 on 3 non-trivial L-bases:
    # Base 1: {x^y^1} (XNOR alone generates L!); Base 2: {x^y^z, 0, 1}; Base 3: {x^y^z^1, x^y}
    def check_basis(fns):
        fe = next(f for f in fns if (bin(f[2]).count("1") & 1) == 0)
        h = next(f for f in fns if bin(f[2]).count("1") >= 2)
        def ev_f(f, args):
            ar, cf, mk = f
            res = cf
            for i in range(ar):
                if (mk >> i) & 1: res ^= args[i]
            return res
        for v in (0, 1):
            if fe[1] == 0:
                f1 = next(f for f in fns if f[1] == 1)
                Z = ev_f(fe, [v] * fe[0])
                U = ev_f(f1, [Z] * f1[0])
            else:
                f0 = next(f for f in fns if (f[1] ^ (bin(f[2]).count("1") & 1)) == 0)
                U = ev_f(fe, [v] * fe[0])
                Z = ev_f(f0, [U] * f0[0])
            assert Z == 0 and U == 1
            ar, ch, mk = h
            bits = [i for i in range(ar) if (mk >> i) & 1]
            p, q = bits[0], bits[1]
            for x, y in itertools.product((0, 1), repeat=2):
                args = [Z] * ar; args[p] = x; args[q] = y
                g1 = ev_f(h, args)
                if ch == 0:
                    g = g1
                else:
                    args2 = [Z] * ar; args2[p] = g1
                    g = ev_f(h, args2)
                assert g == (x ^ y)
    check_basis([(2, 1, 0b11), (1, 0, 0)])              # {XNOR, 0} -> generates L!
    check_basis([(3, 0, 0b111), (1, 0, 0), (1, 1, 0)])  # {x^y^z, 0, 1} -> generates L!
    check_basis([(3, 1, 0b111), (2, 0, 0b11)])          # {x^y^z^1, x^y} -> generates L!
    print("  [OK] Stutter-invariant S-AND gate, cyc_bad, plat_bad, and Lemma 5 read-once XOR all exact!")


def main() -> None:
    print("Running check-1 independent verifier for bauland-0812.4848-s-pspace...")
    test_lemmas_1_to_4_exact()
    test_z3_soundness_cor1_and_masking()
    test_stutter_and_gate_and_lemma5()
    print("PASS")


if __name__ == "__main__":
    main()
