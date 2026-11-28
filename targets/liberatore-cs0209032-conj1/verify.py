#!/usr/bin/env python3
"""Exact-arithmetic (zero-float, pure stdlib) verification for Liberatore Conjecture 1.

Independently verifies:
  1. All exact integer/rational inequalities in Lemma 5 of PROOF.md.
  2. Construction of L_m and exact size bounds for m = 0..64.
  3. Explicit BST witness construction + strict rule-by-rule verification
     against Liberatore's exact BST definition (arXiv:cs/0209032v3 §2:
     no unit propagation, x in var(F) at every internal node, empty clause
     in F at every leaf, size = internal nodes == 2^m) for m = 0..12.
  4. Exact raw-CNF optimal BST DP (directly on L_m, no graph reduction)
     confirming s(L_m) == 2^m for m = 0..5.
  5. Exact Tseitin edge-recurrence DP (directly implementing Lemma 2(3))
     confirming L(G_{d,c}) == 2^m for m = 1..7 and exact Harper psi(2^d) == 2^(2^d - 1) for d = 0..7.
"""

from fractions import Fraction
import sys


# ---------------------------------------------------------------------------
# 1. Construction of G_{d,c}, F_m = Tseitin(G_{d,c}, b), and L_m = F_m +_z bot
# ---------------------------------------------------------------------------

def build_G(m):
    """Build connected subgraph G_{d,c} of Q_{d+1} for m >= 1."""
    assert m >= 1
    d = m.bit_length() - 1  # 2^d <= m < 2^{d+1}
    c = m - (1 << d) + 1    # 1 <= c <= 2^d
    assert (1 << d) <= m < (1 << (d + 1))
    assert 1 <= c <= (1 << d)
    assert (1 << d) - 1 + c == m

    half = 1 << d
    nV = 2 * half
    edges = []
    # Lower Q_d: 0 .. half-1
    for u in range(half):
        for bit in range(d):
            v = u ^ (1 << bit)
            if u < v:
                edges.append((u, v))
    # Upper Q_d: half .. 2*half-1
    for u in range(half):
        for bit in range(d):
            v = u ^ (1 << bit)
            if u < v:
                edges.append((half + u, half + v))
    # Matching edges between lower and upper Q_d
    for u in range(c):
        edges.append((u, half + u))

    assert len(edges) == d * (1 << d) + c
    return d, c, nV, edges


def build_Lm(m):
    """Build L_m (1-indexed integer literals, list of tuples of ints)."""
    if m == 0:
        return 1, [(1,), (-1,)]
    d, c, nV, edges = build_G(m)
    inc = [[] for _ in range(nV)]
    for idx, (u, v) in enumerate(edges, start=1):
        inc[u].append(idx)
        inc[v].append(idx)

    F_clauses = []
    for v in range(nV):
        target = 1 if v == 0 else 0
        ev = inc[v]
        deg = len(ev)
        for mask in range(1 << deg):
            if mask.bit_count() % 2 != target:
                cl = tuple(-ev[j] if (mask >> j) & 1 else ev[j] for j in range(deg))
                F_clauses.append(cl)

    z = len(edges) + 1
    L_clauses = [cl + (z,) for cl in F_clauses] + [(-z,)]
    return z, L_clauses


# ---------------------------------------------------------------------------
# 2. Exact integer/rational inequalities in Lemma 5 (ZERO FLOATS)
# ---------------------------------------------------------------------------

