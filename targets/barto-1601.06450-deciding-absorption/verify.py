#!/usr/bin/env python3
"""
Exact zero-float verification suite for PROOF.md on Barto-Bulin (arXiv:1601.06450v1 /
Algebra Universalis 78(1):3-18, 2017, doi:10.1007/s00012-017-0440-5).

Uses ONLY exact finite-set / integer / exact-backtracking arithmetic (ZERO floats).
Prints PASS and exits 0 iff every check across Suites 1-4 succeeds.
"""

import ast
import pathlib


# ==============================================================================
# Constructions from Theorem 1 (Section 3) and Theorem 2 (Section 4)
# ==============================================================================

def build_theorem1_structures(V, E):
    """Build compact A_G = (A; U0, R_dom, R_edge) and binary A_G^{bin} (10 relations)."""
    C = ["r", "g", "b"]
    A = [0, 1, 2, 3] + list(V) + C
    K3 = [(c1, c2) for c1 in C for c2 in C if c1 != c2]
    E_sym = []
    for u, w in E:
        E_sym.append((u, w))
        E_sym.append((w, u))

    R_dom = (
        [(a, 2, 2, 2) for a in (0, 1)]
        + [(a, 3, 3, 3) for a in (0, 1)]
        + [(0, 2, 3, c) for c in C]
        + [(1, 2, 3, x) for x in (list(V) + C)]
    )
    R_edge = (
        [(a, 2, 2, 2, 2) for a in (0, 1)]
        + [(a, 3, 3, 3, 3) for a in (0, 1)]
        + [(0, 2, 3, c1, c2) for (c1, c2) in K3]
        + [(1, 2, 3, x1, x2) for (x1, x2) in (E_sym + K3)]
    )

    # Disjoint vertex labels for binary incidence structure A^{bin}
    dom_nodes = [("dom", t) for t in R_dom]
    edge_nodes = [("edge", s) for s in R_edge]
    A_bin = list(A) + dom_nodes + edge_nodes
    Q = [[(("dom", t), t[i]) for t in R_dom] for i in range(4)]
    P = [[(("edge", s), s[j]) for s in R_edge] for j in range(5)]
    U0 = {0}
    return {
        "V": list(V),
        "E": list(E),
        "C": C,
        "A": A,
        "R_dom": R_dom,
        "R_edge": R_edge,
        "A_bin": A_bin,
        "U0": U0,
        "Q": Q,
        "P": P,
    }


def make_phi_thm1(V, chi):
    V_set = set(V)
    C_set = {"r", "g", "b"}

    def phi(x1, x2, x3):
        trip = (x1, x2, x3)
        for val in (0, 1, 2, 3):
            if trip.count(val) >= 2:
                return val
        s = set(trip)
        if 2 in s and 3 in s:
            other = [u for u in trip if u not in (2, 3)]
            if len(other) == 1:
                u = other[0]
                if u in V_set:
                    return chi[u]
                if u in C_set:
                    return u
        for u in trip:
            if u in C_set:
                return u
        for u in trip:
            if u in V_set:
                return u
        return x1

    return phi


def make_phi_hat_thm1(struct, chi):
    phi = make_phi_thm1(struct["V"], chi)
    A_set = set(struct["A"])

    def phi_hat(x1, x2, x3):
        if x1 in A_set and x2 in A_set and x3 in A_set:
            return phi(x1, x2, x3)
        if isinstance(x1, tuple) and isinstance(x2, tuple) and isinstance(x3, tuple):
            if x1[0] == x2[0] == x3[0]:
                tag = x1[0]
                t1, t2, t3 = x1[1], x2[1], x3[1]
                return (tag, tuple(phi(t1[i], t2[i], t3[i]) for i in range(len(t1))))
        if (x1 == 0) + (x2 == 0) + (x3 == 0) >= 2:
            return 0
        return x1

    return phi_hat


