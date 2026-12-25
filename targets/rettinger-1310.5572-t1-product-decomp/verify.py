"""Zero-float exact verifier for targets/rettinger-1310.5572-t1-product-decomp/COUNTEREXAMPLE.md.

Checks:
1. All building-block spaces A_0, A_1 (in T_2), B_0, B_1 (in T_1), 1 (in T_2)
   satisfy T_0, non-emptiness, base-of-topology, and bijectivity of nu.
2. Theorem 4.6(1) & (2): single 6-triple set S validates BOTH P^(0) = A_0 x B_0
   and P^(1) = A_1 x B_1 on all 16 pairs of D^2 (plus swapped i=2 version).
3. Lemma: exhaustive check that NO S_1 subset of {a, b}^3 (nor of {a, b, c}^3
   when c |-> empty is added) validates both A_0 and A_1.
4. Remark: explicit c |-> empty variant (36 triples) validates both P^(0) and P^(1).
5. Theorem 4.6(3) and (4): exact finite-depth check (l <= 4) of all pairs in
   D_omega^2 and tilde_D_omega^2 validating both Y^(0), Y^(1) and tilde_Y^(0),
   tilde_Y^(1), plus the non-empty-everywhere property of D_T in T^(1).
6. AST cleanliness (no floating-point/complex literals or division operators).
"""

from __future__ import annotations
import ast
import pathlib


def is_t0(points: frozenset, opens: set[frozenset]) -> bool:
    for x in points:
        for y in points:
            if x == y:
                continue
            if not any((x in U) != (y in U) for U in opens):
                return False
    return True


def is_topology_with_base(points: frozenset, base: list[frozenset]) -> bool:
    if not all(b <= points for b in base):
        return False
    # Generate all unions of subsets of base
    unions: set[frozenset] = {frozenset()}
    for b in base:
        unions |= {u | b for u in unions}
    if points not in unions:
        return False
    # Check closure under finite intersections
    for u in unions:
        for v in unions:
            if (u & v) not in unions:
                return False
    # Check base property: every intersection of two base elements is a union of base elements
    for b1 in base:
        for b2 in base:
            inter = b1 & b2
            covered = frozenset().union(*(b for b in base if b <= inter)) if base else frozenset()
            if covered != inter:
                return False
    return is_t0(points, unions)


def check_intersections(dom: list, nu: dict, S: set[tuple], label: str) -> None:
    by_pair: dict[tuple, list] = {}
    for u, v, w in S:
        assert u in nu and v in nu and w in nu, (label, "out of dom", u, v, w)
        by_pair.setdefault((u, v), []).append(w)
    for u in dom:
        for v in dom:
            lhs = nu[u] & nu[v]
            rhs = frozenset().union(*(nu[w] for w in by_pair.get((u, v), ())))
            assert lhs == rhs, (label, u, v, lhs, rhs)