def check_exact_inequalities():
    # (a) ln(2) = sum_{j>=1} 1/(j*2^j) > 1/2 + 1/8 + 1/24 + 1/64 = 131/192 > 2/3
    ln2_lb = Fraction(1, 2) + Fraction(1, 8) + Fraction(1, 24) + Fraction(1, 64)
    assert ln2_lb == Fraction(131, 192)
    assert ln2_lb > Fraction(2, 3)
    assert 6 * ln2_lb * ln2_lb - 2 > 0

    # (b) Regime A endpoint: phi_6(1/3) > 0 <=> 17^2 * 3^6 > 8^2 * 5^5
    assert 17**2 * 3**6 == 210681
    assert 8**2 * 5**5 == 200000
    assert 17**2 * 3**6 > 8**2 * 5**5

    # (c) Regime B endpoint: phi_7(5/14) > 0 <=> 33^2 * 7^7 > 16^2 * 12^6
    assert 33**2 * 7**7 == 896838327
    assert 16**2 * 12**6 == 764411904
    assert 33**2 * 7**7 > 16**2 * 12**6

    # (d) Regime C concavity endpoint: H_2(1/7) > 4/7 <=> 7^7 > 16 * 6^6
    assert 7**7 == 823543
    assert 16 * 6**6 == 746496
    assert 7**7 > 16 * 6**6

    # (e) Case (ii): delta(a) > Delta(a) > 0 for a in {3, 5}
    # a = 3: 27 > 16, 256 > 243, 81 > 64
    assert 3**3 > 2**4
    assert 2**8 > 3**5
    assert 3**4 > 2**6
    # a = 5: 3125 > 1024, 262144 > 253125, 28125 > 16384
    assert 5**5 > 2**10
    assert 2**18 > (3**4) * (5**5)
    assert (5**5) * (3**2) > 2**14

    # (f) Case (iii): all 6 exhaustive finite triples (k, a, b) with 1<=a<=b, b in {3,5}, a+b>=6
    # (6,3,3): 6^3 * 3 / 2^9 = 81/64 > 1
    assert Fraction(6**3 * 3, 2**9) == Fraction(81, 64) > 1
    # (6,1,5): (6^3 + 9*6^3) / 2^11 = 135/128 > 1
    assert Fraction(6**3 * 10, 2**11) == Fraction(135, 128) > 1
    # (7,2,5): (11 * 7^{7/2} / 8192)^2 = 121 * 7^7 / 8192^2 > 1
    assert 11**2 * 7**7 == 99648703
    assert 8192**2 == 67108864
    assert 11**2 * 7**7 > 8192**2
    # (8,3,5): (3/4 + 9/4) / 2 = 3/2 > 1
    assert Fraction(3, 8) + Fraction(9, 8) == Fraction(3, 2) > 1
    # (9,4,5): (8*3^9 + 9*3^9) / 2^18 = 17*3^9 / 2^18 > 1
    assert 17 * 3**9 == 334611
    assert 2**18 == 262144
    assert 17 * 3**9 > 2**18
    # (10,5,5): 10^5 * 9 / 2^19 = 28125/16384 > 1
    assert Fraction(10**5 * 9, 2**19) == Fraction(28125, 16384) > 1


# ---------------------------------------------------------------------------
# 3. Strict Liberatore BST verifier & explicit BST witness builder for L_m
# ---------------------------------------------------------------------------

def restrict_cnf(clauses, lit):
    """Exact restriction F|{lit}: drop clauses with lit, remove -lit from rest."""
    neg = -lit
    out = []
    for cl in clauses:
        if lit in cl:
            continue
        if neg in cl:
            out.append(tuple(x for x in cl if x != neg))
        else:
            out.append(cl)
    return out


def verify_bst_strict(clauses, tree):
    """Verify tree strictly against Liberatore's BST definition, returning internal node count."""
    has_empty = any(len(cl) == 0 for cl in clauses)
    if tree is None:
        assert has_empty, "Leaf () reached without empty clause in F!"
        return 0
    assert not has_empty, "Non-empty node used when empty clause already in F!"
    x, t0, t1 = tree
    active_vars = {abs(lit) for cl in clauses for lit in cl}
    assert x in active_vars, f"Branching variable {x} not in var(F)!"
    s0 = verify_bst_strict(restrict_cnf(clauses, -x), t0)
    s1 = verify_bst_strict(restrict_cnf(clauses, x), t1)
    return 1 + s0 + s1


def build_tseitin_bst(nV, edge_list, active_verts, active_edges, charges):
    """Explicit BST for Tseitin(G[active_verts, active_edges], charges) of exact size L(G)-1."""
    # active_verts: sorted list of vertex ids in current connected component (must have odd charge sum)
    assert sum(charges[v] for v in active_verts) % 2 == 1
    if len(active_verts) == 1:
        return None  # empty clause present!

    # Split active_verts along the highest bit where vertices in active_verts differ
    vset = set(active_verts)
    xor_all = 0
    v0 = active_verts[0]
    for v in active_verts[1:]:
        xor_all |= (v ^ v0)
    split_bit = 1 << (xor_all.bit_length() - 1)

    A = [v for v in active_verts if (v & split_bit) == 0]
    B = [v for v in active_verts if (v & split_bit) != 0]
    Aset, Bset = set(A), set(B)

    cut_edges = []
    edges_A = []
    edges_B = []
    for e_idx in active_edges:
        u, v = edge_list[e_idx - 1]
        if u in Aset and v in Aset:
            edges_A.append(e_idx)
        elif u in Bset and v in Bset:
            edges_B.append(e_idx)
        elif (u in Aset and v in Bset) or (u in Bset and v in Aset):
            cut_edges.append(e_idx)
    assert len(cut_edges) >= 1

    # Recursively branch on cut_edges[0], ..., cut_edges[-1]
    def branch_cut(pos, cur_charges):
        e_idx = cut_edges[pos]
        u, v = edge_list[e_idx - 1]
        # Branch 0: charges unchanged
        c0 = cur_charges
        # Branch 1: flip u and v
        c1 = dict(cur_charges)
        c1[u] ^= 1
        c1[v] ^= 1
        if pos + 1 < len(cut_edges):
            t0 = branch_cut(pos + 1, c0)
            t1 = branch_cut(pos + 1, c1)
        else:
            # Last cut edge is a bridge: pick the odd-charged component on each branch
            if sum(c0[w] for w in A) % 2 == 1:
                t0 = build_tseitin_bst(nV, edge_list, A, edges_A, c0)
            else:
                t0 = build_tseitin_bst(nV, edge_list, B, edges_B, c0)
            if sum(c1[w] for w in A) % 2 == 1:
                t1 = build_tseitin_bst(nV, edge_list, A, edges_A, c1)
            else:
                t1 = build_tseitin_bst(nV, edge_list, B, edges_B, c1)
        return (e_idx, t0, t1)

    return branch_cut(0, charges)


