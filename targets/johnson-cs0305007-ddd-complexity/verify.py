r"""Exact zero-import, zero-float brute-force verification of all seven
polynomial-hierarchy completeness reductions (i)-(vii) in PROOF.md for
C. A. Johnson, arXiv:cs/0305007v1, Section 9, Question 3 (L1482-1489).

Checks:
- Strict rule syntax L163 (|conseq| > 0 and |neg| > 0 => |antec| > 0) on every rule.
- Strict Definition 2.1 strong cover check (for ALL C in T, not only T/C).
- (i)  T_1: non-empty CSC existence <=> QSAT_{2,exists} (DNF).
- (ii) T_1, ell = not w: membership in inclusion-maximal, cardinality-maximum,
       AND total CSC <=> QSAT_{2,exists} (DNF).
- (iii) T_3: every CSC extends to a DSM <=> QSAT_{3,forall} (DNF), cross-checked
        against Theorem 2.6(b) (T not |= bigvee C^+).
- (iv) T_4 (with a /\ x_i /\ nx_i /\ not c -> c and a /\ z_r /\ nz_r /\ not c -> c),
       ell = not s: membership in a domain-maximal CSC <=> QSAT_{3,exists} (CNF).
- (v)  T_5, H = {L\{u}, L\{v}} (beta=2): minimal answer mask <=> QSAT_{3,forall}
       (DNF), verified BOTH via Theorem 1.6 AND via direct minimal hitting sets.
- (vi) T_6 (purely positive), Phi_6: exists T* <= T_6 with DSM and T* |= Phi_6
       <=> QSAT_{3,exists} (CNF).
- (vii) T_7 (purely positive), Phi_7: exists T* <= T_7 with DSM M |= Phi_7
        <=> QSAT_{2,exists} (DNF).
"""


def make_rule(antec, neg, conseq, require_pos=False):
    a = frozenset(antec)
    n = frozenset(neg)
    c = frozenset(conseq)
    assert len(c) > 0, ("L163 empty consequent", a, n, c)
    if len(n) > 0:
        assert not require_pos, ("expected positive rule", a, n, c)
        assert len(a) > 0, ("L163 r>0 requires h>0", a, n, c)
    return (a, n, c)


def drop_contradictory_terms(terms):
    out = []
    for term in terms:
        seen = {}
        ok = True
        for v, val in term:
            if v in seen and seen[v] != val:
                ok = False
                break
            seen[v] = val
        if ok:
            out.append(list(seen.items()))
    return out


def reduct(T, N):
    return [(a, c) for (a, n, c) in T if not (n & N)]


def is_model_pos(posT, M):
    for a, c in posT:
        if a <= M and not (c & M):
            return False
    return True


def is_dsm(T, M):
    posT = reduct(T, M)
    if not is_model_pos(posT, M):
        return False

    def has_strict_smaller_model(cur, rem):
        for a, c in posT:
            if a <= cur and not (c & cur):
                cand = c & rem
                if not cand:
                    return False
                for v in cand:
                    if has_strict_smaller_model(cur | {v}, rem - {v}):
                        return True
                return False
        return cur < M

    return not has_strict_smaller_model(frozenset(), M)


def is_strong_cover(T, cp, cm):
    assert not (cp & cm), ("inconsistent", cp, cm)
    for a, n, c in T:
        if c <= cp:
            if not ((a & cp) or (n & cm)):
                return False
    return True


def restrict(T, dom):
    return [(a, n, c) for (a, n, c) in T if (a | n | c) <= dom]


def all_dsms(T, L):
    ll = sorted(L)
    res = []
    for mask in range(1 << len(ll)):
        M = frozenset(ll[i] for i in range(len(ll)) if (mask >> i) & 1)
        if is_dsm(T, M):
            res.append(M)
    return res


def all_cscs(T, L):
    ll = sorted(L)
    res = []

    def rec(i, cp, cm, unassigned):
        for a, n, c in T:
            if c <= cp and not ((a & cp) or (n & cm)):
                if not ((a | n) & unassigned):
                    return
        if i == len(ll):
            if is_strong_cover(T, cp, cm):
                if is_dsm(restrict(T, cp | cm), cm):
                    res.append((cp, cm))
            return
        v = ll[i]
        u2 = unassigned - {v}
        rec(i + 1, cp, cm, u2)
        rec(i + 1, cp | {v}, cm, u2)
        rec(i + 1, cp, cm | {v}, u2)

    rec(0, frozenset(), frozenset(), frozenset(ll))
    return res


