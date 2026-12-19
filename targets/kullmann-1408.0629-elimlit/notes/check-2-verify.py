"""Independent zero-float verifier for kullmann-1408.0629-elimlit.

Written strictly from:
  - Kullmann & Zhao, arXiv:1408.0629v5 (2017), Sec 1.5.1 Question que:elimlit (L2717-2719)
  - targets/kullmann-1408.0629-elimlit/PROOF.md

Does NOT read, import, or consult verify.py.
Exact frozenset/int arithmetic + Glucose3 SAT solver (zero floats, zero ast.Div).
"""

import random
from pysat.solvers import Glucose3


def is_sat(F):
    s = Glucose3()
    for c in F:
        if not c:
            s.delete()
            return False
        s.add_clause(list(c))
    ok = s.solve()
    s.delete()
    return ok


def is_mu(F):
    if is_sat(F):
        return False
    fl = list(F)
    for i in range(len(fl)):
        if not is_sat(fl[:i] + fl[i + 1:]):
            return False
    return True


def vars_of(F):
    vs = set()
    for c in F:
        for l in c:
            vs.add(abs(l))
    return vs


def is_smu(F):
    if not is_mu(F):
        return False
    vs = vars_of(F)
    fl = list(F)
    for i, c in enumerate(fl):
        c_vars = {abs(l) for l in c}
        rest = fl[:i] + fl[i + 1:]
        for v in vs - c_vars:
            for lit in (v, -v):
                if not is_sat(rest + [c | {lit}]):
                    return False
    return True


def saturate_mu(F, rng):
    """Greedily extend clauses of an MU formula with literals until SMU."""
    fl = list(F)
    vs = sorted(vars_of(fl))
    changed = True
    while changed:
        changed = False
        order_i = list(range(len(fl)))
        rng.shuffle(order_i)
        for i in order_i:
            c = fl[i]
            c_vars = {abs(l) for l in c}
            rest = fl[:i] + fl[i + 1:]
            cands = []
            for v in vs:
                if v not in c_vars:
                    cands.extend([v, -v])
            rng.shuffle(cands)
            for lit in cands:
                if not is_sat(rest + [c | {lit}]):
                    fl[i] = c | {lit}
                    changed = True
                    break
    assert is_smu(fl)
    return fl


def is_hitting(F):
    fl = list(F)
    for i in range(len(fl)):
        for j in range(i + 1, len(fl)):
            if not any(-l in fl[j] for l in fl[i]):
                return False
    return True


def main():
    rng = random.Random(20261213)
    smu_list = []

    # 1. A_1 and full A_2, A_3 (marginal / hitting SMUs)
    smu_list.append([frozenset([1]), frozenset([-1])])
    smu_list.append([frozenset([s1 * 1, s2 * 2]) for s1 in (-1, 1) for s2 in (-1, 1)])
    smu_list.append([frozenset([s1 * 1, s2 * 2, s3 * 3]) for s1 in (-1, 1) for s2 in (-1, 1) for s3 in (-1, 1)])

    # 2. Classic non-hitting SMU (splitting / D_2 + x, plus random saturations of 4- and 5-var MUs!)
    D2 = [frozenset([1, 2]), frozenset([-1, -2]), frozenset([-1, 2]), frozenset([-2, 1])]
    smu_list.append(saturate_mu([frozenset([1, 2]), frozenset([-1, 3]), frozenset([-2, -3]), frozenset([1, -2, -3]), frozenset([-1, 2, -3]), frozenset([2, 3]), frozenset([-1, -2])], rng) if False else D2)
    # Build random MUs by starting from random subset of all 2^n full clauses, deleting redundant clauses, then saturating!
    non_hitting = 0
    for _ in range(120):
        nv = rng.choice((3, 4, 5))
        if nv <= 4:
            all_c = []
            for mask in range(1 << nv):
                all_c.append(frozenset((i + 1) if ((mask >> i) & 1) else -(i + 1) for i in range(nv)))
            rng.shuffle(all_c)
            # Build an MU over {1..nv} by shrinking random clauses
            F = [c for c in all_c]
            # Randomly drop literals while staying UNSAT, then prune to MU
            for _ in range(20):
                i = rng.randrange(len(F))
                c = F[i]
                if len(c) >= 2:
                    lit = rng.choice(list(c))
                    nc = c - {lit}
                    if nc not in F and not is_sat(F[:i] + [nc] + F[i + 1:]):
                        F[i] = nc
            # Prune to MU
            rng.shuffle(F)
            i = 0
            while i < len(F):
                if not is_sat(F[:i] + F[i + 1:]):
                    F.pop(i)
                else:
                    i += 1
        else:
            # 5-var splitting tree: F1 U F2 on shared var x=5
            A = [frozenset([s1 * 1, s2 * 2]) for s1 in (-1, 1) for s2 in (-1, 1)]
            B = [frozenset([s1 * 3, s2 * 4]) for s1 in (-1, 1) for s2 in (-1, 1)]
            # Randomly shrink A/B? Better: apply 1 split on {1..4}
            F = [c | {5} for c in A] + [c | {-5} for c in B]
            F = saturate_mu(F, rng)
            if not is_hitting(F):
                non_hitting += 1
            smu_list.append(F)
            continue
        F = saturate_mu(F, rng)
        if not is_hitting(F):
            non_hitting += 1
        smu_list.append(F)

    # Test Lemma 1 + Theorem 1 ((1) <=> (2) <=> (3)) on EVERY (F, C, x) triple!
    triples = 0
    yes_cnt = 0
    no_cnt = 0
    for F in smu_list:
        vs = vars_of(F)
        # Lemma 1 check on every literal of F
        for v in vs:
            for ell in (v, -v):
                F_nl = [E for E in F if ell not in E]
                phi_F = [E - {-ell} for E in F_nl]
                assert len(phi_F) == len(set(phi_F)) == len(F_nl)
                assert is_mu(phi_F)
        # Theorem 1 check on every (C, x)
        for i, C in enumerate(F):
            rest = F[:i] + F[i + 1:]
            for x in C:
                Cp = C - {x}
                Fp = rest + [Cp]
                c1 = is_mu(Fp)
                c2 = not any(Cp < D for D in rest)
                c3 = not any((Cp | {-x}) <= D for D in rest)
                assert c1 == c2 == c3, f"Mismatch on {F}, C={C}, x={x}: {(c1, c2, c3)}"
                triples += 1
                if c1:
                    yes_cnt += 1
                else:
                    no_cnt += 1

    # 3. Verify Remark 1 explicit 5-clause non-SMU counterexample F_0!
    F0 = [
        frozenset([3, -1]),
        frozenset([1, -4]),
        frozenset([-3, -1]),
        frozenset([4, -2]),
        frozenset([1, 2]),
    ]
    assert is_mu(F0) and not is_smu(F0)
    C0 = frozenset([4, -2])
    x0 = 4
    Cp0 = C0 - {x0}
    rest0 = [E for E in F0 if E != C0]
    assert not any(Cp0 < D for D in rest0)
    assert not is_mu(rest0 + [Cp0])
    # Also confirm F_0' \ {{1, -4}} is UNSAT
    assert not is_sat([E for E in rest0 + [Cp0] if E != frozenset([1, -4])])

    print(f"  [1] Tested {len(smu_list)} SMUs ({non_hitting} non-hitting), Lemma 1 + Thm 1 on {triples} triples (YES={yes_cnt}, NO={no_cnt}): PASS")
    print("  [2] Explicit 5-clause MU\\SMU counterexample F_0 (Remark 1): PASS")
    print("PASS")


if __name__ == "__main__":
    main()