def build_witness_bst_Lm(m):
    """Build explicit optimal BST of size 2^m for L_m."""
    if m == 0:
        return (1, None, None)
    d, c, nV, edges = build_G(m)
    z = len(edges) + 1
    charges = {v: (1 if v == 0 else 0) for v in range(nV)}
    t_F = build_tseitin_bst(nV, edges, list(range(nV)), list(range(1, len(edges) + 1)), charges)
    # L_m = F_m +_z bot: z=0 -> F_m (t_F), z=1 -> leaf () (None)
    return (z, t_F, None)


# ---------------------------------------------------------------------------
# 4. Exact raw-CNF optimal BST DP (directly on L_m, NO graph reductions!)
# ---------------------------------------------------------------------------

def exact_bst_leaves_raw_cnf(n_vars, clauses, upper_bound):
    """Pure exact memoized branch-and-bound BST leaf count on raw CNF.

    Given a verified upper_bound >= l(F), returns the exact value l(F).
    """
    pos_masks = []
    neg_masks = []
    for cl in clauses:
        pm = 0
        nm = 0
        for lit in cl:
            if lit > 0:
                pm |= 1 << (lit - 1)
            else:
                nm |= 1 << (-lit - 1)
        pos_masks.append(pm)
        neg_masks.append(nm)
    n_cls = len(clauses)
    exact_memo = {}
    lb_memo = {}

    def solve(amask, vmask, limit):
        active = 0
        min_cl_len = 10**9
        min_cl_mask = 0
        for i in range(n_cls):
            pm = pos_masks[i]
            nm = neg_masks[i]
            if (pm & amask & vmask) or (nm & amask & ~vmask):
                continue
            rem = (pm | nm) & ~amask
            if rem == 0:
                return 1
            active |= rem
            cnt = rem.bit_count()
            if cnt < min_cl_len:
                min_cl_len = cnt
                min_cl_mask = rem
        if limit <= 1:
            return limit
        key = (amask << n_vars) | vmask
        cached = exact_memo.get(key)
        if cached is not None:
            return cached
        lb = lb_memo.get(key, 2)
        if lb >= limit:
            return limit
        best = limit
        # Pure ordering heuristic for tighter branch-and-bound (still tries ALL active vars):
        # try variables in a shortest unsatisfied clause first, then the remaining active vars.
        for group in (min_cl_mask, active & ~min_cl_mask):
            m = group
            while m:
                bit = m & -m
                m ^= bit
                l0 = solve(amask | bit, vmask, best - 1)
                if l0 >= best:
                    continue
                l1 = solve(amask | bit, vmask | bit, best - l0)
                if l0 + l1 < best:
                    best = l0 + l1
        if best < limit:
            exact_memo[key] = best
        else:
            lb_memo[key] = limit
        return best

    # Search with limit = upper_bound + 1 so any value <= upper_bound is returned exact
    ans = solve(0, 0, upper_bound + 1)
    assert ans <= upper_bound
    return ans


# ---------------------------------------------------------------------------
# 5. Exact Tseitin Graph-Carving DP & Harper psi(2^d) Exact Integer Check
# ---------------------------------------------------------------------------