def eval_dnf(terms, asgn):
    for term in terms:
        if all(asgn[v] == val for v, val in term):
            return True
    return False


def eval_phi(phi, M):
    op = phi[0]
    if op == "var":
        return phi[1] in M
    if op == "not":
        return not eval_phi(phi[1], M)
    if op == "and":
        return all(eval_phi(x, M) for x in phi[1:])
    if op == "or":
        return any(eval_phi(x, M) for x in phi[1:])
    raise ValueError(op)


def make_xor(a, b):
    return (
        "and",
        ("or", ("var", a), ("var", b)),
        ("or", ("not", ("var", a)), ("not", ("var", b))),
    )


def qsat2_ef_dnf(X, Y, dnf):
    for xm in range(1 << len(X)):
        xa = {X[i]: bool((xm >> i) & 1) for i in range(len(X))}
        ok_y = True
        for ym in range(1 << len(Y)):
            asgn = dict(xa)
            for j in range(len(Y)):
                asgn[Y[j]] = bool((ym >> j) & 1)
            if not eval_dnf(dnf, asgn):
                ok_y = False
                break
        if ok_y:
            return True
    return False


def qsat3_fef_dnf(Z, X, Y, dnf):
    for zm in range(1 << len(Z)):
        za = {Z[i]: bool((zm >> i) & 1) for i in range(len(Z))}
        ok_x = False
        for xm in range(1 << len(X)):
            xa = dict(za)
            for i in range(len(X)):
                xa[X[i]] = bool((xm >> i) & 1)
            ok_y = True
            for ym in range(1 << len(Y)):
                asgn = dict(xa)
                for j in range(len(Y)):
                    asgn[Y[j]] = bool((ym >> j) & 1)
                if not eval_dnf(dnf, asgn):
                    ok_y = False
                    break
            if ok_y:
                ok_x = True
                break
        if not ok_x:
            return False
    return True


def qsat3_efe_not_dnf(Z, X, Y, fdnf):
    for zm in range(1 << len(Z)):
        za = {Z[i]: bool((zm >> i) & 1) for i in range(len(Z))}
        ok_x = True
        for xm in range(1 << len(X)):
            xa = dict(za)
            for i in range(len(X)):
                xa[X[i]] = bool((xm >> i) & 1)
            ok_y = False
            for ym in range(1 << len(Y)):
                asgn = dict(xa)
                for j in range(len(Y)):
                    asgn[Y[j]] = bool((ym >> j) & 1)
                if not eval_dnf(fdnf, asgn):
                    ok_y = True
                    break
            if not ok_y:
                ok_x = False
                break
        if ok_x:
            return True
    return False


def term_to_ants(term):
    return [v if val else "n_" + v for v, val in term]


# --- Builders ---

def build_T1(X, Y, dnf):
    dnf = drop_contradictory_terms(dnf)
    T = [
        make_rule([], [], ["a", "b"]),
        make_rule(["a"], ["b"], ["b"]),
        make_rule(["b"], ["a"], ["a"]),
        make_rule(["w"], [], ["a"]),
        make_rule(["w"], [], ["b"]),
        make_rule(["a"], ["w"], ["w"]),
        make_rule(["b"], ["w"], ["w"]),
    ]
    L = {"a", "b", "w"}
    for x in X:
        nx = "n_" + x
        L |= {x, nx}
        T.append(make_rule([], [], [x, nx]))
        T.append(make_rule([x], ["w"], [nx]))
        T.append(make_rule([nx], ["w"], [x]))
    for y in Y:
        ny = "n_" + y
        L |= {y, ny}
        T.append(make_rule([], [], [y, ny]))
        T.append(make_rule(["w"], [], [y]))
        T.append(make_rule(["w"], [], [ny]))
        T.append(make_rule([y], ["w"], [ny]))
        T.append(make_rule([ny], ["w"], [y]))
    for term in dnf:
        T.append(make_rule(term_to_ants(term), [], ["w"]))
    return T, L


