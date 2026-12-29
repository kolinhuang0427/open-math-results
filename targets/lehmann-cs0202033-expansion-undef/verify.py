# Exact zero-import, zero-float, zero-division verification script for
# targets/lehmann-cs0202033-expansion-undef/PROOF.md
#
# Checks:
#   1. Proposition 1 (Ex1, 5 models, 4 formulas): satisfies all hypotheses of
#      Lehmann Theorem the:sound EXCEPT union-of-definable-sets, violates
#      Lemma le:dist (Distributivity), and satisfies property (E) and the 5 base rules.
#   2. Proposition 2 (Ex2, 4 models, 3 formulas): strict partial order (non-empty)
#      satisfying Contraction, Coherence, Local Monotonicity, Expansion, and
#      Definability Preservation, failing eq:incfhatbar and violating property (E).
#   3. Exhaustive check of Steps 1-4 and Theorem (E) across all subset-restriction
#      choice functions f_G(Y) = Y & G and all 19 strict partial orders on 3 models.
#
# Run: .venv/bin/python -B -W error -u targets/lehmann-cs0202033-expansion-undef/verify.py


def all_subsets(items):
    n = len(items)
    res = []
    for mask in range(1 << n):
        s = []
        for i in range(n):
            if (mask >> i) & 1:
                s.append(items[i])
        res.append(frozenset(s))
    return res


def analyze(M, L, sat, f):
    all_X = all_subsets(M)
    all_A = all_subsets(L)

    def hat(A):
        return frozenset(m for m in M if all(a in sat[m] for a in A))

    def bar(X):
        return frozenset(a for a in L if all(a in sat[m] for m in X))

    def C(A):
        return bar(f[hat(A)])

    contr = all(f[X] <= X for X in all_X)
    coher = all((X & f[Y]) <= f[X] for X in all_X for Y in all_X if X <= Y)
    locm = all(f[Y] <= f[X] for X in all_X for Y in all_X if f[X] <= Y <= X)
    expan = all((f[X] & f[Y]) <= f[X | Y] for X in all_X for Y in all_X)
    incf = all(f[X] <= f[hat(bar(X))] for X in all_X)
    defp = all(f[hat(A)] == hat(bar(f[hat(A)])) for A in all_A)
    nonempty = all(len(f[X]) > 0 for X in all_X if len(X) > 0)

    defs = set(hat(A) for A in all_A)
    undef = all((X | Y) in defs for X in defs for Y in defs)

    dist = all((C(A) & C(B)) <= C(bar(hat(A)) & bar(hat(B))) for A in all_A for B in all_A)

    G = frozenset(m for m in M if m in f[frozenset([m])])
    propE = True
    step_ok = True
    badE = None
    for A in all_A:
        for B in all_A:
            K = frozenset(L)
            for F in all_A:
                if A <= F or B <= F:
                    K = K & C(F)
            if contr and coher and incf:
                X = (hat(A) | hat(B)) & G
                if bar(X) != K:
                    step_ok = False
                if not (f[hat(A) | hat(B)] <= f[X]):
                    step_ok = False
            if not (C(K) <= C(C(A) | C(B))):
                propE = False
                badE = (A, B, K, C(K), C(C(A) | C(B)))

    incl = all(A <= C(A) for A in all_A)
    idem = all(C(C(A)) == C(A) for A in all_A)
    caut = all(C(A) <= C(B) for A in all_A for B in all_A if A <= B <= C(A))
    cond = all(C(A | B) <= C(C(A) | B) for A in all_A for B in all_A)
    thre = all(C(B) <= C(D) for A in all_A for B in all_A for D in all_A if C(A) <= B <= D)
    five = incl and idem and caut and cond and thre

    return {
        "contr": contr,
        "coher": coher,
        "locm": locm,
        "expan": expan,
        "incf": incf,
        "defp": defp,
        "nonempty": nonempty,
        "undef": undef,
        "dist": dist,
        "propE": propE,
        "step_ok": step_ok,
        "badE": badE,
        "five": five,
    }


def check_prop1():
    M = ["m1", "m1p", "m2", "m2p", "m3"]
    L = ["a", "b", "c", "d"]
    sat = {
        "m1": frozenset(["a", "c", "d"]),
        "m1p": frozenset(["a"]),
        "m2": frozenset(["b", "c", "d"]),
        "m2p": frozenset(["b"]),
        "m3": frozenset(["d"]),
    }
    G = frozenset(["m1", "m2", "m3"])
    f = {X: X & G for X in all_subsets(M)}
    r = analyze(M, L, sat, f)
    assert r["contr"] and r["coher"] and r["locm"] and r["expan"]
    assert r["incf"] and r["defp"]
    assert not r["undef"]
    assert not r["dist"]
    assert r["propE"] and r["step_ok"] and r["five"]
    # Explicit witness for Lemma le:dist failure
    hat_a = frozenset(m for m in M if "a" in sat[m])
    hat_b = frozenset(m for m in M if "b" in sat[m])
    assert hat_a == frozenset(["m1", "m1p"])
    assert hat_b == frozenset(["m2", "m2p"])
    assert "c" in frozenset(a for a in L if all(a in sat[m] for m in f[hat_a]))
    assert "c" in frozenset(a for a in L if all(a in sat[m] for m in f[hat_b]))
    assert "c" not in frozenset(a for a in L if all(a in sat[m] for m in f[frozenset(M)]))
    return True


