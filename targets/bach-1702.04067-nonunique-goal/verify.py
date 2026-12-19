#!/usr/bin/env python3
"""Exact pure-stdlib verification of targets/bach-1702.04067-nonunique-goal/COUNTEREXAMPLE.md."""

import itertools


def all_partial_assignments(n: int):
    return list(itertools.product((0, 1, 2), repeat=n))  # 2 represents '*'


def has_certificate(f_vals, n: int, b) -> bool:
    seen = None
    choices = [(0, 1) if b[i] == 2 else (b[i],) for i in range(n)]
    for x in itertools.product(*choices):
        idx = 0
        for bit in x:
            idx = (idx << 1) | bit
        v = f_vals[idx]
        if seen is None:
            seen = v
        elif v != seen:
            return False
    return True


def verify_goal_function(f_vals, n: int, g_fn, Q: int):
    pas = all_partial_assignments(n)
    vals = {b: g_fn(b) for b in pas}
    for b, v in vals.items():
        assert isinstance(v, int) and 0 <= v <= Q
        if has_certificate(f_vals, n, b):
            assert v == Q, (b, v, Q)
        else:
            assert v < Q, (b, v, Q)
    # Monotonicity
    for b in pas:
        for i in range(n):
            if b[i] != 2:
                continue
            for l in (0, 1):
                bl = b[:i] + (l,) + b[i + 1 :]
                assert vals[bl] >= vals[b], (b, i, l)
    # Full submodularity over ALL pairs b' >= b (not only covering pairs)
    for b in pas:
        for bp in pas:
            if not all(b[t] == 2 or b[t] == bp[t] for t in range(n)):
                continue
            for i in range(n):
                if b[i] == 2 and bp[i] == 2:
                    for l in (0, 1):
                        bl = b[:i] + (l,) + b[i + 1 :]
                        bpl = bp[:i] + (l,) + bp[i + 1 :]
                        assert vals[bl] - vals[b] >= vals[bpl] - vals[bp], (b, bp, i, l)
    return vals


def f_main(x: int) -> int:
    x0, x1, x2 = (x >> 2) & 1, (x >> 1) & 1, x & 1
    return x0 & (x1 ^ x2)


def g_c(c: int):
    def g(b):
        b0, b1, b2 = b
        if b0 == 0 or (b1 != 2 and b2 != 2 and (b0 == 1 or b1 == b2)):
            return 4
        k = (b1 != 2) + (b2 != 2)
        if b0 == 2:
            if k == 0:
                return 0
            if k == 1:
                return 2
            return 3
        # b0 == 1 and k in {0, 1}
        return c if k == 0 else 3
    return g


def verify_main_counterexample():
    f_vals = [f_main(x) for x in range(8)]
    pas = all_partial_assignments(3)
    certs = [b for b in pas if has_certificate(f_vals, 3, b)]
    assert len(certs) == 15
    v1 = verify_goal_function(f_vals, 3, g_c(1), 4)
    v2 = verify_goal_function(f_vals, 3, g_c(2), 4)
    assert v1[(2, 2, 2)] == 0 and v2[(2, 2, 2)] == 0
    diffs = [b for b in pas if v1[b] != v2[b]]
    assert diffs == [(1, 2, 2)]
    assert v1[(1, 2, 2)] == 1 and v2[(1, 2, 2)] == 2

    # Check ALL 2^3 * 3! = 48 signed permutations preserving f fix (1, *, *)
    autos = 0
    for perm in itertools.permutations(range(3)):
        for neg in itertools.product((0, 1), repeat=3):
            def apply_x(x):
                bits = [(x >> 2) & 1, (x >> 1) & 1, x & 1]
                nb = [bits[perm[i]] ^ neg[i] for i in range(3)]
                return (nb[0] << 2) | (nb[1] << 1) | nb[2]
            if all(f_vals[apply_x(x)] == f_vals[x] for x in range(8)):
                autos += 1
                assert perm[0] == 0 and neg[0] == 0
    assert autos == 4  # {id, swap(1,2)} x {flip none, flip both 1 and 2}