def build_T3(Z, X, Y, dnf):
    T, L = build_T1(X, Y, dnf)
    for z in Z:
        nz = "n_" + z
        L |= {z, nz}
        T.append(make_rule([], [], [z, nz]))
    return T, L


def build_T4(Z, X, Y, fdnf):
    fdnf = drop_contradictory_terms(fdnf)
    T = [
        make_rule([], [], ["a", "s"]),
        make_rule(["w"], [], ["a"]),
        make_rule(["w"], [], ["q"]),
        make_rule(["a"], ["w"], ["w"]),
        make_rule(["s"], ["q"], ["q"]),
    ]
    L = {"a", "s", "w", "q", "c"}
    for z in Z:
        nz = "n_" + z
        u = "u_" + z
        v = "v_" + z
        L |= {z, nz, u, v}
        T.append(make_rule([], [], [z, nz]))
        T.append(make_rule([z], [], [u]))
        T.append(make_rule([nz], [], [v]))
        T.append(make_rule(["a"], [u], [u]))
        T.append(make_rule(["a"], [v], [v]))
        T.append(make_rule(["a", z, nz], ["c"], ["c"]))
        T.append(make_rule(["s", z], [v], [v]))
        T.append(make_rule(["s", nz], [u], [u]))
    for x in X:
        nx = "n_" + x
        L |= {x, nx}
        T.append(make_rule([], [], [x, nx, "s"]))
        T.append(make_rule(["s"], [x], [x]))
        T.append(make_rule(["s"], [nx], [nx]))
        T.append(make_rule(["a", x, nx], ["c"], ["c"]))
    for y in Y:
        ny = "n_" + y
        L |= {y, ny}
        T.append(make_rule([], [], [y, ny, "s"]))
        T.append(make_rule(["s"], [y], [y]))
        T.append(make_rule(["s"], [ny], [ny]))
        T.append(make_rule(["w"], [], [y]))
        T.append(make_rule(["w"], [], [ny]))
    for term in fdnf:
        T.append(make_rule(["a"] + term_to_ants(term), [], ["w"]))
    return T, L


def build_T5(Z, X, Y, dnf):
    dnf = drop_contradictory_terms(dnf)
    T = [
        make_rule([], [], ["u", "v", "a"]),
        make_rule([], [], ["u", "v", "b"]),
        make_rule(["u"], [], ["b"]),
        make_rule(["u"], [], ["w"]),
        make_rule(["v"], [], ["a"]),
        make_rule(["v"], [], ["w"]),
        make_rule(["a", "b"], ["u", "v", "w"], ["w"]),
    ]
    L = {"u", "v", "a", "b", "w"}
    for z in Z:
        nz = "n_" + z
        L |= {z, nz}
        T.append(make_rule([], [], [z, nz]))
        T.append(make_rule([z, nz], ["u"], ["u"]))
        T.append(make_rule([z, nz], ["v"], ["v"]))
    for x in X:
        nx = "n_" + x
        L |= {x, nx}
        T.append(make_rule([], [], [x, nx]))
        T.append(make_rule(["u"], [], [x]))
        T.append(make_rule(["u"], [], [nx]))
        T.append(make_rule(["v"], [], [x]))
        T.append(make_rule(["v"], [], [nx]))
        T.append(make_rule([x, nx], ["u", "v"], ["u"]))
    for y in Y:
        ny = "n_" + y
        L |= {y, ny}
        T.append(make_rule([], [], [y, ny]))
        T.append(make_rule(["u"], [], [y]))
        T.append(make_rule(["u"], [], [ny]))
        T.append(make_rule(["v"], [], [y]))
        T.append(make_rule(["v"], [], [ny]))
        T.append(make_rule(["a", "b", "w"], ["u", "v"], [y]))
        T.append(make_rule(["a", "b", "w"], ["u", "v"], [ny]))
    for term in dnf:
        T.append(make_rule(term_to_ants(term), [], ["w"]))
    return T, L