def check_prop2():
    M = ["m1", "m2", "m3", "m4"]
    L = ["a", "b", "c"]
    sat = {
        "m1": frozenset(["a"]),
        "m2": frozenset(["b"]),
        "m3": frozenset(["a", "b"]),
        "m4": frozenset(["c"]),
    }
    lt = set([("m4", "m1"), ("m4", "m2"), ("m4", "m3")])
    f = {}
    for X in all_subsets(M):
        f[X] = frozenset(x for x in X if not any((y, x) in lt for y in X))
    r = analyze(M, L, sat, f)
    assert r["contr"] and r["coher"] and r["locm"] and r["expan"]
    assert r["defp"] and r["nonempty"]
    assert not r["incf"]
    assert not r["undef"]
    assert not r["propE"]
    assert r["five"]
    assert r["badE"] == (
        frozenset(["a"]),
        frozenset(["b"]),
        frozenset(),
        frozenset(["c"]),
        frozenset(["a", "b"]),
    ) or r["badE"] == (
        frozenset(["b"]),
        frozenset(["a"]),
        frozenset(),
        frozenset(["c"]),
        frozenset(["a", "b"]),
    )
    return True


def check_exhaustive_small():
    # Test all 3-model, 2-formula systems with all 8 choices of G for f_G(Y) = Y & G
    # and all 3-model strict partial orders (6 ordered pairs, 2^6 = 64 candidates filtered for transitivity).
    M = [0, 1, 2]
    L = ["a", "b"]
    # Each model has one of 4 valuations (0..3); keep non-decreasing triples to mod out symmetry: 20 triples
    vals = [frozenset(L[j] for j in range(2) if (v >> j) & 1) for v in range(4)]
    all_X = all_subsets(M)

    # All strict partial orders on {0, 1, 2}
    pairs = [(i, j) for i in M for j in M if i != j]
    posets = []
    for mask in range(1 << len(pairs)):
        rel = set()
        for k, p in enumerate(pairs):
            if (mask >> k) & 1:
                rel.add(p)
        ok = True
        for x, y in rel:
            if (y, x) in rel:
                ok = False
                break
            for z in M:
                if (y, z) in rel and (x, z) not in rel:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            posets.append(rel)

    checked = 0
    valid_incf = 0
    dist_fail_e_pass = 0
    for v0 in range(4):
        for v1 in range(v0, 4):
            for v2 in range(v1, 4):
                sat = {0: vals[v0], 1: vals[v1], 2: vals[v2]}
                # 1) All f_G(Y) = Y & G
                for G in all_X:
                    f = {X: X & G for X in all_X}
                    r = analyze(M, L, sat, f)
                    checked += 1
                    if r["contr"] and r["coher"] and r["locm"] and r["expan"] and r["incf"] and r["defp"]:
                        valid_incf += 1
                        assert r["propE"] and r["step_ok"] and r["five"]
                        if not r["dist"]:
                            dist_fail_e_pass += 1
                # 2) All pure strict partial orders min_<(X)
                for rel in posets:
                    f = {}
                    for X in all_X:
                        f[X] = frozenset(x for x in X if not any((y, x) in rel for y in X))
                    r = analyze(M, L, sat, f)
                    checked += 1
                    if r["contr"] and r["coher"] and r["locm"] and r["expan"] and r["incf"] and r["defp"]:
                        valid_incf += 1
                        assert r["propE"] and r["step_ok"] and r["five"]
                        if not r["dist"]:
                            dist_fail_e_pass += 1
    return checked, valid_incf, dist_fail_e_pass, len(posets)


if __name__ == "__main__":
    assert check_prop1()
    assert check_prop2()
    checked, valid_incf, dist_fail, npos = check_exhaustive_small()
    print(
        "PASS: Prop1(Ex1: dist=False, E=True), Prop2(Ex2: incf=False, E=False), "
        + "Exhaustive(total="
        + str(checked)
        + ", posets="
        + str(npos)
        + ", valid_hyp="
        + str(valid_incf)
        + ", dist_fail_E_pass="
        + str(dist_fail)
        + ")."
    )