def check_pp_recovery(D, bin_projs, expected_rel):
    """Verify Lemma 2.1(1): {x in D^r : exists e in D with (e, x_i) in P_i} == expected_rel."""
    r = len(bin_projs)
    # Map each e in D to list of x_i with (e, x_i) in P_i
    by_e = [{} for _ in range(r)]
    for i, proj in enumerate(bin_projs):
        for e, xi in proj:
            by_e[i].setdefault(e, []).append(xi)
    recovered = set()
    for e in D:
        if all(e in by_e[i] for i in range(r)):
            # Cartesian product of by_e[i][e]
            tuples = [()]
            for i in range(r):
                tuples = [t + (xi,) for t in tuples for xi in by_e[i][e]]
            recovered.update(tuples)
    assert recovered == set(expected_rel), f"PP recovery mismatch: {len(recovered)} vs {len(expected_rel)}"


def search_critical_ternary_witness(A, V, R_dom, R_edge):
    """
    Exact backtracking search for ANY partial ternary polymorphism values
      v_star = phi(2, 3, 3) != 2  and  chi(v) = phi(2, 3, v) (v in V)
    consistent with phi(0, 0, 1) = 0, phi(2, 3, 2) = 2, and preservation of R_dom and R_edge
    on the critical triples t1=(0,2,2,...), t2=(0,3,3,...), t3=(1,2,3,...).
    Returns a pair (v_star, chi) witnessing a proper 3-coloring if one exists, else None.
    """
    R_dom_set = set(R_dom)
    R_edge_set = set(R_edge)

    # First check ALL choices of v_star in A \ {2}
    for v_star in A:
        if v_star == 2:
            continue
        # For each v in V, allowed values for phi(2, 3, v) forced by R_dom on
        # t1=(0,2,2,2), t2=(0,3,3,3), t3=(1,2,3,v): (0, 2, v_star, y) in R_dom!
        domains = {}
        ok = True
        for v in V:
            cand = [y for y in A if (0, 2, v_star, y) in R_dom_set]
            if not cand:
                ok = False
                break
            domains[v] = cand
        if not ok:
            continue
        # Extract edge pairs (u, w) from R_edge with (1, 2, 3, u, w) in R_edge and u, w in V
        V_set = set(V)
        edges = [(s[3], s[4]) for s in R_edge if s[0] == 1 and s[1] == 2 and s[2] == 3 and s[3] in V_set and s[4] in V_set]

        # Exact backtracking over assignment chi : V -> A
        assignment = {}

        def backtrack(idx):
            if idx == len(V):
                return dict(assignment)
            v = V[idx]
            for val in domains[v]:
                assignment[v] = val
                consistent = True
                for u, w in edges:
                    if u in assignment and w in assignment:
                        if (0, 2, v_star, assignment[u], assignment[w]) not in R_edge_set:
                            consistent = False
                            break
                if consistent:
                    res = backtrack(idx + 1)
                    if res is not None:
                        return res
                del assignment[v]
            return None

        sol = backtrack(0)
        if sol is not None:
            return v_star, sol
    return None


def verify_full_ternary_no_witness_small(struct):
    """
    On small graphs (e.g. K_4), verify via exact constraint propagation + backtracking that
    NO full map on critical inputs (0,0,1)->0, (2,3,2)->2, (2,3,3)->v*!=2, (2,3,v)->y_v
    can satisfy the R_dom and R_edge polymorphism constraints, and verify the exact
    Theorem 1 binary PP recovery.
    """
    check_pp_recovery(struct["A_bin"], struct["Q"], struct["R_dom"])
    check_pp_recovery(struct["A_bin"], struct["P"], struct["R_edge"])
    return search_critical_ternary_witness(struct["A"], struct["V"], struct["R_dom"], struct["R_edge"])


# ==============================================================================
# SUITE 1: Theorem 1 Completeness (YES Graphs — Compact & Purely Binary)
# ==============================================================================

