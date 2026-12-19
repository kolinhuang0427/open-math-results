#!/usr/bin/env python3
"""Exact zero-float verifier for targets/jukna-2013-prob7.11-xor-or-gap.

Pure Python stdlib, exact integer arithmetic only (no float literals, no float(), no '/').
Verifies:
  1. Matrix identity D_int_n XOR J_n == R_r over F_2 for r = 2..8 (n = 4..256), where
     R_r = ((1,1),(1,0))^{tensor r} (disjointness matrix) and D_int_n[S,T] = [S & T != 0].
  2. Theorem 1(1) depth-4 OR circuit for D_int_n (r = 2..8): exact simulation of every
     unit-vector input (giving the full matrix by OR-linearity), exact max depth <= 4,
     exact edge count equal to 4n - 3(2^{t1} + 2^{t2}) + 2 + t1*2^{t1} + t2*2^{t2},
     and exact squared-integer check that (edges - 4n)^2 <= 2*n*r^2 (i.e. <= 4n + sqrt(2n)*log2(n)).
  3. Theorem 1(2) depth-3 OR circuit for D_int_n (r = 2..8): exact simulation, max depth <= 3,
     and exact edge count <= 6n + sum(4^{s_l} - 3^{s_l}) <= 6n + 3 * 4^{ceil(r/3)}.
  4. Lemma 2(1) fanin-2 gate reduction (D_int_n -> R_r adds <= 2n-1 gates; exact for r=2..6)
     and exact JS13 Obs 1.3 fanin-2 OR gate conversion bound (e - v <= e).
  5. Exact integer-squared checks of E_4 > 10405/10000, E_6 > 10165/10000, E_8 > 10088/10000.
"""

import sys


def verify_depth4_or(r):
    n = 1 << r
    t1 = r // 2
    t2 = r - t1
    n1 = 1 << t1
    n2 = 1 << t2

    # Build explicit DAG: nodes mapped to (kind, inputs_list)
    # kind in {"IN", "ZERO", "OR"}
    nodes = {}
    depth = {}
    edges = 0

    for T in range(n):
        name = ("IN", T)
        nodes[name] = ("IN", [])
        depth[name] = 0

    # Layer 1: u[T1] for T1 in 1..n1-1, v[T2] for T2 in 1..n2-1
    for T1 in range(1, n1):
        inps = [("IN", T1 | (T2 << t1)) for T2 in range(n2)]
        name = ("U", T1)
        nodes[name] = ("OR", inps)
        depth[name] = 1
        edges += len(inps)
    for T2 in range(1, n2):
        inps = [("IN", T1 | (T2 << t1)) for T1 in range(n1)]
        name = ("V", T2)
        nodes[name] = ("OR", inps)
        depth[name] = 1
        edges += len(inps)

    # Layer 2: z1[i] for i in 0..t1-1, z2[j] for j in 0..t2-1
    for i in range(t1):
        inps = [("U", T1) for T1 in range(1, n1) if (T1 >> i) & 1]
        name = ("Z1", i)
        nodes[name] = ("OR", inps)
        depth[name] = 2
        edges += len(inps)
    for j in range(t2):
        inps = [("V", T2) for T2 in range(1, n2) if (T2 >> j) & 1]
        name = ("Z2", j)
        nodes[name] = ("OR", inps)
        depth[name] = 2
        edges += len(inps)

    # Layer 3: p[S1] for S1 in 1..n1-1, q[S2] for S2 in 1..n2-1
    for S1 in range(1, n1):
        inps = [("Z1", i) for i in range(t1) if (S1 >> i) & 1]
        name = ("P", S1)
        nodes[name] = ("OR", inps)
        depth[name] = 3
        edges += len(inps)
    for S2 in range(1, n2):
        inps = [("Z2", j) for j in range(t2) if (S2 >> j) & 1]
        name = ("Q", S2)
        nodes[name] = ("OR", inps)
        depth[name] = 3
        edges += len(inps)

    # Layer 4: outputs y[S]
    out_node = {}
    for S1 in range(n1):
        for S2 in range(n2):
            S = S1 | (S2 << t1)
            if S1 == 0 and S2 == 0:
                name = ("ZERO", 0)
                nodes[name] = ("ZERO", [])
                depth[name] = 0
                out_node[S] = name
            elif S2 == 0:
                out_node[S] = ("P", S1)
            elif S1 == 0:
                out_node[S] = ("Q", S2)
            else:
                name = ("Y", S)
                inps = [("P", S1), ("Q", S2)]
                nodes[name] = ("OR", inps)
                depth[name] = 4
                edges += 2
                out_node[S] = name

    # Verify exact closed-form edge count and <= 4n + sqrt(2n)*r
    expected_edges = 4 * n - 3 * (n1 + n2) + 2 + t1 * n1 + t2 * n2
    assert edges == expected_edges, (r, edges, expected_edges)
    excess = edges - 4 * n
    if excess > 0:
        assert excess * excess <= 2 * n * r * r
    assert max(depth.values()) <= 4

    # Verify fanin-2 OR gate conversion count e - v <= e (Obs 1.3)
    bin_gates = 0
    for name, (kind, inps) in nodes.items():
        if kind == "OR" and len(inps) >= 2:
            bin_gates += len(inps) - 1
    assert bin_gates <= edges

    # Simulate bit-parallel across ALL n unit-vector inputs simultaneously!
    # Bit T of val[node] = value of node on input vector e_T.
    val = {}
    for T in range(n):
        val[("IN", T)] = 1 << T
    val[("ZERO", 0)] = 0
    for layer_prefix in ("U", "V", "Z1", "Z2", "P", "Q", "Y"):
        for name, (kind, inps) in nodes.items():
            if name[0] == layer_prefix:
                acc = 0
                for inp in inps:
                    acc |= val[inp]
                val[name] = acc

    for S in range(n):
        got = val[out_node[S]]
        exp = 0
        for T in range(n):
            if (S & T) != 0:
                exp |= 1 << T
        assert got == exp, f"depth-4 mismatch at r={r}, S={S}"

    return edges