def build_T6(Z, X, Y, fdnf):
    fdnf = drop_contradictory_terms(fdnf)
    T = [make_rule([], [], ["t"], require_pos=True)]
    L = {"t", "w"}
    clauses = [("var", "t"), ("not", ("var", "w"))]
    for z in Z:
        nz = "n_" + z
        L |= {z, nz}
        T.append(make_rule([], [], [z], require_pos=True))
        T.append(make_rule([], [], [nz], require_pos=True))
        clauses.append(make_xor(z, nz))
    for x in X:
        nx = "n_" + x
        L |= {x, nx}
        T.append(make_rule([], [], [x, nx], require_pos=True))
        clauses.append(make_xor(x, nx))
    for y in Y:
        ny = "n_" + y
        L |= {y, ny}
        T.append(make_rule([], [], [y, ny], require_pos=True))
        T.append(make_rule(["w"], [], [y], require_pos=True))
        T.append(make_rule(["w"], [], [ny], require_pos=True))
        clauses.append(("or", ("var", y), ("var", ny)))
    for term in fdnf:
        ants = term_to_ants(term)
        T.append(make_rule(ants, [], ["w"], require_pos=True))
        disj = [("var", "w")] + [("not", ("var", a)) for a in ants]
        clauses.append(("or", *disj))
    return T, L, ("and", *clauses)


def build_T7(X, Y, dnf):
    dnf = drop_contradictory_terms(dnf)
    T = []
    L = {"w"}
    clauses = [("var", "w")]
    for x in X:
        nx = "n_" + x
        L |= {x, nx}
        T.append(make_rule([], [], [x, nx], require_pos=True))
        clauses.append(make_xor(x, nx))
    for y in Y:
        ny = "n_" + y
        L |= {y, ny}
        T.append(make_rule([], [], [y, ny], require_pos=True))
        T.append(make_rule(["w"], [], [y], require_pos=True))
        T.append(make_rule(["w"], [], [ny], require_pos=True))
        clauses.append(("var", y))
        clauses.append(("var", ny))
    for term in dnf:
        T.append(make_rule(term_to_ants(term), [], ["w"], require_pos=True))
    return T, L, ("and", *clauses)


def exists_larger_dom_csc(T, L, d0):
    rem = sorted(L - d0)
    base = sorted(d0)

    def rec_rem(i, cp, cm, u):
        for a, n, c in T:
            if c <= cp and not ((a & cp) or (n & cm)) and not ((a | n) & u):
                return False
        if i == len(rem):
            if (cp | cm) <= d0:
                return False
            return is_strong_cover(T, cp, cm) and is_dsm(restrict(T, cp | cm), cm)
        v = rem[i]
        u2 = u - {v}
        return (
            rec_rem(i + 1, cp, cm, u2)
            or rec_rem(i + 1, cp | {v}, cm, u2)
            or rec_rem(i + 1, cp, cm | {v}, u2)
        )

    def rec_base(i, cp, cm, u):
        for a, n, c in T:
            if c <= cp and not ((a & cp) or (n & cm)) and not ((a | n) & u):
                return False
        if i == len(base):
            return rec_rem(0, cp, cm, u)
        v = base[i]
        u2 = u - {v}
        return (
            rec_base(i + 1, cp | {v}, cm, u2)
            or rec_base(i + 1, cp, cm | {v}, u2)
        )

    return rec_base(0, frozenset(), frozenset(), frozenset(L))


def verify_i_and_ii():
    cases = [
        (["x1"], ["y1"], [[("x1", True), ("y1", True)], [("x1", True), ("y1", False)]], True),
        (["x1"], ["y1"], [[("x1", True), ("y1", True)], [("x1", False), ("y1", False)]], False),
        (["x1"], ["y1"], [[("x1", True), ("y1", True)], [("x1", False), ("y1", True)], [("x1", False), ("y1", False)]], True),
        ([], ["y1"], [[("y1", True)], [("y1", False)]], True),
        ([], ["y1"], [[("y1", True)]], False),
        ([], [], [], False),
        ([], [], [[]], True),
        (["x1"], [], [[("x1", True)], [("x1", False)]], True),
        (["x1"], [], [[("x1", True), ("x1", False)]], False),
    ]
    for X, Y, dnf, want in cases:
        exp = qsat2_ef_dnf(X, Y, dnf)
        assert exp == want, (X, Y, dnf, exp, want)
        T, L = build_T1(X, Y, dnf)
        cscs = all_cscs(T, L)
        nonempty = any(bool(cp | cm) for cp, cm in cscs)
        inc_max = [
            (cp, cm)
            for cp, cm in cscs
            if not any(cp <= cp2 and cm <= cm2 and (cp, cm) != (cp2, cm2) for cp2, cm2 in cscs)
        ]
        max_card = max(len(cp) + len(cm) for cp, cm in cscs)
        card_max = [(cp, cm) for cp, cm in cscs if len(cp) + len(cm) == max_card]
        tots = [(cp, cm) for cp, cm in cscs if (cp | cm) == L]
        assert nonempty == exp, ("(i)", X, Y, dnf)
        assert any("w" in cm for cp, cm in inc_max) == exp, ("(ii-inc)", X, Y, dnf)
        assert any("w" in cm for cp, cm in card_max) == exp, ("(ii-card)", X, Y, dnf)
        assert any("w" in cm for cp, cm in tots) == exp, ("(ii-tot)", X, Y, dnf)
        if not exp:
            assert cscs == [(frozenset(), frozenset())], cscs
    print("OK (i),(ii):", len(cases), "cases")