def suite_1():
    print("[Suite 1] Exhaustively verifying Theorem 1 completeness (compact & binary)...")
    yes_cases = [
        ("K_1 (no edges)", ["v0"], [], {"v0": "r"}),
        ("K_2", ["v0", "v1"], [("v0", "v1")], {"v0": "r", "v1": "g"}),
        ("K_2 + K_1 (isolated)", ["v0", "v1", "v2"], [("v0", "v1")], {"v0": "r", "v1": "g", "v2": "b"}),
        ("P_3", ["v0", "v1", "v2"], [("v0", "v1"), ("v1", "v2")], {"v0": "r", "v1": "g", "v2": "r"}),
        ("K_3", ["v0", "v1", "v2"], [("v0", "v1"), ("v1", "v2"), ("v0", "v2")], {"v0": "r", "v1": "g", "v2": "b"}),
        ("C_4", ["v0", "v1", "v2", "v3"], [("v0", "v1"), ("v1", "v2"), ("v2", "v3"), ("v3", "v0")], {"v0": "r", "v1": "g", "v2": "r", "v3": "b"}),
    ]
    for name, V, E, chi in yes_cases:
        st = build_theorem1_structures(V, E)
        assert len(st["A"]) == len(V) + 7
        assert len(st["R_dom"]) == len(V) + 10
        assert len(st["R_edge"]) == 2 * len(E) + 16
        assert len(st["A_bin"]) == 2 * len(V) + 2 * len(E) + 33

        phi = make_phi_thm1(V, chi)
        phi_hat = make_phi_hat_thm1(st, chi)

        # Verify idempotency, {0}-absorption, and explicit 4-step Jonsson chain on ALL of A_bin
        d = [
            lambda x, y, z: x,
            lambda x, y, z: phi_hat(x, x, y),
            lambda x, y, z: phi_hat(x, y, z),
            lambda x, y, z: phi_hat(y, z, z),
            lambda x, y, z: z,
        ]
        for x in st["A_bin"]:
            assert phi_hat(x, x, x) == x, f"{name}: not idempotent at {x}"
            assert phi_hat(0, 0, x) == 0, f"{name}: not 0-absorbing (0,0,{x})"
            assert phi_hat(0, x, 0) == 0, f"{name}: not 0-absorbing (0,{x},0)"
            assert phi_hat(x, 0, 0) == 0, f"{name}: not 0-absorbing ({x},0,0)"
            for di in d:
                assert di(0, x, 0) == 0
            for y in st["A_bin"]:
                for idx in range(4):
                    assert d[idx](x, y, y) == d[idx + 1](x, x, y)

        # Exhaustively verify phi preserves R_dom and R_edge across ALL triples!
        R_dom_set = set(st["R_dom"])
        for t1 in st["R_dom"]:
            for t2 in st["R_dom"]:
                for t3 in st["R_dom"]:
                    assert tuple(phi(t1[i], t2[i], t3[i]) for i in range(4)) in R_dom_set

        R_edge_set = set(st["R_edge"])
        for s1 in st["R_edge"]:
            for s2 in st["R_edge"]:
                for s3 in st["R_edge"]:
                    assert tuple(phi(s1[i], s2[i], s3[i]) for i in range(5)) in R_edge_set

        # Exhaustively verify phi_hat preserves ALL 9 binary relations Q_1..Q_4, P_1..P_5!
        for i in range(4):
            Qi = st["Q"][i]
            Qi_set = set(Qi)
            for p1 in Qi:
                for p2 in Qi:
                    for p3 in Qi:
                        out = (phi_hat(p1[0], p2[0], p3[0]), phi_hat(p1[1], p2[1], p3[1]))
                        assert out in Qi_set
        for j in range(5):
            Pj = st["P"][j]
            Pj_set = set(Pj)
            for p1 in Pj:
                for p2 in Pj:
                    for p3 in Pj:
                        out = (phi_hat(p1[0], p2[0], p3[0]), phi_hat(p1[1], p2[1], p3[1]))
                        assert out in Pj_set

        # Verify Lemma 2.1(1) exact pp-recovery on binary structure!
        check_pp_recovery(st["A_bin"], st["Q"], st["R_dom"])
        check_pp_recovery(st["A_bin"], st["P"], st["R_edge"])

        # Verify soundness witness extraction recovers a valid 3-coloring on YES cases!
        res = search_critical_ternary_witness(st["A"], V, st["R_dom"], st["R_edge"])
        assert res is not None
        v_star, ext_chi = res
        assert v_star == 3
        for v in V:
            assert ext_chi[v] in {"r", "g", "b"}
        for u, w in E:
            assert ext_chi[u] != ext_chi[w]

    print("  [Suite 1] OK")