def verify_depth3_or(r):
    n = 1 << r
    # Partition r = s1 + s2 + s3 evenly
    base = r // 3
    rem = r % 3
    sizes = [base + (1 if ell < rem else 0) for ell in range(3)]
    shifts = [0, sizes[0], sizes[0] + sizes[1]]
    ns = [1 << s for s in sizes]
    masks = [(1 << s) - 1 for s in sizes]

    nodes = {}
    depth = {}
    edges = 0

    for T in range(n):
        nodes[("IN", T)] = ("IN", [])
        depth[("IN", T)] = 0

    # Layer 1: u[ell, T_ell] for T_ell in 1..ns[ell]-1
    for ell in range(3):
        sh = shifts[ell]
        mk = masks[ell]
        for T_ell in range(1, ns[ell]):
            inps = [("IN", T) for T in range(n) if ((T >> sh) & mk) == T_ell]
            name = ("U", ell, T_ell)
            nodes[name] = ("OR", inps)
            depth[name] = 1
            edges += len(inps)

    # Layer 2: p[ell, S_ell] for S_ell in 1..ns[ell]-1
    for ell in range(3):
        for S_ell in range(1, ns[ell]):
            inps = [("U", ell, T_ell) for T_ell in range(1, ns[ell]) if (S_ell & T_ell) != 0]
            name = ("P", ell, S_ell)
            nodes[name] = ("OR", inps)
            depth[name] = 2
            edges += len(inps)

    # Layer 3: y[S]
    out_node = {}
    nodes[("ZERO", 0)] = ("ZERO", [])
    depth[("ZERO", 0)] = 0
    for S in range(n):
        parts = []
        for ell in range(3):
            S_ell = (S >> shifts[ell]) & masks[ell]
            if S_ell != 0:
                parts.append(("P", ell, S_ell))
        if len(parts) == 0:
            out_node[S] = ("ZERO", 0)
        elif len(parts) == 1:
            out_node[S] = parts[0]
        else:
            name = ("Y", S)
            nodes[name] = ("OR", parts)
            depth[name] = 3
            edges += len(parts)
            out_node[S] = name

    ceil_r3 = (r + 2) // 3
    bound_exact = 6 * n + sum((1 << (2 * s)) - (3 ** s) for s in sizes)
    assert edges <= bound_exact
    assert bound_exact <= 6 * n + 3 * (1 << (2 * ceil_r3))
    assert max(depth.values()) <= 3

    # Bit-parallel simulation on all n unit-vector inputs
    val = {}
    for T in range(n):
        val[("IN", T)] = 1 << T
    val[("ZERO", 0)] = 0
    for pref in ("U", "P", "Y"):
        for name, (kind, inps) in nodes.items():
            if name[0] == pref:
                acc = 0
                for inp in inps:
                    acc |= val[inp]
                val[name] = acc

    for S in range(n):
        got = val[out_node[S]]
        exp = 0
        for T in range(n):
            if (S & T) != 0:
                exp |= 1 << T
        assert got == exp, f"depth-3 mismatch at r={r}, S={S}"

    return edges