def verify_iii():
    cases = [
        (["z1"], ["x1"], ["y1"], [[("z1", True), ("x1", True)], [("z1", False), ("x1", False)]], True),
        (["z1"], ["x1"], ["y1"], [[("z1", True), ("x1", True)], [("z1", False), ("x1", True), ("y1", True)]], False),
        (["z1"], [], ["y1"], [[("z1", True)], [("z1", False), ("y1", True)], [("z1", False), ("y1", False)]], True),
        (["z1"], [], ["y1"], [[("z1", True)], [("y1", True)]], False),
        (["z1"], [], [], [[("z1", True)], [("z1", False)]], True),
        (["z1"], [], [], [[("z1", True)]], False),
        ([], [], [], [], False),
        ([], [], [], [[]], True),
        (["z1"], ["x1"], [], [[("z1", True), ("x1", True)], [("z1", False), ("x1", False)]], True),
        (["z1"], ["x1"], [], [[("z1", True), ("x1", True)], [("z1", True), ("x1", False)]], False),
    ]
    for Z, X, Y, dnf, want in cases:
        exp = qsat3_fef_dnf(Z, X, Y, dnf)
        assert exp == want, (Z, X, Y, dnf, exp, want)
        T, L = build_T3(Z, X, Y, dnf)
        cscs = all_cscs(T, L)
        tots = [(cp, cm) for cp, cm in cscs if (cp | cm) == L]
        dsms = all_dsms(T, L)
        all_ext = all(any(cp <= cp2 and cm <= cm2 for cp2, cm2 in tots) for cp, cm in cscs)
        # Cross-check Theorem 2.6(b) / 2.4(c): C extends iff exists DSM M with M & C^+ = empty
        all_ext_26b = all(any(not (M & cp) for M in dsms) for cp, cm in cscs)
        assert all_ext == all_ext_26b == exp, ("(iii)", Z, X, Y, dnf, all_ext, all_ext_26b, exp)
    print("OK (iii):", len(cases), "cases")