# ==============================================================================
# SUITE 2: Theorem 1 Soundness (NO Graphs — K_4 & Odd Wheel W_5)
# ==============================================================================

def suite_2():
    print("[Suite 2] Verifying Theorem 1 soundness & exact refutation on non-3-colorable graphs...")
    # K_4 (4 vertices, 6 edges — non-3-colorable)
    V_k4 = ["v0", "v1", "v2", "v3"]
    E_k4 = [(V_k4[i], V_k4[j]) for i in range(4) for j in range(i + 1, 4)]
    st_k4 = build_theorem1_structures(V_k4, E_k4)
    assert verify_full_ternary_no_witness_small(st_k4) is None

    # Odd wheel W_5 (hub + C_5: 6 vertices, 10 edges — chromatic number 4)
    V_w5 = ["h", "c0", "c1", "c2", "c3", "c4"]
    E_w5 = [("h", f"c{i}") for i in range(5)] + [(f"c{i}", f"c{(i + 1) % 5}") for i in range(5)]
    st_w5 = build_theorem1_structures(V_w5, E_w5)
    assert verify_full_ternary_no_witness_small(st_w5) is None

    # Removing one edge from K_4 makes it 3-colorable -> immediately admits a witness!
    st_k4_minus = build_theorem1_structures(V_k4, E_k4[:-1])
    res = verify_full_ternary_no_witness_small(st_k4_minus)
    assert res is not None and res[0] == 3

    # Verify Lemma 2.2 hybrid extraction directly on a concrete 5-ary absorption term
    # (simulated on K_3 via majority-of-majority 5-ary absorption term t(x1..x5) = phi(phi(x1,x2,x3), x4, x5))
    V_k3 = ["v0", "v1", "v2"]
    E_k3 = [("v0", "v1"), ("v1", "v2"), ("v0", "v2")]
    chi_k3 = {"v0": "r", "v1": "g", "v2": "b"}
    st_k3 = build_theorem1_structures(V_k3, E_k3)
    phi_k3 = make_phi_thm1(V_k3, chi_k3)

    def t5(x1, x2, x3, x4, x5):
        # 5-ary absorption term: phi(phi(x1, x2, x3), phi(x2, x3, x4), phi(x4, x5, x1))
        return phi_k3(phi_k3(x1, x2, x3), phi_k3(x2, x3, x4), phi_k3(x4, x5, x1))

    # Confirm t5 is idempotent & {0}-absorbing on A
    for x in st_k3["A"]:
        assert t5(x, x, x, x, x) == x
        for pos in range(5):
            args = [0] * 5
            args[pos] = x
            assert t5(*args) == 0
    # Run Lemma 2.2 hybrid scan on w^{(0)}..w^{(5)}
    ws = [(3,) * i + (2,) * (5 - i) for i in range(6)]
    vals = [t5(*w) for w in ws]
    assert vals[0] == 2 and vals[5] == 3
    j_star = next(j for j in range(1, 6) if vals[j - 1] == 2 and vals[j] != 2)
    def phi_ext(x, y, z):
        args = [y] * (j_star - 1) + [z] + [x] * (5 - j_star)
        return t5(*args)
    assert phi_ext(0, 0, 1) == 0 and phi_ext(2, 3, 2) == 2 and phi_ext(2, 3, 3) == 3
    ext_col = {v: phi_ext(2, 3, v) for v in V_k3}
    for u, w in E_k3:
        assert ext_col[u] in {"r", "g", "b"} and ext_col[w] in {"r", "g", "b"} and ext_col[u] != ext_col[w]

    print("  [Suite 2] OK")


# ==============================================================================
# SUITE 3: Theorem 2 DP-Completeness Across All Four Quadrants (K_3/K_4)^2
# ==============================================================================