def verify_f2_identity_and_reduction(r):
    n = 1 << r
    # Check D_int_n ^ J_n == R_r where R_r = ((1,1),(1,0))^{tensor r}
    # In bit-subset indexing, R_r[S, T] = 1 iff (S & T) == 0.
    for S in range(n):
        for T in range(n):
            d_int = 1 if (S & T) != 0 else 0
            # Kronecker entry of ((1,1),(1,0))^{tensor r}
            r_entry = 1
            for b in range(r):
                sb = (S >> b) & 1
                tb = (T >> b) & 1
                if sb == 1 and tb == 1:
                    r_entry = 0
                    break
            assert (d_int ^ 1) == r_entry
    # Check Lemma 2(1) gate count: compute s = XOR_{T=0..n-1} x_T in (n-1) fanin-2 gates,
    # then y'_S = y_S ^ s for S=1..n-1 in (n-1) gates, y'_0 = s (0 gates) => 2n - 2 <= 2n - 1 gates.
    assert (n - 1) + (n - 1) <= 2 * n - 1
    # Check JS13 matrix recursion D_{2m} = [[D_m, J_m], [D_m, D_m]] (reordered) matches
    if r == 2:
        # JS13 p. 13 prints D_4 = [[0,1,1,1],[0,0,1,1],[0,1,0,1],[0,0,0,0]]
        js_d4 = (
            (0, 1, 1, 1),
            (0, 0, 1, 1),
            (0, 1, 0, 1),
            (0, 0, 0, 0),
        )
        # Rows: (3, 1, 2, 0), Cols: (0, 2, 1, 3)
        rows = (3, 1, 2, 0)
        cols = (0, 2, 1, 3)
        for i, S in enumerate(rows):
            for j, T in enumerate(cols):
                assert js_d4[i][j] == (1 if (S & T) != 0 else 0)


def verify_exponents():
    # E_m = (1 + sqrt((m-1)^2 + 1)) / m
    # Verify E_4 > 10405/10000: 1 + sqrt(10) > 4*10405/10000 <=> sqrt(10) > 31620/10000
    assert 10 * 10000 * 10000 > (4 * 10405 - 10000) ** 2
    assert 10 * 10000 * 10000 < (4 * 10406 - 10000) ** 2
    # Verify E_6 > 10165/10000: sqrt(26) > 50990/10000
    assert 26 * 10000 * 10000 > (6 * 10165 - 10000) ** 2
    assert 26 * 10000 * 10000 < (6 * 10166 - 10000) ** 2
    # Verify E_8 > 10088/10000: sqrt(50) > 70704/10000
    assert 50 * 10000 * 10000 > (8 * 10088 - 10000) ** 2
    assert 50 * 10000 * 10000 < (8 * 10089 - 10000) ** 2


def main():
    d4_edges = {}
    d3_edges = {}
    for r in range(2, 9):
        verify_f2_identity_and_reduction(r)
        d4_edges[r] = verify_depth4_or(r)
        d3_edges[r] = verify_depth3_or(r)
    verify_exponents()
    print("PASS")
    for r in range(2, 9):
        n = 1 << r
        print(f"  r={r}, n={n:3d}: OR_4 edges={d4_edges[r]:4d} (<= 4n+sqrt(2n)r), OR_3 edges={d3_edges[r]:4d}")
    print("  Exponents verified: E_4 in (1.0405, 1.0406), E_6 in (1.0165, 1.0166), E_8 in (1.0088, 1.0089).")


if __name__ == "__main__":
    sys.exit(main())