def verify_iv():
    cases = [
        ([], [], ["y1"], [[("y1", True)], [("y1", False)]], False),
        ([], [], ["y1"], [[("y1", True)]], True),
        ([], [], ["y1"], [], True),
        ([], [], [], [[]], False),
        ([], [], [], [], True),
        ([], ["x1"], ["y1"], [[("x1", True), ("y1", True)], [("x1", True), ("y1", False)]], False),
        ([], ["x1"], ["y1"], [[("x1", True), ("y1", True)], [("x1", False), ("y1", False)]], True),
        (["z1"], [], ["y1"], [[("z1", True), ("y1", True)], [("z1", True), ("y1", False)], [("z1", False), ("y1", True)]], True),
        (["z1"], [], ["y1"], [[("z1", True), ("y1", True)], [("z1", False), ("y1", False)], [("z1", True), ("y1", False)], [("z1", False), ("y1", True)]], False),
        (["z1"], ["x1"], ["y1"], [[("z1", True), ("x1", True), ("y1", True)], [("z1", True), ("x1", True), ("y1", False)], [("z1", False), ("x1", False), ("y1", True)]], True),
        (["z1"], ["x1"], ["y1"], [[("z1", True), ("x1", True), ("y1", True)], [("z1", True), ("x1", True), ("y1", False)], [("z1", False), ("x1", False), ("y1", True)], [("z1", False), ("x1", False), ("y1", False)]], False),
        (["z1"], ["x1"], [], [[("z1", True), ("x1", True)], [("z1", False), ("x1", True)]], False),
        (["z1"], ["x1"], [], [[("z1", True), ("x1", True)], [("z1", True), ("x1", False)]], True),
        (["z1"], ["x1"], [], [[("z1", True), ("x1", True), ("x1", False)]], True),
    ]
    for Z, X, Y, fdnf, want in cases:
        exp = qsat3_efe_not_dnf(Z, X, Y, fdnf)
        assert exp == want, (Z, X, Y, fdnf, exp, want)
        T, L = build_T4(Z, X, Y, fdnf)
        ll = sorted(L)

        # Also directly confirm Claim 4.1(1): every C_sigma is a strict CSC!
        for zm in range(1 << len(Z)):
            cp = {"a", "w", "c"}
            cm = {"s"}
            for r in range(len(Z)):
                z = Z[r]
                if (zm >> r) & 1:
                    cm |= {z, "u_" + z}
                    cp |= {"n_" + z}
                else:
                    cm |= {"n_" + z, "v_" + z}
                    cp |= {z}
            fcp, fcm = frozenset(cp), frozenset(cm)
            assert is_strong_cover(T, fcp, fcm), ("Claim 4.1 SC fail", Z, zm, cp, cm)
            assert is_dsm(restrict(T, fcp | fcm), fcm), ("Claim 4.1 DSM fail", Z, zm, cp, cm)

        def find_dom_max_with_neg_s(i, cp, cm, u):
            for a, n, c in T:
                if c <= cp and not ((a & cp) or (n & cm)) and not ((a | n) & u):
                    return False
            if i == len(ll):
                if "s" in cm and is_strong_cover(T, cp, cm) and is_dsm(restrict(T, cp | cm), cm):
                    if not exists_larger_dom_csc(T, L, cp | cm):
                        return True
                return False
            v = ll[i]
            u2 = u - {v}
            return (
                find_dom_max_with_neg_s(i + 1, cp, cm, u2)
                or find_dom_max_with_neg_s(i + 1, cp | {v}, cm, u2)
                or find_dom_max_with_neg_s(i + 1, cp, cm | {v}, u2)
            )

        got = find_dom_max_with_neg_s(0, frozenset(), frozenset(), frozenset(ll))
        assert got == exp, ("(iv)", Z, X, Y, fdnf, got, exp)
    print("OK (iv):", len(cases), "cases")


def verify_v():
    cases = [
        (["z1"], ["x1"], ["y1"], [[("z1", True), ("x1", True)], [("z1", False), ("x1", False)]], True),
        (["z1"], ["x1"], ["y1"], [[("z1", True), ("x1", True)], [("z1", False), ("x1", True), ("y1", True)]], False),
        (["z1"], [], ["y1"], [[("z1", True)], [("z1", False), ("y1", True)], [("z1", False), ("y1", False)]], True),
        (["z1"], [], ["y1"], [[("z1", True)], [("y1", True)]], False),
        (["z1"], ["x1"], [], [[("z1", True), ("x1", False)], [("z1", False), ("x1", True)]], True),
        (["z1"], ["x1"], [], [[("z1", True), ("x1", False)]], False),
        ([], [], [], [], False),
        ([], [], [], [[]], True),
        (["z1"], [], [], [[("z1", True)], [("z1", False)]], True),
        (["z1"], [], [], [[("z1", True)]], False),
    ]
    for Z, X, Y, dnf, want in cases:
        exp = qsat3_fef_dnf(Z, X, Y, dnf)
        assert exp == want, (Z, X, Y, dnf, exp, want)
        T, L = build_T5(Z, X, Y, dnf)
        dsms = all_dsms(T, L)
        # 1. Theorem 1.6 check for {u, v}
        ms_u = [M for M in dsms if "u" in M and "v" not in M]
        ms_v = [M for M in dsms if "v" in M and "u" not in M]
        ms_none = [M for M in dsms if "u" not in M and "v" not in M]
        uv_t16 = any(
            all(bool(M & (L - (M1 | M2))) for M in ms_none)
            for M1 in ms_u
            for M2 in ms_v
        )
        # 2. Direct minimal-answer check for H = {L\{u}, L\{v}}
        rest = sorted(L - {"u", "v"})

        def is_answer(A):
            return all(bool(M & A) for M in dsms)

        uv_direct = False
        for mask in range(1 << len(rest)):
            A = frozenset({"u", "v"} | {rest[i] for i in range(len(rest)) if (mask >> i) & 1})
            if is_answer(A) and all(not is_answer(A - {x}) for x in A):
                uv_direct = True
                break
        assert uv_t16 == uv_direct, (uv_t16, uv_direct)
        assert (not uv_direct) == exp, ("(v)", Z, X, Y, dnf, not uv_direct, exp)
    print("OK (v):", len(cases), "cases")