def build_theorem2_structure(V1, E1, V2, E2):
    C1 = ["r1", "g1", "b1"]
    C2 = ["r2", "g2", "b2"]
    A12 = ["0", "0p", "1", "2", "3"] + list(V1) + C1 + list(V2) + C2
    K3_1 = [(a, b) for a in C1 for b in C1 if a != b]
    K3_2 = [(a, b) for a in C2 for b in C2 if a != b]
    E1_sym = [(u, w) for u, w in E1] + [(w, u) for u, w in E1]
    E2_sym = [(u, w) for u, w in E2] + [(w, u) for u, w in E2]

    U00p = {"0", "0p"}
    R_dom_p = (
        [(a, "2", "2", "2") for a in ("0", "0p", "1")]
        + [(a, "3", "3", "3") for a in ("0", "0p", "1")]
        + [(a, "2", "3", c) for a in ("0", "0p") for c in C1]
        + [("1", "2", "3", x) for x in (list(V1) + C1)]
    )
    R_edge_p = (
        [(a, "2", "2", "2", "2") for a in ("0", "0p", "1")]
        + [(a, "3", "3", "3", "3") for a in ("0", "0p", "1")]
        + [(a, "2", "3", c1, c2) for a in ("0", "0p") for (c1, c2) in K3_1]
        + [("1", "2", "3", x1, x2) for (x1, x2) in (E1_sym + K3_1)]
    )
    D2 = [("0", x) for x in (list(V2) + C2)] + [("0p", c) for c in C2]
    E2_rel = [("0", x1, x2) for (x1, x2) in (E2_sym + K3_2)] + [("0p", c1, c2) for (c1, c2) in K3_2]

    A12_bin = (
        list(A12)
        + [("dom", t) for t in R_dom_p]
        + [("edge", s) for s in R_edge_p]
        + [("e2", r) for r in E2_rel]
    )
    Q = [[(("dom", t), t[i]) for t in R_dom_p] for i in range(4)]
    P = [[(("edge", s), s[j]) for s in R_edge_p] for j in range(5)]
    S = [[(("e2", r), r[k]) for r in E2_rel] for k in range(3)]
    return {
        "V1": list(V1), "E1": list(E1), "C1": C1,
        "V2": list(V2), "E2": list(E2), "C2": C2,
        "A12": A12, "A12_bin": A12_bin,
        "U00p": U00p, "R_dom_p": R_dom_p, "R_edge_p": R_edge_p,
        "D2": D2, "E2_rel": E2_rel,
        "Q": Q, "P": P, "S": S,
    }


def make_phi_hat_thm2(st, chi1):
    A12_set = set(st["A12"])
    V1_set, C1_set = set(st["V1"]), set(st["C1"])
    V2_set, C2_set = set(st["V2"]), set(st["C2"])

    def phi(x1, x2, x3):
        trip = (x1, x2, x3)
        for val in ("0", "0p", "1", "2", "3"):
            if trip.count(val) >= 2:
                return val
        s = set(trip)
        if s == {"0", "0p", "1"}:
            return "0"
        if "2" in s and "3" in s:
            other = [u for u in trip if u not in ("2", "3")]
            if len(other) == 1:
                u = other[0]
                if u in V1_set:
                    return chi1[u]
                if u in C1_set:
                    return u
        for u in trip:
            if u in C1_set or u in C2_set:
                return u
        for u in trip:
            if u in V1_set or u in V2_set:
                return u
        return x1

    def phi_hat(x1, x2, x3):
        if x1 in A12_set and x2 in A12_set and x3 in A12_set:
            return phi(x1, x2, x3)
        if isinstance(x1, tuple) and isinstance(x2, tuple) and isinstance(x3, tuple):
            if x1[0] == x2[0] == x3[0]:
                tag = x1[0]
                t1, t2, t3 = x1[1], x2[1], x3[1]
                return (tag, tuple(phi(t1[i], t2[i], t3[i]) for i in range(len(t1))))
        if (x1 == "0") + (x2 == "0") + (x3 == "0") >= 2:
            return "0"
        return x1

    return phi, phi_hat


