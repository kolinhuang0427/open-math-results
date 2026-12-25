#!/usr/bin/env python3
"""Self-contained exact-arithmetic verification for Bojańczyk (2009) candidate identity refutation.

Paper: Mikołaj Bojańczyk, "Two-Way Unary Temporal Logic over Trees",
       LMCS 5(3:5):1-29 (2009), arXiv:0904.4119, doi:10.2168/lmcs-5(3:5)2009.

Refutes the Section 11 (Closing remarks, bullet 1; p. 28 of VoR PDF) candidate replacement of idempotency `h + h = h`
by `v(h + h) + vh = vh + vh` in Theorem 6.2 (eqs. (6.1)-(6.3), pp. 11-12) for characterizing FO^2(<)
over finite unranked unordered forests and trees.

Uses pure integer/tuple/string/set arithmetic (zero floats, zero complex, zero Div).
"""

import ast
import builtins
import sys


def audit_self_ast():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    float_name = "fl" + "oat"
    complex_name = "com" + "plex"
    bad_float_ty = getattr(builtins, float_name)
    bad_complex_ty = getattr(builtins, complex_name)
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError("Forbidden ast.Div node found")
        if isinstance(node, ast.Constant):
            if isinstance(node.value, (bad_float_ty, bad_complex_ty)):
                raise AssertionError("Forbidden numeric constant found")
        if isinstance(node, ast.Name) and node.id in (float_name, complex_name):
            raise AssertionError("Forbidden builtin name reference: " + node.id)
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in ("math", "fractions", "decimal", "cmath", "numpy"):
                    raise AssertionError("Forbidden import: " + alias.name)
        if isinstance(node, ast.ImportFrom) and node.module in (
            "math", "fractions", "decimal", "cmath", "numpy"
        ):
            raise AssertionError("Forbidden import-from: " + str(node.module))


def cap2(n):
    return 2 if n >= 2 else n