def exact_L_graph_edge_rec(nV, edges):
    """Exact L(G) directly via Lemma 2(3) edge-deletion/bridge recurrence."""
    memo = {}

    def components(vmask, emask):
        # Return list of (comp_vmask, comp_emask) for connected components of (vmask, emask)
        adj = {}
        m = emask
        while m:
            b = m & -m
            idx = b.bit_length() - 1
            m ^= b
            u, v = edges[idx]
            if ((vmask >> u) & 1) and ((vmask >> v) & 1):
                adj.setdefault(u, []).append((v, idx))
                adj.setdefault(v, []).append((u, idx))
        seen = 0
        comps = []
        vm = vmask
        while vm:
            vb = vm & -vm
            start = vb.bit_length() - 1
            vm ^= vb
            if (seen >> start) & 1:
                continue
            c_vm = 1 << start
            c_em = 0
            stack = [start]
            seen |= 1 << start
            while stack:
                u = stack.pop()
                for v, eidx in adj.get(u, ()):
                    c_em |= 1 << eidx
                    if not ((seen >> v) & 1):
                        seen |= 1 << v
                        c_vm |= 1 << v
                        stack.append(v)
            comps.append((c_vm, c_em))
        return comps

    def solve(vmask, emask):
        if (vmask & (vmask - 1)) == 0:
            return 1
        key = (vmask, emask)
        cached = memo.get(key)
        if cached is not None:
            return cached
        best = 10**18
        m = emask
        while m:
            b = m & -m
            m ^= b
            rem_e = emask ^ b
            comps = components(vmask, rem_e)
            if len(comps) == 1:
                val = 2 * solve(vmask, rem_e)
            else:
                assert len(comps) == 2
                val = solve(comps[0][0], comps[0][1]) + solve(comps[1][0], comps[1][1])
            if val < best:
                best = val
        memo[key] = best
        return best

    return solve((1 << nV) - 1, (1 << len(edges)) - 1)


def check_harper_psi(max_d=7):
    N = 1 << max_d
    h = [0] * (N + 1)
    for i in range(N):
        h[i + 1] = h[i] + i.bit_count()
    psi = [0] * (N + 1)
    psi[1] = 1
    for k in range(2, N + 1):
        best = None
        for a in range(1, k // 2 + 1):
            b = k - a
            exp = h[k] - h[a] - h[b] - 1
            assert exp >= 0
            val = (psi[a] + psi[b]) << exp
            if best is None or val < best:
                best = val
        psi[k] = best
    for d in range(max_d + 1):
        k = 1 << d
        assert psi[k] == (1 << (k - 1)), f"psi(2^{d}) mismatch!"


def main():
    # 1. Exact integer/rational inequalities
    check_exact_inequalities()
    print("[OK] Exact integer/rational inequalities in Lemma 5 verified (zero floats).")

    # 2. Polynomial formula size checks for m = 0..64
    for m in range(0, 65):
        n_vars, clauses = build_Lm(m)
        if m == 0:
            assert n_vars == 1 and len(clauses) == 2
        else:
            d = m.bit_length() - 1
            c = m - (1 << d) + 1
            assert n_vars == d * (1 << d) + c + 1
            assert len(clauses) == (m + 1) * (1 << d) + 1
            assert len(clauses) <= m * (m + 1) + 1
            assert max(len(cl) for cl in clauses) == d + 2
    print("[OK] Formula construction and exact polynomial size bounds verified for m = 0..64.")

    # 3. Explicit BST witnesses strictly verified against Liberatore's BST definition (m = 0..12)
    for m in range(0, 13):
        _, clauses = build_Lm(m)
        tree = build_witness_bst_Lm(m)
        sz = verify_bst_strict(clauses, tree)
        assert sz == (1 << m), f"Witness BST size mismatch for m={m}: got {sz}, expected {1<<m}"
    print("[OK] Explicit BST witnesses strictly verified (size == 2^m) for m = 0..12.")

    # 4. Exact raw-CNF optimal BST DP directly on L_m for m = 0..5 (up to 11 vars)
    #    using the strictly verified witness upper bound (2^m + 1 leaves)
    for m in range(0, 6):
        n_vars, clauses = build_Lm(m)
        leaves = exact_bst_leaves_raw_cnf(n_vars, clauses, (1 << m) + 1)
        s_opt = leaves - 1
        assert s_opt == (1 << m), f"Raw CNF optimal s(L_{m})={s_opt} != {1<<m}"
    print("[OK] Exact raw-CNF optimal BST DP confirmed s(L_m) == 2^m for m = 0..5.")

    # 5. Exact Tseitin edge-recurrence DP (Lemma 2(3)) for m = 1..7 and Harper psi(2^d) for d = 0..7
    for m in range(1, 8):
        _, _, nV, edges = build_G(m)
        L_val = exact_L_graph_edge_rec(nV, edges)
        assert L_val == (1 << m), f"Exact graph L(G_{m})={L_val} != {1<<m}"
    check_harper_psi(max_d=7)
    print("[OK] Exact Lemma 2(3) edge-recurrence L(G_{d,c}) == 2^m (m=1..7) and Harper psi(2^d) == 2^(2^d-1) (d=0..7) verified.")

    print("PASS")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