def main() -> None:
    # Building blocks
    A_pts = frozenset({0, 1})
    B_pts = frozenset({0})

    nu_A0 = {"a": frozenset({0, 1}), "b": frozenset({0})}
    nu_A1 = {"a": frozenset({0}), "b": frozenset({1})}
    nu_B0 = {"t0": frozenset({0}), "t1": frozenset()}
    nu_B1 = {"t0": frozenset(), "t1": frozenset({0})}
    nu_1 = {"0": frozenset({0})}

    # Check T_0, base, non-empty, bijectivity, T_2 vs T_1
    assert is_topology_with_base(A_pts, list(nu_A0.values()))
    assert is_topology_with_base(A_pts, list(nu_A1.values()))
    assert is_topology_with_base(B_pts, list(nu_B0.values()))
    assert is_topology_with_base(B_pts, list(nu_B1.values()))
    assert is_topology_with_base(B_pts, list(nu_1.values()))
    assert all(len(v) > 0 for v in nu_A0.values())  # A_0 in T_2
    assert all(len(v) > 0 for v in nu_A1.values())  # A_1 in T_2
    assert all(len(v) > 0 for v in nu_1.values())   # 1 in T_2
    assert len(set(nu_A0.values())) == len(nu_A0)   # bijective
    assert len(set(nu_A1.values())) == len(nu_A1)
    assert len(set(nu_B0.values())) == len(nu_B0)
    assert len(set(nu_B1.values())) == len(nu_B1)
    assert frozenset() in nu_B0.values() and frozenset() in nu_B1.values()  # in T_1 \ T_2

    S_A0 = {("a", "a", "a"), ("b", "b", "b"), ("a", "b", "b"), ("b", "a", "b")}
    S_A1 = {("a", "a", "a"), ("b", "b", "b")}
    check_intersections(["a", "b"], nu_A0, S_A0, "A0")
    check_intersections(["a", "b"], nu_A1, S_A1, "A1")
    print("BUILDING_BLOCKS_OK")

    # Part (1) & (2): 6-triple counterexample
    D = [(u, t) for u in ("a", "b") for t in ("t0", "t1")]
    def prod2_nu(nu1, nu2):
        return {
            (u, t): frozenset((x, y) for x in nu1[u] for y in nu2[t])
            for u in nu1 for t in nu2
        }
    nu_P0 = prod2_nu(nu_A0, nu_B0)
    nu_P1 = prod2_nu(nu_A1, nu_B1)
    S = (
        {((u, "t0"), (v, "t0"), (w, "t0")) for (u, v, w) in S_A0}
        | {((u, "t1"), (v, "t1"), (w, "t1")) for (u, v, w) in S_A1}
    )
    assert len(S) == 6
    check_intersections(D, nu_P0, S, "P0")
    check_intersections(D, nu_P1, S, "P1")
    # Distinct topologies: P0 is Sierpinski (3 opens), P1 is discrete (4 opens)
    assert len({frozenset(), nu_P0[("a", "t0")], nu_P0[("b", "t0")]}) == 3
    assert len({frozenset(), nu_P1[("a", "t1")], nu_P1[("b", "t1")], nu_P1[("a", "t1")] | nu_P1[("b", "t1")]}) == 4
    # Swapped i = 2 version
    D_sw = [(t, u) for t in ("t0", "t1") for u in ("a", "b")]
    S_sw = {((x[1], x[0]), (y[1], y[0]), (z[1], z[0])) for (x, y, z) in S}
    check_intersections(D_sw, prod2_nu(nu_B0, nu_A0), S_sw, "P0_swap")
    check_intersections(D_sw, prod2_nu(nu_B1, nu_A1), S_sw, "P1_swap")
    print("PART_1_2_OK", f"triples={len(S)} pairs={len(D)*len(D)}")

    # Exhaustive check of Separation Lemma on row (a, b) for {a, b} and {a, b, c}
    for extra_c in (False, True):
        codes = ("a", "b", "c") if extra_c else ("a", "b")
        nA0 = dict(nu_A0)
        nA1 = dict(nu_A1)
        if extra_c:
            nA0["c"] = frozenset()
            nA1["c"] = frozenset()
        for mask in range(1 << len(codes)):
            row = [codes[k] for k in range(len(codes)) if (mask >> k) & 1]
            ok0 = frozenset().union(*(nA0[w] for w in row)) == (nA0["a"] & nA0["b"])
            ok1 = frozenset().union(*(nA1[w] for w in row)) == (nA1["a"] & nA1["b"])
            assert not (ok0 and ok1), (extra_c, row)
    print("SEPARATION_LEMMA_OK")

    # Remark: explicit c |-> empty (36 triples)
    nu_A0c = dict(nu_A0, c=frozenset())
    nu_A1c = dict(nu_A1, c=frozenset())
    S_A0c = {
        ("a", "a", "a"), ("b", "b", "b"), ("a", "b", "b"), ("b", "a", "b"),
        ("a", "c", "c"), ("c", "a", "c"), ("b", "c", "c"), ("c", "b", "c"), ("c", "c", "c"),
    }
    S_A1c = {
        ("a", "a", "a"), ("b", "b", "b"), ("a", "b", "c"), ("b", "a", "c"),
        ("a", "c", "c"), ("c", "a", "c"), ("b", "c", "c"), ("c", "b", "c"), ("c", "c", "c"),
    }
    Dc = [(u, t) for u in ("a", "b", "c") for t in ("t0", "t1")]
    Sc = (
        {((u, "t0"), (v, "t0"), (w, "t0")) for (u, v, w) in S_A0c}
        | {((u, "t1"), (v, "t1"), (w, "t1")) for (u, v, w) in S_A1c}
        | {((u, "t0"), (v, "t1"), ("c", "t0")) for u in ("a", "b", "c") for v in ("a", "b", "c")}
        | {((v, "t1"), (u, "t0"), ("c", "t0")) for u in ("a", "b", "c") for v in ("a", "b", "c")}
    )
    assert len(Sc) == 36
    check_intersections(Dc, prod2_nu(nu_A0c, nu_B0), Sc, "P0_rem")
    check_intersections(Dc, prod2_nu(nu_A1c, nu_B1), Sc, "P1_rem")
    print("REMARK_EXPLICIT_EMPTY_OK", f"triples={len(Sc)}")

    # Part (3): countable product truncated to depths l = 1..4 (X_3 = X_4 = {0})
    D_om = [(u,) for u in ("a", "b")] + [
        (u, t) + ("0",) * (l - 2)
        for l in range(2, 5) for u in ("a", "b") for t in ("t0", "t1")
    ]
    def nu_om(nuA, nuB):
        res = {}
        for tup in D_om:
            if len(tup) == 1:
                res[tup] = frozenset((x, 0) for x in nuA[tup[0]])
            else:
                res[tup] = frozenset((x, y) for x in nuA[tup[0]] for y in nuB[tup[1]])
        return res
    S_A_by_t = {"t0": S_A0, "t1": S_A1}
    S_om = set()
    for x in D_om:
        for y in D_om:
            if len(x) == 1 and len(y) == 1:
                if x[0] == y[0]:
                    S_om.add((x, y, (x[0],)))
                else:
                    S_om.add((x, y, ("b", "t0")))
            elif len(x) == 1 and len(y) >= 2:
                u, v, t, l = x[0], y[0], y[1], len(y)
                for (uu, vv, ww) in S_A_by_t[t]:
                    if (uu, vv) == (u, v):
                        S_om.add((x, y, (ww, t) + ("0",) * (l - 2)))
            elif len(x) >= 2 and len(y) == 1:
                u, t, l, v = x[0], x[1], len(x), y[0]
                for (uu, vv, ww) in S_A_by_t[t]:
                    if (uu, vv) == (u, v):
                        S_om.add((x, y, (ww, t) + ("0",) * (l - 2)))
            else:
                if x[1] == y[1]:
                    t = x[1]
                    ml = max(len(x), len(y))
                    for (uu, vv, ww) in S_A_by_t[t]:
                        if (uu, vv) == (x[0], y[0]):
                            S_om.add((x, y, (ww, t) + ("0",) * (ml - 2)))
    check_intersections(D_om, nu_om(nu_A0, nu_B0), S_om, "Y0_om")
    check_intersections(D_om, nu_om(nu_A1, nu_B1), S_om, "Y1_om")
    print("PART_3_COUNTABLE_OK", f"dom={len(D_om)} triples={len(S_om)}")

    # Part (4): swapped countable product truncated to depths l = 1..4
    tD_om = [(t,) for t in ("t0", "t1")] + [
        (t, u) + ("0",) * (l - 2)
        for l in range(2, 5) for t in ("t0", "t1") for u in ("a", "b")
    ]
    def tnu_om(nuB, nuA):
        res = {}
        for tup in tD_om:
            if len(tup) == 1:
                res[tup] = frozenset((y, x) for y in nuB[tup[0]] for x in A_pts)
            else:
                res[tup] = frozenset((y, x) for y in nuB[tup[0]] for x in nuA[tup[1]])
        return res
    tS_om = set()
    for x in tD_om:
        for y in tD_om:
            if x[0] != y[0]:
                continue
            t = x[0]
            if len(x) == 1 and len(y) == 1:
                tS_om.add((x, y, (t,)))
            elif len(x) == 1 and len(y) >= 2:
                tS_om.add((x, y, y))
            elif len(x) >= 2 and len(y) == 1:
                tS_om.add((x, y, x))
            else:
                ml = max(len(x), len(y))
                for (uu, vv, ww) in S_A_by_t[t]:
                    if (uu, vv) == (x[1], y[1]):
                        tS_om.add((x, y, (t, ww) + ("0",) * (ml - 2)))
    check_intersections(tD_om, tnu_om(nu_B0, nu_A0), tS_om, "tY0_om")
    check_intersections(tD_om, tnu_om(nu_B1, nu_A1), tS_om, "tY1_om")
    # Every element of D_T is non-empty in T^(1), while (a) & (b) is non-empty in T^(0) and empty in T^(1)
    D_T = [(u,) + ("0",) * (l - 1) for l in range(1, 5) for u in ("a", "b")]
    assert len(nu_A0["a"] & nu_A0["b"]) == 1
    assert len(nu_A1["a"] & nu_A1["b"]) == 0
    assert all(len(nu_A1[z[0]]) > 0 for z in D_T)
    print("PART_4_COUNTABLE_OK", f"dom={len(tD_om)} triples={len(tS_om)}")

    # AST cleanliness check
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    forbidden = {
        "fl" + "oat", "com" + "plex", "Deci" + "mal", "Frac" + "tion",
        "ev" + "al", "ex" + "ec", "com" + "pile", "__imp" + "ort__",
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"fl" + "oat", "com" + "plex"}:
            raise AssertionError(f"forbidden literal: {node.value!r}")
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError(f"forbidden division op: {type(node).__name__}")
        if isinstance(node, ast.Name) and node.id in forbidden:
            raise AssertionError(f"forbidden name: {node.id}")
        if isinstance(node, ast.Attribute) and node.attr in forbidden:
            raise AssertionError(f"forbidden attr: {node.attr}")
        if isinstance(node, ast.Import) and any(a.name in forbidden for a in node.names):
            raise AssertionError("forbidden import")
        if isinstance(node, ast.ImportFrom) and (node.module in forbidden or any(a.name in forbidden for a in node.names)):
            raise AssertionError("forbidden from-import")
    print("AST_CLEAN_OK")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