def build_and_check(use_tree_root=False, include_empty_forest=False, disjoint_ab=False):
    """Build exact syntactic forest algebra (H, V) of L (or L_tree) and check all axioms.

    When disjoint_ab=True, uses the strictly two-sorted alphabet (A, B) of Section 3.1 (p. 4):
    leaves in A = {a, c} and inner-node wrappers in B = {b} (or {b, r} for trees).
    """
    empty = ("L", 0, 0)

    def h_add(x, y):
        if x == empty:
            return y
        if y == empty:
            return x
        if x == "BOT" or y == "BOT":
            return "BOT"
        if isinstance(x, tuple) and x[0] == "L" and isinstance(y, tuple) and y[0] == "L":
            return ("L", cap2(x[1] + y[1]), cap2(x[2] + y[2]))
        if isinstance(x, tuple) and x[0] == "B" and isinstance(y, tuple) and y[0] == "B":
            p = (x[1], x[2])
            q = (y[1], y[2])
            if (p == (1, 2) and q == (2, 1)) or (p == (2, 1) and q == (1, 2)):
                return "WIN"
            return "BOT"
        return "BOT"

    if disjoint_ab:
        leaf_alpha = ("a", "c")
        wrap_alpha = ("b", "r") if use_tree_root else ("b",)
    else:
        full_alpha = ("a", "b", "c", "r") if use_tree_root else ("a", "b", "c")
        leaf_alpha = full_alpha
        wrap_alpha = full_alpha

    def leaf(ch):
        if ch == "a":
            return ("L", 1, 0)
        if ch == "c":
            return ("L", 0, 1)
        if ch == "b":
            return ("B", 0, 0)
        if ch == "r":
            return "BOT"
        raise ValueError("unknown letter: " + ch)

    def wrap(ch, h):
        # Applying single-node context ch(HOLE) to a forest h
        if ch == "a":
            return leaf("a") if h == empty else "BOT"
        if ch == "c":
            return leaf("c") if h == empty else "BOT"
        if ch == "b":
            if isinstance(h, tuple) and h[0] == "L":
                return ("B", h[1], h[2])
            return "BOT"
        if ch == "r":
            if h == "WIN":
                return "TWIN"
            return "BOT"
        raise ValueError("unknown letter: " + ch)

    # Generate H0 strictly from leaf_alpha and wrap_alpha (plus empty if requested)
    H0_set = set(leaf(ch) for ch in leaf_alpha)
    if include_empty_forest:
        H0_set.add(empty)
    while True:
        nxt = set(H0_set)
        for h in H0_set:
            for ch in wrap_alpha:
                nxt.add(wrap(ch, h))
            for g in H0_set:
                nxt.add(h_add(h, g))
        if nxt == H0_set:
            break
        H0_set = nxt

    H0 = sorted(H0_set, key=str)
    hi = {h: i for i, h in enumerate(H0)}
    n0 = len(H0)

    # Context generators for free forest algebra homomorphism onto (H0, V0)
    # Note: in free forest algebra, left(g, id) and right(id, g) and wrap(ch, -) generate V
    gen_V0 = []
    for g in H0:
        gen_V0.append(tuple(hi[h_add(g, h)] for h in H0))
        gen_V0.append(tuple(hi[h_add(h, g)] for h in H0))
    for ch in wrap_alpha:
        gen_V0.append(tuple(hi[wrap(ch, h)] for h in H0))
    id_V0 = tuple(range(n0))

    V0_set = {id_V0}
    queue = [id_V0]
    while queue:
        u = queue.pop()
        for g in gen_V0:
            w1 = tuple(g[u[i]] for i in range(n0))
            if w1 not in V0_set:
                V0_set.add(w1)
                queue.append(w1)
            w2 = tuple(u[g[i]] for i in range(n0))
            if w2 not in V0_set:
                V0_set.add(w2)
                queue.append(w2)
    V0 = sorted(V0_set)

    target = "TWIN" if use_tree_root else "WIN"
    target_idx0 = hi[target]

    # Exact Myhill-Nerode syntactic congruence on H0 for L = {target}
    sigs = [tuple(1 if v[i] == target_idx0 else 0 for v in V0) for i in range(n0)]
    cls = sorted(set(sigs))
    ci = {s: i for i, s in enumerate(cls)}
    qH = [ci[s] for s in sigs]
    m = len(cls)
    reps = [next(i for i in range(n0) if qH[i] == c) for c in range(m)]

    # Verify + is a congruence on H0
    add = [[qH[hi[h_add(H0[reps[i]], H0[reps[j]])]] for j in range(m)] for i in range(m)]
    for i in range(n0):
        for j in range(n0):
            assert qH[hi[h_add(H0[i], H0[j])]] == add[qH[i]][qH[j]]

    # Verify every v in V0 respects ~ on H0, and induce faithful V
    V_set = set()
    for v in V0:
        vq = tuple(qH[v[reps[i]]] for i in range(m))
        for i in range(n0):
            assert qH[v[i]] == vq[qH[i]]
        V_set.add(vq)
    V = sorted(V_set)
    nv = len(V)
    idV = tuple(range(m))
    assert idV in V_set

    # Verify all forest-algebra axioms of Bojańczyk (2009), Section 4 (pp. 6-9)
    # (and Section 9, pp. 26-27, when empty forest 0 is included)
    # 1. (H, +) associative semigroup (and neutral element if include_empty_forest)
    for i in range(m):
        for j in range(m):
            for k in range(m):
                assert add[add[i][j]][k] == add[i][add[j][k]]
    if include_empty_forest:
        z = qH[hi[empty]]
        for i in range(m):
            assert add[z][i] == i and add[i][z] == i

    # 2. (V, o, idV) monoid, left action on H, faithfulness (distinct tuples = distinct maps)
    def comp(u, w):
        return tuple(u[w[i]] for i in range(m))

    for u in V:
        assert comp(idV, u) == u and comp(u, idV) == u
        for w in V:
            assert comp(u, w) in V_set
    # 3. left(h, v) and right(v, h) exist in V
    def hplusv(h, v):
        return tuple(add[h][v[i]] for i in range(m))

    def vplush(v, h):
        return tuple(add[v[i]][h] for i in range(m))

    for h in range(m):
        for v in V:
            assert hplusv(h, v) in V_set
            assert vplush(v, h) in V_set
    # 4. Homomorphism generators (leaves and unary wrappers) live in H and V
    for ch in leaf_alpha:
        assert 0 <= qH[hi[leaf(ch)]] < m
    for ch in wrap_alpha:
        assert tuple(qH[hi[wrap(ch, H0[reps[i]])]] for i in range(m)) in V_set

    # 5. Compute exact omega powers and verify aperiodicity (period 1, u^2 = u^3)
    #    and exact 4 idempotents {idV, e_a, e_c, e_bot}
    omega = {}
    idems = set()
    for u in V:
        seen = {}
        cur = u
        k = 1
        while cur not in seen:
            seen[cur] = k
            cur = comp(cur, u)
            k += 1
        tail = seen[cur]
        per = k - tail
        assert per == 1, "Not aperiodic! per=" + str(per)
        # cur is the unique idempotent power u^n for all n >= tail (in fact tail <= 2)
        assert tail <= 2
        assert comp(cur, cur) == cur
        assert comp(cur, u) == cur and comp(u, cur) == cur
        omega[u] = cur
        if comp(u, u) == u:
            idems.add(u)
    bot_cls = qH[hi["BOT"]]
    a_cls = qH[hi[leaf("a")]]
    c_cls = qH[hi[leaf("c")]]
    e_bot = tuple(bot_cls for _ in range(m))
    e_a = hplusv(add[a_cls][a_cls], idV)
    e_c = hplusv(add[c_cls][c_cls], idV)
    assert idems == {idV, e_a, e_c, e_bot}

    # Verify (uw)^omega * u == w * (uw)^omega == (uw)^omega for ALL u, w in V,
    # which algebraically implies both (6.2) and unconditional (6.3) for all u1,u2,w1,w2 in V.
    for u in V:
        for w in V:
            om = omega[comp(u, w)]
            assert comp(om, u) == om
            assert comp(w, om) == om

    # 6. Check Identity 1 (eq. (6.1), commutativity): g + h = h + g
    for g in range(m):
        for h in range(m):
            assert add[g][h] == add[h][g]

    # 7. Check Identity 2 (Bojańczyk's candidate replacement): v(h + h) + vh = vh + vh
    for v in V:
        for h in range(m):
            lhs = add[v[add[h][h]]][v[h]]
            rhs = add[v[h]][v[h]]
            assert lhs == rhs

    # 8. Check Identity 3 (eq. (6.2)): (vw)^omega = (vw)^omega w (vw)^omega
    for v in V:
        for w in V:
            om = omega[comp(v, w)]
            assert om == comp(comp(om, w), om)

    # 9. Compute exact relation -| (Section 6, Lemma 6.1, p. 11 of 0904.4119):
    #    u -| w iff u = v0 v1 ... vn and w = v0 (h1 + v1) ... (hn + vn),
    #    allowing h_i to be omitted (i.e., factor (v, v) also allowed).
    #    Equivalently: the submonoid of V x V generated by {(v, v)} U {(v, h + v)}.
    gens = {(idV, idV)}
    for v in V:
        gens.add((v, v))
        for h in range(m):
            gens.add((v, hplusv(h, v)))
    mainle = set(gens)
    frontier = list(gens)
    gens_list = sorted(gens)
    while frontier:
        u1, w1 = frontier.pop()
        for u2, w2 in gens_list:
            pair = (comp(u1, u2), comp(w1, w2))
            if pair not in mainle:
                mainle.add(pair)
                frontier.append(pair)

    # Also test transitive closure of mainle (strictly stronger than mainle)
    tc = set(mainle)
    changed = True
    while changed:
        changed = False
        by_first = {}
        for x, y in tc:
            by_first.setdefault(x, []).append(y)
        extra = set()
        for x, y in tc:
            for z in by_first.get(y, ()):
                if (x, z) not in tc:
                    extra.add((x, z))
        if extra:
            tc.update(extra)
            changed = True

    # 10. Check Identity 4 (eq. (6.3)) for ALL (u1, u2), (w1, w2) in tc (hence also in mainle!)
    tc_list = sorted(tc)
    for u1, u2 in tc_list:
        for w1, w2 in tc_list:
            o1 = omega[comp(u1, w1)]
            o2 = omega[comp(u2, w2)]
            lhs = comp(o1, o2)
            rhs = comp(comp(comp(o1, u1), w2), o2)
            assert lhs == rhs

    # 11. Verify witness membership and separation in (H, V)
    a_val = qH[hi[leaf("a")]]
    c_val = qH[hi[leaf("c")]]
    b_wrap = tuple(qH[hi[wrap("b", H0[reps[i]])]] for i in range(m))
    # F1 = b[a + c + c] + b[a + a + c]
    acc_f1 = add[b_wrap[add[add[a_val][c_val]][c_val]]][
        b_wrap[add[add[a_val][a_val]][c_val]]
    ]
    # F2 = b[a + c] + b[a + c]
    acc_f2 = add[b_wrap[add[a_val][c_val]]][b_wrap[add[a_val][c_val]]]
    if use_tree_root:
        r_wrap = tuple(qH[hi[wrap("r", H0[reps[i]])]] for i in range(m))
        acc_f1 = r_wrap[acc_f1]
        acc_f2 = r_wrap[acc_f2]

    acc_set = {qH[hi[target]]}
    assert acc_f1 in acc_set
    assert acc_f2 not in acc_set
    assert acc_f1 != acc_f2

    # 12. Sanity-check that L actually is NOT equal to the empty/universal set and
    #     that h+h=h indeed fails (so this is NOT in EF + F^{-1}).
    assert add[a_val][a_val] != a_val

    return {
        "tree": use_tree_root,
        "empty": include_empty_forest,
        "disjoint_ab": disjoint_ab,
        "H0": n0,
        "V0": len(V0),
        "H": m,
        "V": nv,
        "idems": len(idems),
        "mainle": len(mainle),
        "tc_mainle": len(tc),
        "f1": acc_f1,
        "f2": acc_f2,
        "acc": qH[hi[target]],
    }


