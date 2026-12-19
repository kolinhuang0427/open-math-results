r"""Zero-float, zero-Div standalone verifier for targets/kullmann-1408.0629-elimlit.

Checks Theorem 1 of PROOF.md (refuting Question que:elimlit Part 1 of arXiv:1408.0629v5):
for every F in SMU, C in F, x in C, letting C' = C \ {x} and F' = (F \ {C}) u {C'}:
  (1) F' in MU  <==>  (2) no D in F \ {C} has C' < D  <==>  (3) no D in F \ {C} has C' u {-x} <= D.

Also checks Lemma 1 (saturation splitting), the |C| = 1 edge case A_1, the 2-line reproof
of marginal SMU <=> A(V), and the explicit 5-clause non-SMU MU counterexample F_0.
"""

import random
from pysat.solvers import Solver as SatSolver


def is_sat(cls):
    s = SatSolver(name="g4")
    for c in cls:
        s.add_clause(list(c))
    res = s.solve()
    s.delete()
    return res


def is_mu(cls):
    if is_sat(cls):
        return False
    for i in range(len(cls)):
        if not is_sat(cls[:i] + cls[i + 1 :]):
            return False
    return True


def is_smu(nv, cls):
    if not is_mu(cls):
        return False
    for i, c in enumerate(cls):
        for v in range(1, nv + 1):
            for lit in (v, -v):
                if lit in c or -lit in c:
                    continue
                if not is_sat(cls[:i] + [c | {lit}] + cls[i + 1 :]):
                    return False
    return True


def is_hitting(cls):
    for i in range(len(cls)):
        for j in range(i + 1, len(cls)):
            if not any(-lit in cls[j] for lit in cls[i]):
                return False
    return True


def apply_lit(cls, lit):
    return [c - {-lit} for c in cls if lit not in c]


def saturate_mu(nv, cls, rng):
    cur = [set(c) for c in cls]
    changed = True
    while changed:
        changed = False
        idxs = list(range(len(cur)))
        rng.shuffle(idxs)
        for i in idxs:
            cands = [
                lit
                for v in range(1, nv + 1)
                for lit in (v, -v)
                if lit not in cur[i] and -lit not in cur[i]
            ]
            rng.shuffle(cands)
            for lit in cands:
                cur[i].add(lit)
                if is_sat(cur):
                    cur[i].remove(lit)
                else:
                    changed = True
    return [frozenset(c) for c in cur]


def full_clauses(nv):
    out = []
    for mask in range(1 << nv):
        out.append(frozenset((v + 1) if (mask & (1 << v)) else -(v + 1) for v in range(nv)))
    return out


def check_smu_instance(nv, smu, stats):
    assert is_smu(nv, smu)
    stats["smu"] += 1
    if not is_hitting(smu):
        stats["nonhit"] += 1

    # Verify Lemma 1 (bijection + MU) for every literal of every variable in var(F)
    used_vars = sorted({abs(lit) for c in smu for lit in c})
    for v in used_vars:
        for lit in (v, -v):
            f_neg = [c for c in smu if lit not in c]
            phi_f = apply_lit(smu, lit)
            assert len(set(phi_f)) == len(f_neg), "Lemma 1(1) bijection failed"
            assert is_mu(phi_f), "Lemma 1(2) MU failed"

    # Verify Theorem 1 (1) <=> (2) <=> (3) for every (C, x)
    all_blocked = True
    for i, c in enumerate(smu):
        for x in c:
            cp = c - {x}
            fp = smu[:i] + [cp] + smu[i + 1 :]
            # Deduplicate only if cp already present (note: cp cannot be in smu \ {c} since smu is MU)
            assert cp not in smu[:i] + smu[i + 1 :]
            c1 = is_mu(fp)
            c2 = not any(cp < d for j, d in enumerate(smu) if j != i)
            c3 = not any((cp | {-x}) <= d for j, d in enumerate(smu) if j != i)
            assert c1 == c2 == c3, f"FAIL: smu={smu}, c={c}, x={x}, (c1,c2,c3)={(c1,c2,c3)}"
            stats["triples"] += 1
            if c1:
                stats["yes"] += 1
                all_blocked = False
            else:
                stats["no"] += 1
                if any(len(d) - len(cp) >= 2 for j, d in enumerate(smu) if j != i and cp < d):
                    stats["no_gap2"] += 1

    # Check Corollary 3: marginal SMU iff A(used_vars)
    is_full = set(smu) == {
        frozenset(v if (m & (1 << idx)) else -v for idx, v in enumerate(used_vars))
        for m in range(1 << len(used_vars))
    }
    assert all_blocked == is_full


def main():
    rng = random.Random(20261213)
    stats = {"smu": 0, "nonhit": 0, "triples": 0, "yes": 0, "no": 0, "no_gap2": 0}

    # 1. Explicit edge cases: A_1 (|C| = 1), A_2, A_3
    for nv in (1, 2, 3):
        check_smu_instance(nv, full_clauses(nv), stats)

    # 2. Explicit non-hitting SMU from splitting A_2 with A_2' minus a literal? No, direct splits + saturations
    pool = []
    for nv in (3, 4, 5):
        for _ in range(250):
            k = 2 if nv == 3 else rng.choice([2, 3])
            m = nv * 3 + 3
            cls = list(
                {
                    frozenset(rng.choice([1, -1]) * v for v in rng.sample(range(1, nv + 1), k))
                    for _ in range(m)
                }
            )
            if is_sat(cls):
                continue
            rng.shuffle(cls)
            mu = []
            for i in range(len(cls)):
                if is_sat(mu + cls[i + 1 :]):
                    mu.append(cls[i])
            smu = saturate_mu(nv, mu, rng)
            check_smu_instance(nv, smu, stats)
            if not is_hitting(smu) and len(pool) < 10 and len(smu) <= 10:
                pool.append((nv, smu))

    # 3. Split combinations of non-hitting SMUs (up to 7 vars)
    a2 = full_clauses(2)
    for nv_a, a in pool[:6]:
        pv = nv_a + 1
        f = [c | {pv} for c in a] + [d | {-pv} for d in a2]
        check_smu_instance(pv, f, stats)

    # 4. Also test a 2-step split of two non-hitting SMUs (different variable sets overlapping)
    if len(pool) >= 2:
        nv1, s1 = pool[0]
        nv2, s2 = pool[1]
        pv = max(nv1, nv2) + 1
        f = [c | {pv} for c in s1] + [d | {-pv} for d in s2]
        check_smu_instance(pv, f, stats)

    # 5. Verify Remark 1 explicit 5-clause non-SMU counterexample F_0
    f0 = [
        frozenset({3, -1}),
        frozenset({1, -4}),
        frozenset({-3, -1}),
        frozenset({4, -2}),
        frozenset({1, 2}),
    ]
    assert is_mu(f0)
    assert not is_smu(4, f0)
    c_idx = 3
    c = f0[c_idx]
    assert c == frozenset({4, -2})
    cp = c - {4}
    assert cp == frozenset({-2})
    assert not any(cp < d for j, d in enumerate(f0) if j != c_idx)
    f0p = f0[:c_idx] + [cp] + f0[c_idx + 1 :]
    assert not is_sat(f0p)
    assert not is_mu(f0p)
    assert not is_sat(f0p[:1] + f0p[2:])  # removing {1, -4} leaves UNSAT!

    print(f"[PASS] {stats}")
    print("[PASS] Remark 1 explicit 5-clause non-SMU counterexample F_0 verified")
    print("ALL CHECKS PASS")


if __name__ == "__main__":
    main()