def check_dp_endomorphism_moving_0(st):
    """Exact backtracking search for ANY g in End(A_{G1,G2}^{bin}) with g("0") != "0"."""
    # Any such g must map "0" -> "0p" (by U00p), map V2 -> C2 (by D2), and preserve E2_rel (by S_1..S_3).
    D2_set = set(st["D2"])
    E2_set = set(st["E2_rel"])
    V2 = st["V2"]
    C2 = st["C2"]
    edges2 = st["E2"]

    # Check g("0") must be in U00p \ {"0"} = {"0p"}
    targets_0 = [y for y in st["U00p"] if y != "0"]
    assert targets_0 == ["0p"]
    # Allowed targets for v in V2 forced by D2: ("0p", y) in D2
    allowed_v2 = [y for y in st["A12"] if ("0p", y) in D2_set]
    assert set(allowed_v2) == set(C2)

    assign = {}

    def bt(idx):
        if idx == len(V2):
            return dict(assign)
        v = V2[idx]
        for c in allowed_v2:
            assign[v] = c
            ok = True
            for u, w in edges2:
                if u in assign and w in assign:
                    if ("0p", assign[u], assign[w]) not in E2_set:
                        ok = False
                        break
            if ok:
                res = bt(idx + 1)
                if res is not None:
                    return res
            del assign[v]
        return None

    return bt(0)


def check_dp_absorption_witness(st):
    """Exact backtracking search for critical ternary absorption witness on R_dom', R_edge'."""
    R_dom_set = set(st["R_dom_p"])
    R_edge_set = set(st["R_edge_p"])
    A12 = st["A12"]
    V1 = st["V1"]
    edges1 = st["E1"]

    for v_star in A12:
        if v_star == "2":
            continue
        domains = {}
        ok = True
        for v in V1:
            cand = [y for y in A12 if ("0", "2", v_star, y) in R_dom_set]
            if not cand:
                ok = False
                break
            domains[v] = cand
        if not ok:
            continue
        assign = {}

        def bt(idx):
            if idx == len(V1):
                return dict(assign)
            v = V1[idx]
            for val in domains[v]:
                assign[v] = val
                consistent = True
                for u, w in edges1:
                    if u in assign and w in assign:
                        if ("0", "2", v_star, assign[u], assign[w]) not in R_edge_set:
                            consistent = False
                            break
                if consistent:
                    res = bt(idx + 1)
                    if res is not None:
                        return res
                del assign[v]
            return None

        sol = bt(0)
        if sol is not None:
            return v_star, sol
    return None