def verify_fo2_equivalence(use_tree_root=False):
    """Verify F1 ==_{FO^2(<)} F2 (and even with child relation!) for ALL quantifier depths k >= 0.

    Constructs the exact atomic-type relation R and checks the full back-and-forth
    Duplicator closure conditions for both x-moves and y-moves in both directions.
    """
    a = ("a", [])
    c = ("c", [])
    f1 = [("b", [a, c, c]), ("b", [a, a, c])]
    f2 = [("b", [a, c]), ("b", [a, c])]
    if use_tree_root:
        f1 = [("r", f1)]
        f2 = [("r", f2)]

    def flatten(forest):
        labels = []
        parents = []
        edges = set()

        def dfs(node, anc):
            lbl, ch = node
            idx = len(labels)
            labels.append(lbl)
            parents.append(anc[-1] if anc else -1)
            for p in anc:
                edges.add((p, idx))
            nxt_anc = anc + [idx]
            for child in ch:
                dfs(child, nxt_anc)

        for t in forest:
            dfs(t, [])
        return labels, parents, edges

    def rel(edges, parents, i, j):
        if i == j:
            return 0  # equal
        if (i, j) in edges:
            return 1 if parents[j] == i else 2  # child vs proper non-child descendant
        if (j, i) in edges:
            return 3 if parents[i] == j else 4  # parent vs proper non-parent ancestor
        return 5  # incomparable

    l1, p1, e1 = flatten(f1)
    l2, p2, e2 = flatten(f2)
    n1, n2 = len(l1), len(l2)

    # Atomic-type matching relation R (even distinguishes child from proper non-child descendant!)
    R = set()
    for x1 in range(n1):
        for y1 in range(n1):
            for x2 in range(n2):
                for y2 in range(n2):
                    if (
                        l1[x1] == l2[x2]
                        and l1[y1] == l2[y2]
                        and rel(e1, p1, x1, y1) == rel(e2, p2, x2, y2)
                    ):
                        R.add((x1, y1, x2, y2))

    # Non-vacuity / start condition (round 1): every singleton matches a singleton
    assert all(any((x1, x1, x2, x2) in R for x2 in range(n2)) for x1 in range(n1))
    assert all(any((x1, x1, x2, x2) in R for x1 in range(n1)) for x2 in range(n2))

    # Full coinductive back-and-forth closure: implies Duplicator wins ALL k >= 0 rounds!
    for x1, y1, x2, y2 in R:
        for nx1 in range(n1):
            assert any((nx1, y1, nx2, y2) in R for nx2 in range(n2))
        for ny1 in range(n1):
            assert any((x1, ny1, x2, ny2) in R for ny2 in range(n2))
        for nx2 in range(n2):
            assert any((nx1, y1, nx2, y2) in R for nx1 in range(n1))
        for ny2 in range(n2):
            assert any((x1, ny1, x2, ny2) in R for ny1 in range(n1))

    return n1, n2, len(R)


def main():
    audit_self_ast()
    print("AST_AUDIT: PASS (zero floats, zero complex, zero ast.Div)")

    cases = [
        (False, False, False),
        (False, True, False),
        (False, False, True),
        (True, False, False),
        (True, True, False),
        (True, False, True),
    ]
    for tree, empty, disjoint_ab in cases:
        stats = build_and_check(
            use_tree_root=tree,
            include_empty_forest=empty,
            disjoint_ab=disjoint_ab,
        )
        print(
            "ALGEBRA tree={tree} empty={empty} disjoint_AB={disjoint_ab}: "
            "|H0|={H0} |V0|={V0} |H|={H} |V|={V} |idems|={idems} "
            "|dashv|={mainle} |tc(dashv)|={tc_mainle} "
            "f1={f1} f2={f2} acc={acc} -> PASS".format(**stats)
        )

    for tree in (False, True):
        n1, n2, rsize = verify_fo2_equivalence(use_tree_root=tree)
        print(
            "FO2_GAME tree={tree}: |F1|={n1} |F2|={n2} |R|={rsize} "
            "(coinductive all-k back-and-forth, incl. child) -> PASS".format(
                tree=tree, n1=n1, n2=n2, rsize=rsize
            )
        )

    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    sys.exit(main())
