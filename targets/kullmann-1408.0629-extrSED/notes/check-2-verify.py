"""Independent zero-float verifier for kullmann-1408.0629-extrSED.

Written strictly from:
  - Kullmann & Zhao, arXiv:1408.0629v5 (2017), Sec 12 Question que:extrSED (L4072-4074)
    & thm:supminvdegk6 (L4447-4449) & def:surp (L2578-2583)
  - targets/kullmann-1408.0629-extrSED/PROOF.md

Does NOT read, import, or consult verify.py.
Exact int / frozenset truth-table checks (zero floats, zero ast.Div).
"""


def build_Fs(s):
    """F_s from PROOF.md L55 on variables {1, ..., 5+s}."""
    M12 = [frozenset([1, 2]), frozenset([-1, 2]), frozenset([1, -2])]
    chain = [
        frozenset([5 + j, -1, -2] + [-(5 + i) for i in range(1, j)])
        for j in range(1, s + 1)
    ]
    neg_prefix = [-1, -2] + [-(5 + i) for i in range(1, s + 1)]
    A3 = []
    for s3 in (-1, 1):
        for s4 in (-1, 1):
            for s5 in (-1, 1):
                A3.append(frozenset([s3 * 3, s4 * 4, s5 * 5] + neg_prefix))
    F = M12 + chain + A3
    return 5 + s, F


def check_Fs(s):
    n, F = build_Fs(s)
    assert len(F) == len(set(F)) == 11 + s
    assert len(F) - n == 6
    # Hitting (every pair clashes)
    for i in range(len(F)):
        for j in range(i + 1, len(F)):
            assert any(-l in F[j] for l in F[i]), f"s={s}: non-clashing {F[i]} vs {F[j]}"
    # Exact truth-table partition (each of 2^n assignments falsifies a UNIQUE clause; each clause falsified >= 1 time)
    fals_cnt = [0] * len(F)
    for mask in range(1 << n):
        hit = []
        for idx, C in enumerate(F):
            fals = True
            for lit in C:
                v = abs(lit) - 1
                val = (mask >> v) & 1
                if (lit > 0 and val == 1) or (lit < 0 and val == 0):
                    fals = False
                    break
            if fals:
                hit.append(idx)
        assert len(hit) == 1, f"s={s}: mask={mask} falsified {hit}"
        fals_cnt[hit[0]] += 1
    assert all(c >= 1 for c in fals_cnt)
    # Saturation check: hitting + UNSAT => SMU, double-check explicitly for s=0,1
    if s <= 1:
        for i, C in enumerate(F):
            cv = {abs(l) for l in C}
            for v in range(1, n + 1):
                if v in cv:
                    continue
                for lit in (v, -v):
                    # Must have a model of (F \ {C}) U {C U {lit}}
                    found = False
                    for mask in range(1 << n):
                        ok = True
                        for j, E in enumerate(F):
                            cl = (E | {lit}) if j == i else E
                            sat = any(((mask >> (abs(l) - 1)) & 1) == (1 if l > 0 else 0) for l in cl)
                            if not sat:
                                ok = False
                                break
                        if ok:
                            found = True
                            break
                    assert found, f"s={s}: NOT saturated at {C}, {lit}"
    # Literal & variable degrees
    ld = {}
    vd = {v: 0 for v in range(1, n + 1)}
    for C in F:
        for l in C:
            ld[l] = ld.get(l, 0) + 1
            vd[abs(l)] += 1
    assert min(vd.values()) == 8
    assert vd[1] == 11 + s and vd[2] == 11 + s
    assert vd[3] == vd[4] == vd[5] == 8
    for j in range(1, s + 1):
        assert vd[5 + j] == (s - j + 1) + 8
    if s == 0:
        assert all(c >= 2 for c in ld.values())  # nonsingular UHIT' / SMU' / MU'!
        assert ld[1] == ld[2] == 2 and ld[-1] == ld[-2] == 9
        for v in (3, 4, 5):
            assert ld[v] == ld[-v] == 4
    # VMU check: removing all clauses with v leaves SAT (subset of F minus >= 1 clause)
    for v in range(1, n + 1):
        sub = [C for C in F if v not in C and -v not in C]
        assert len(sub) < len(F)  # strictly smaller subset of MU => SAT!
    # Exact surp(F_s) over ALL 2^n - 1 nonempty subsets V'
    cvars = [{abs(l) for l in C} for C in F]
    best_surp = None
    best_U = None
    for mask in range(1, 1 << n):
        Vp = {i + 1 for i in range(n) if (mask >> i) & 1}
        hit_c = sum(1 for cv in cvars if cv & Vp)
        val = hit_c - len(Vp)
        if best_surp is None or val < best_surp:
            best_surp = val
            best_U = Vp
    assert best_surp == 5 < 6 and best_U == {3, 4, 5}, f"s={s}: surp={best_surp} at {best_U}"
    # Confirm 5 not in J (Eulerian / jump numbers 1, 4, 11, 26, 57, ...: j_t = 2^t - t - 1 -> 1,4,11,26,57)
    J = [(1 << t) - t - 1 for t in range(2, 10)]
    assert 5 not in J


def main():
    for s in range(6):
        check_Fs(s)
    print("  [1] F_0..F_5 (exact 2^(5+s) partition, UHIT/SMU/VMU, UHIT' at s=0, exact surp=5<6 over all 2^n-1 subsets): PASS")
    print("PASS")


if __name__ == "__main__":
    main()