def verify_no_goal_le_3():
    """Independently certify Gamma(f) = 4 and check n=2 uniqueness via Z3 if available."""
    try:
        import z3
    except ImportError:
        return "skipped (no z3)"

    def build(f_vals, n, prefix):
        pas = all_partial_assignments(n)
        idx = {b: i for i, b in enumerate(pas)}
        gs = [z3.Int(f"{prefix}_{i}") for i in range(len(pas))]
        Q = z3.Int(f"{prefix}_Q")
        cs = [Q >= 0]
        for i, b in enumerate(pas):
            cs.append(gs[i] >= 0)
            cs.append(gs[i] == Q if has_certificate(f_vals, n, b) else gs[i] <= Q - 1)
        for i, b in enumerate(pas):
            for k in range(n):
                if b[k] != 2:
                    continue
                for l in (0, 1):
                    bl = b[:k] + (l,) + b[k + 1 :]
                    cs.append(gs[idx[bl]] >= gs[i])
            for j in range(n):
                if b[j] != 2:
                    continue
                for jl in (0, 1):
                    bp = b[:j] + (jl,) + b[j + 1 :]
                    for k in range(n):
                        if k == j or b[k] != 2:
                            continue
                        for kl in (0, 1):
                            bk = b[:k] + (kl,) + b[k + 1 :]
                            bpk = bp[:k] + (kl,) + bp[k + 1 :]
                            cs.append(gs[idx[bk]] - gs[i] >= gs[idx[bpk]] - gs[idx[bp]])
        return Q, gs, cs

    # Confirm Gamma(f_main) >= 4
    f_vals = [f_main(x) for x in range(8)]
    s = z3.Solver()
    Q, _, cs = build(f_vals, 3, "m")
    s.add(cs)
    s.add(Q <= 3)
    assert s.check() == z3.unsat

    # Confirm remark: monotone read-once x0|(x1&x2) and symmetric EXACT2 also have non-unique optimal goal functions
    for name, fv in [
        ("x0|(x1&x2)", [1 if (((x >> 2) & 1) or (((x >> 1) & 1) and (x & 1))) else 0 for x in range(8)]),
        ("EXACT2", [1 if x.bit_count() == 2 else 0 for x in range(8)]),
    ]:
        opt = z3.Optimize()
        Q1, gs1, cs1 = build(fv, 3, "a")
        opt.add(cs1)
        opt.minimize(Q1)
        assert opt.check() == z3.sat
        m1 = opt.model()
        Qo = m1[Q1].as_long()
        g1v = [m1[v].as_long() for v in gs1]
        assert Qo == 4
        s2 = z3.Solver()
        Q2, gs2, cs2 = build(fv, 3, "b")
        s2.add(cs2)
        s2.add(Q2 == Qo)
        s2.add(z3.Or([gs2[i] != g1v[i] for i in range(len(gs2))]))
        assert s2.check() == z3.sat, name

    # Confirm ALL 16 Boolean functions on n = 2 have a UNIQUE optimal goal function
    for mask in range(16):
        fv = [(mask >> i) & 1 for i in range(4)]
        opt = z3.Optimize()
        Q1, gs1, cs1 = build(fv, 2, "u")
        opt.add(cs1)
        opt.minimize(Q1)
        assert opt.check() == z3.sat
        m1 = opt.model()
        Qo = m1[Q1].as_long()
        g1v = [m1[v].as_long() for v in gs1]
        s2 = z3.Solver()
        Q2, gs2, cs2 = build(fv, 2, "v")
        s2.add(cs2)
        s2.add(Q2 == Qo)
        s2.add(z3.Or([gs2[i] != g1v[i] for i in range(len(gs2))]))
        assert s2.check() == z3.unsat, mask
    return "Z3 confirmed Gamma(f)=4, monotone+symmetric n=3 non-unique, all 16 n=2 unique"


def main():
    verify_main_counterexample()
    msg = verify_no_goal_le_3()
    print(f"PASS: g_1 and g_2 verified (15 certs, diff={{(1,*,*)}}, 4 autos all fix (1,*,*)); {msg}")


if __name__ == "__main__":
    main()