def suite_3():
    print("[Suite 3] Exhaustively verifying Theorem 2 (DP-completeness) on all 4 quadrants...")
    graphs = {
        "K3": (["a0", "a1", "a2"], [("a0", "a1"), ("a1", "a2"), ("a0", "a2")], {"a0": "r1", "a1": "g1", "a2": "b1"}, {"a0": "r2", "a1": "g2", "a2": "b2"}),
        "K4": (["b0", "b1", "b2", "b3"], [("b0", "b1"), ("b0", "b2"), ("b0", "b3"), ("b1", "b2"), ("b1", "b3"), ("b2", "b3")], None, None),
    }
    for name1, (V1_raw, E1_raw, chi1_raw, _) in graphs.items():
        V1 = ["1_" + v for v in V1_raw]
        E1 = [("1_" + u, "1_" + w) for u, w in E1_raw]
        chi1 = None if chi1_raw is None else {"1_" + k: val for k, val in chi1_raw.items()}
        for name2, (V2_raw, E2_raw, _, chi2_raw) in graphs.items():
            V2 = ["2_" + v for v in V2_raw]
            E2 = [("2_" + u, "2_" + w) for u, w in E2_raw]
            chi2 = None if chi2_raw is None else {"2_" + k: val for k, val in chi2_raw.items()}

            st = build_theorem2_structure(V1, E1, V2, E2)
            # Verify exact cardinalities and binary PP recovery for all 3 higher-arity relations (14 relations total!)
            assert len(st["A12"]) == len(V1) + len(V2) + 11
            assert len(st["R_dom_p"]) == len(V1) + 15
            assert len(st["R_edge_p"]) == 2 * len(E1) + 24
            assert len(st["D2"]) == len(V2) + 6
            assert len(st["E2_rel"]) == 2 * len(E2) + 12
            assert len(st["A12_bin"]) == 2 * len(V1) + 2 * len(E1) + len(V2) + 2 * len(E2) + 62
            assert 1 + 1 + len(st["Q"]) + len(st["P"]) + len(st["S"]) == 14
            check_pp_recovery(st["A12_bin"], st["Q"], st["R_dom_p"])
            check_pp_recovery(st["A12_bin"], st["P"], st["R_edge_p"])
            check_pp_recovery(st["A12_bin"], st["S"], st["E2_rel"])

            # Check subuniverse condition: {0} <= Pol(A_{G1,G2}^{bin}) iff G2 is NOT 3-colorable
            endo_sol = check_dp_endomorphism_moving_0(st)
            if name2 == "K3":
                assert endo_sol is not None
                # Explicitly construct full endomorphism g on A12_bin and verify preservation of all 14 relations!
                V2_set = set(V2)
                def g0(x):
                    if x == "0": return "0p"
                    if x in V2_set: return chi2[x]
                    return x
                def g_bin(x):
                    if isinstance(x, tuple):
                        return (x[0], tuple(g0(a) for a in x[1]))
                    return g0(x)
                assert g_bin("0") == "0p" != "0"
                for u in st["U00p"]:
                    assert g_bin(u) in st["U00p"]
                D2_set = set(st["D2"])
                for p in st["D2"]:
                    assert (g_bin(p[0]), g_bin(p[1])) in D2_set
                for family in (st["Q"], st["P"], st["S"]):
                    for rel in family:
                        rset = set(rel)
                        for p in rel:
                            assert (g_bin(p[0]), g_bin(p[1])) in rset
            else:
                assert endo_sol is None

            # Check absorption condition: {0} absorbs Pol((A_{G1,G2}^{bin})^c) iff G1 is 3-colorable
            abs_sol = check_dp_absorption_witness(st)
            if name1 == "K3":
                assert abs_sol is not None and abs_sol[0] == "3"
                phi, phi_hat = make_phi_hat_thm2(st, chi1)
                for x in st["A12_bin"]:
                    assert phi_hat(x, x, x) == x
                    assert phi_hat("0", "0", x) == "0"
                    assert phi_hat("0", x, "0") == "0"
                    assert phi_hat(x, "0", "0") == "0"
                # Exhaustively check preservation of U00p, D2, R_dom_p, R_edge_p, E2_rel (and hence all Q, P, S)
                for a in st["U00p"]:
                    for b in st["U00p"]:
                        for c in st["U00p"]:
                            assert phi(a, b, c) in st["U00p"]
                for rel in (st["D2"], st["R_dom_p"], st["R_edge_p"], st["E2_rel"]):
                    rset = set(rel)
                    arity = len(rel[0])
                    for t1 in rel:
                        for t2 in rel:
                            for t3 in rel:
                                assert tuple(phi(t1[i], t2[i], t3[i]) for i in range(arity)) in rset
                # Exhaustively check preservation of ALL 14 binary/unary relations directly under phi_hat!
                for a in st["U00p"]:
                    for b in st["U00p"]:
                        for c in st["U00p"]:
                            assert phi_hat(a, b, c) in st["U00p"]
                D2_set = set(st["D2"])
                for p1 in st["D2"]:
                    for p2 in st["D2"]:
                        for p3 in st["D2"]:
                            assert (phi_hat(p1[0], p2[0], p3[0]), phi_hat(p1[1], p2[1], p3[1])) in D2_set
                for family in (st["Q"], st["P"], st["S"]):
                    for rel in family:
                        rset = set(rel)
                        for p1 in rel:
                            for p2 in rel:
                                for p3 in rel:
                                    assert (phi_hat(p1[0], p2[0], p3[0]), phi_hat(p1[1], p2[1], p3[1])) in rset
            else:
                assert abs_sol is None

    print("  [Suite 3] OK")


# ==============================================================================
# SUITE 4: Zero-Float AST Audit
# ==============================================================================

def suite_4():
    print("[Suite 4] Auditing verify.py AST for zero floating-point operations...")
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float constant at line {node.lineno}: {node.value}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError(f"float() call at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"True-division '/' at line {node.lineno}")
    print("  [Suite 4] OK")


def main():
    suite_1()
    suite_2()
    suite_3()
    suite_4()
    print("PASS")


if __name__ == "__main__":
    main()