def verify_vi():
    cases = [
        (["z1"], ["x1"], ["y1"], [[("z1", True), ("x1", True), ("y1", True)], [("z1", True), ("x1", True), ("y1", False)], [("z1", False), ("x1", False), ("y1", True)]], True),
        (["z1"], ["x1"], ["y1"], [[("z1", True), ("x1", True), ("y1", True)], [("z1", True), ("x1", True), ("y1", False)], [("z1", False), ("x1", False), ("y1", True)], [("z1", False), ("x1", False), ("y1", False)]], False),
        ([], ["x1"], ["y1"], [[("x1", True), ("y1", True)], [("x1", False), ("y1", False)]], True),
        ([], ["x1"], ["y1"], [[("x1", True), ("y1", True)], [("x1", True), ("y1", False)]], False),
        ([], [], [], [], True),
        ([], [], [], [[]], False),
        (["z1"], [], ["y1"], [[("z1", True), ("y1", True)], [("z1", True), ("y1", False)], [("z1", False), ("y1", True)]], True),
        (["z1"], [], ["y1"], [[("z1", True), ("y1", True)], [("z1", True), ("y1", False)], [("z1", False), ("y1", True)], [("z1", False), ("y1", False)]], False),
    ]
    for Z, X, Y, fdnf, want in cases:
        exp = qsat3_efe_not_dnf(Z, X, Y, fdnf)
        assert exp == want, (Z, X, Y, fdnf, exp, want)
        T, L, phi = build_T6(Z, X, Y, fdnf)
        assert all(len(n) == 0 for _, n, _ in T), "T_6 must be positive"
        got = False
        for mask in range(1 << len(T)):
            Tstar = [T[i] for i in range(len(T)) if (mask >> i) & 1]
            dsms = all_dsms(Tstar, L)
            if dsms and all(eval_phi(phi, M) for M in dsms):
                got = True
                break
        assert got == exp, ("(vi)", Z, X, Y, fdnf, got, exp)
    print("OK (vi):", len(cases), "cases")


def verify_vii():
    cases = [
        (["x1"], ["y1"], [[("x1", True), ("y1", True)], [("x1", True), ("y1", False)]], True),
        (["x1"], ["y1"], [[("x1", True), ("y1", True)], [("x1", False), ("y1", False)]], False),
        (["x1"], ["y1"], [[("x1", True), ("y1", True)], [("x1", False), ("y1", True)], [("x1", False), ("y1", False)]], True),
        ([], ["y1"], [[("y1", True)], [("y1", False)]], True),
        ([], ["y1"], [[("y1", True)]], False),
        ([], [], [], False),
        ([], [], [[]], True),
        (["x1"], [], [[("x1", True)]], True),
        (["x1"], [], [[("x1", True), ("x1", False)]], False),
    ]
    for X, Y, dnf, want in cases:
        exp = qsat2_ef_dnf(X, Y, dnf)
        assert exp == want, (X, Y, dnf, exp, want)
        T, L, phi = build_T7(X, Y, dnf)
        assert all(len(n) == 0 for _, n, _ in T), "T_7 must be positive"
        got = False
        for mask in range(1 << len(T)):
            Tstar = [T[i] for i in range(len(T)) if (mask >> i) & 1]
            dsms = all_dsms(Tstar, L)
            if any(eval_phi(phi, M) for M in dsms):
                got = True
                break
        assert got == exp, ("(vii)", X, Y, dnf, got, exp)
    print("OK (vii):", len(cases), "cases")


def main():
    verify_i_and_ii()
    verify_iii()
    verify_iv()
    verify_v()
    verify_vi()
    verify_vii()
    print("PASS")


if __name__ == "__main__":
    main()
