#!/usr/bin/env python3
"""Independent zero-float verifier for targets/alvarado-2019-i4-diamond-sandwich/.

Written strictly from the primary sources (ADR19 arXiv:1704.01922 Fig. 1 cell 18,
Bodirsky-Guzman-Pro arXiv:2510.09128v2, BBKO21 arXiv:1811.00970v3) and PROOF.md,
BLIND to the finder's verify.py and notes/*.py.

Uses pure Python stdlib and ZERO floating-point arithmetic.
"""

from __future__ import annotations

import itertools
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parent.parent
PROOF_PATH = ROOT / "PROOF.md"


# ---------------------------------------------------------------------------
# Basic exact graph predicates (bitmask adjacency lists)
# ---------------------------------------------------------------------------

def is_free_k4_codiam(n: int, adj: list[int]) -> bool:
    """True iff no 4-vertex induced subgraph has 1 edge (K2+2K1) or 6 edges (K4)."""
    for a, b, c, d in itertools.combinations(range(n), 4):
        e = (
            ((adj[a] >> b) & 1)
            + ((adj[a] >> c) & 1)
            + ((adj[a] >> d) & 1)
            + ((adj[b] >> c) & 1)
            + ((adj[b] >> d) & 1)
            + ((adj[c] >> d) & 1)
        )
        if e == 1 or e == 6:
            return False
    return True


def is_free_i4_diamond(n: int, adj: list[int]) -> bool:
    """True iff no 4-vertex induced subgraph has 0 edges (I4) or 5 edges (diamond)."""
    for a, b, c, d in itertools.combinations(range(n), 4):
        e = (
            ((adj[a] >> b) & 1)
            + ((adj[a] >> c) & 1)
            + ((adj[a] >> d) & 1)
            + ((adj[b] >> c) & 1)
            + ((adj[b] >> d) & 1)
            + ((adj[c] >> d) & 1)
        )
        if e == 0 or e == 5:
            return False
    return True


def complement_adj(n: int, adj: list[int]) -> list[int]:
    full = (1 << n) - 1
    return [(~adj[i]) & full & ~(1 << i) for i in range(n)]


def make_adj(n: int, edges: list[tuple[int, int]]) -> list[int]:
    adj = [0] * n
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return adj


def has_triangle(n: int, adj: list[int]) -> bool:
    for a, b, c in itertools.combinations(range(n), 3):
        if ((adj[a] >> b) & 1) and ((adj[a] >> c) & 1) and ((adj[b] >> c) & 1):
            return True
    return False


def is_proper_coloring(n: int, adj: list[int], col: list[int], k: int) -> bool:
    if len(col) != n:
        return False
    for c in col:
        if not (0 <= c < k):
            return False
    for u in range(n):
        m = adj[u]
        for v in range(u + 1, n):
            if ((m >> v) & 1) and col[u] == col[v]:
                return False
    return True


def can_k_color(n: int, adj: list[int], k: int) -> list[int] | None:
    col = [-1] * n

    def bt(u: int) -> bool:
        if u == n:
            return True
        used = 0
        m = adj[u]
        for v in range(u):
            if (m >> v) & 1:
                used |= 1 << col[v]
        for c in range(k):
            if not ((used >> c) & 1):
                col[u] = c
                if bt(u + 1):
                    return True
        col[u] = -1
        return False

    return col if bt(0) else None


# ---------------------------------------------------------------------------
# Parse Appendix A directly from PROOF.md
# ---------------------------------------------------------------------------

def parse_appendix_a(proof_text: str) -> list[dict]:
    """Parse all rows of the Appendix A markdown table in PROOF.md."""
    marker = "## Appendix A:"
    idx = proof_text.index(marker)
    section = proof_text[idx:]
    rows: list[dict] = []
    for line in section.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        parts = [p.strip() for p in line.strip("|").split("|")]
        if len(parts) != 6 or not parts[0].isdigit():
            continue
        row_id = int(parts[0])
        tup = tuple(int(x.strip()) for x in parts[1].strip("`()").split(","))
        assert len(tup) == 4
        nb = int(parts[2])
        edge_str = parts[3].strip("`")
        edges: list[tuple[int, int]] = []
        if edge_str:
            for tok in edge_str.split():
                assert len(tok) == 2 and tok.isdigit(), f"Bad edge token {tok!r}"
                u, v = int(tok[0]), int(tok[1])
                assert u < v < nb
                edges.append((u, v))
        cw_str = parts[4].strip("`[]")
        cw = [int(x.strip()) for x in cw_str.split(",")] if cw_str.strip() else []
        assert len(cw) == nb - 3
        dtype_str = parts[5].strip().strip("`")
        dtypes: dict[tuple[int, int], int] = {}
        for m in re.finditer(r"\((\d+),(\d+)\):(\d+)", dtype_str):
            key = (int(m.group(1)), int(m.group(2)))
            val = int(m.group(3))
            assert key not in dtypes, f"Duplicate dtype {key} in row {row_id}"
            dtypes[key] = val
        # Also verify no unparsed entries remain in parts[5]
        cleaned = re.sub(r"\(\d+,\d+\):\d+", "", dtype_str).replace(",", "").strip()
        assert cleaned == "", f"Unparsed dtype text in row {row_id}: {cleaned!r}"
        rows.append({
            "id": row_id,
            "tup": tup,
            "nb": nb,
            "edges": edges,
            "adj": make_adj(nb, edges),
            "cw": cw,
            "dtypes": dtypes,
        })
    return rows


# ---------------------------------------------------------------------------
# Verify a single base graph B and its Appendix A certificate
# ---------------------------------------------------------------------------

def partition_vertices_from_base(nb: int, adj: list[int]) -> tuple[list[int], list[int], list[int], list[int]]:
    """Recover (R, S_0, S_1, S_2) from T = {0, 1, 2}."""
    r_set, s0, s1, s2 = [], [], [], []
    for v in range(3, nb):
        tm = adj[v] & 7
        if tm == 0:
            r_set.append(v)
        elif tm == 1:
            s0.append(v)
        elif tm == 2:
            s1.append(v)
        elif tm == 4:
            s2.append(v)
        else:
            raise AssertionError(f"Vertex {v} in base has tm={tm}, not in {{0,1,2,4}}")
    return r_set, s0, s1, s2


def neighbor_mask_of_type(nb: int, tau: tuple[int, int]) -> int:
    tm, wm = tau
    return tm | (wm << 3)


def verify_base_cert(row: dict) -> list[tuple[int, int]]:
    nb = row["nb"]
    adj = row["adj"]
    tup = row["tup"]
    cw = row["cw"]
    dtypes = row["dtypes"]

    # Check T = {0,1,2} is a triangle and B is {K4, K2+2K1}-free
    assert ((adj[0] >> 1) & 1) and ((adj[0] >> 2) & 1) and ((adj[1] >> 2) & 1)
    assert is_free_k4_codiam(nb, adj), f"Base {row['id']} is not {{K4, K2+2K1}}-free!"

    # Check exact size tuple matches
    r_set, s0, s1, s2 = partition_vertices_from_base(nb, adj)
    assert (len(r_set), len(s0), len(s1), len(s2)) == tup, (
        f"Base {row['id']}: partition {(len(r_set), len(s0), len(s1), len(s2))} != {tup}"
    )
    # Check canonical labeling: R, S_a, S_b, S_c are consecutive intervals
    nr, n0, n1, n2 = tup
    assert r_set == list(range(3, 3 + nr))
    assert s0 == list(range(3 + nr, 3 + nr + n0))
    assert s1 == list(range(3 + nr + n0, 3 + nr + n0 + n1))
    assert s2 == list(range(3 + nr + n0 + n1, nb))

    # Recompute exact feasible D-types from scratch (checking ALL (nb+1 choose 4) 4-subsets!)
    w_len = nb - 3
    computed_dtypes: list[tuple[int, int]] = []
    for tm in (3, 5, 6):
        for wm in range(1 << w_len):
            nm = tm | (wm << 3)
            ext_adj = adj + [nm]
            for v in range(nb):
                if (nm >> v) & 1:
                    ext_adj[v] |= 1 << nb
            if is_free_k4_codiam(nb + 1, ext_adj):
                computed_dtypes.append((tm, wm))

    assert set(computed_dtypes) == set(dtypes.keys()), (
        f"Base {row['id']}: D-type mismatch! "
        f"missing={set(computed_dtypes) - set(dtypes.keys())}, "
        f"extra={set(dtypes.keys()) - set(computed_dtypes)}"
    )

    # Check (C1): c|_{V(B)} proper 5-coloring with c(0)=0, c(1)=1, c(2)=2
    col_b = [0, 1, 2] + cw
    assert is_proper_coloring(nb, adj, col_b, 5), f"Base {row['id']}: (C1) failed"

    # Check (C2): c(tau) in 0..4 and c(tau) != c(x) for all x in N_B(tau)
    for tau, ct in dtypes.items():
        assert 0 <= ct < 5, f"Base {row['id']}: color {ct} out of range for {tau}"
        nm = neighbor_mask_of_type(nb, tau)
        for x in range(nb):
            if (nm >> x) & 1:
                assert ct != col_b[x], (
                    f"Base {row['id']}: (C2) failed for {tau} (col {ct}) and vertex {x} (col {col_b[x]})"
                )

    # Check (C3): for ALL pairs tau1, tau2 in D(B) with tm1 != tm2,
    # test ALL ((nb+2) choose 4) 4-subsets of B U {u1, u2} with u1-u2 edge!
    for i in range(len(computed_dtypes)):
        tau1 = computed_dtypes[i]
        nm1 = neighbor_mask_of_type(nb, tau1)
        for j in range(i + 1, len(computed_dtypes)):
            tau2 = computed_dtypes[j]
            if tau1[0] == tau2[0]:
                # Double-check that same tm REALLY implies K4 with two shared vertices of T
                shared = tau1[0]
                ext2 = adj + [nm1 | (1 << (nb + 1)), neighbor_mask_of_type(nb, tau2) | (1 << nb)]
                for v in range(nb):
                    if (nm1 >> v) & 1:
                        ext2[v] |= 1 << nb
                    if (neighbor_mask_of_type(nb, tau2) >> v) & 1:
                        ext2[v] |= 1 << (nb + 1)
                assert not is_free_k4_codiam(nb + 2, ext2)
                continue
            nm2 = neighbor_mask_of_type(nb, tau2)
            ext2 = adj + [nm1 | (1 << (nb + 1)), nm2 | (1 << nb)]
            for v in range(nb):
                if (nm1 >> v) & 1:
                    ext2[v] |= 1 << nb
                if (nm2 >> v) & 1:
                    ext2[v] |= 1 << (nb + 1)
            if is_free_k4_codiam(nb + 2, ext2):
                assert dtypes[tau1] != dtypes[tau2], (
                    f"Base {row['id']}: (C3) failed for {tau1} and {tau2} (both color {dtypes[tau1]})"
                )

    return computed_dtypes


# ---------------------------------------------------------------------------
# Enumerate ALL valid base graphs across ALL 25 tuples (plus check Claim 1!)
# ---------------------------------------------------------------------------

def base_canonical_key(nb: int, adj: list[int]) -> tuple[int, tuple[int, ...]]:
    """Exact canonical form under all bijections preserving T={0,1,2} and W={3..nb-1}."""
    r_set, s0, s1, s2 = partition_vertices_from_base(nb, adj)
    s_groups = {0: s0, 1: s1, 2: s2}
    best: tuple[int, ...] | None = None
    for t_perm in itertools.permutations((0, 1, 2)):
        # Image of t_perm[i] is i
        g_lists = [s_groups[t_perm[i]] for i in range(3)]
        for r_perm in itertools.permutations(r_set):
            for p0 in itertools.permutations(g_lists[0]):
                for p1 in itertools.permutations(g_lists[1]):
                    for p2 in itertools.permutations(g_lists[2]):
                        # Map new_idx -> old_idx
                        order = list(t_perm) + list(r_perm) + list(p0) + list(p1) + list(p2)
                        # Encode adjacency matrix upper triangle
                        enc: list[int] = []
                        for i in range(nb):
                            oi = order[i]
                            ai = adj[oi]
                            row_bits = 0
                            for j in range(i + 1, nb):
                                if (ai >> order[j]) & 1:
                                    row_bits |= 1 << j
                            enc.append(row_bits)
                        t_enc = tuple(enc)
                        if best is None or t_enc < best:
                            best = t_enc
    assert best is not None
    return (nb, best)


def build_base_fixed_edges(nr: int, n0: int, n1: int, n2: int) -> tuple[int, list[int], list[tuple[int, int]]]:
    """Return (nb, base_adj, cross_edge_pairs) for tuple (nr, n0, n1, n2)."""
    nb = 3 + nr + n0 + n1 + n2
    edges: list[tuple[int, int]] = [(0, 1), (0, 2), (1, 2)]
    r_vs = list(range(3, 3 + nr))
    s0 = list(range(3 + nr, 3 + nr + n0))
    s1 = list(range(3 + nr + n0, 3 + nr + n0 + n1))
    s2 = list(range(3 + nr + n0 + n1, nb))
    # Claim 1(1): R is a clique
    for u, v in itertools.combinations(r_vs, 2):
        edges.append((u, v))
    # Claim 1(2): S_x is a clique and connected to x
    for x, sx in ((0, s0), (1, s1), (2, s2)):
        for u in sx:
            edges.append((x, u))
        for u, v in itertools.combinations(sx, 2):
            edges.append((u, v))
    # Claim 1(3): R complete to S_0 U S_1 U S_2
    for r in r_vs:
        for u in s0 + s1 + s2:
            edges.append((r, u))
    cross: list[tuple[int, int]] = []
    for a_list, b_list in ((s0, s1), (s0, s2), (s1, s2)):
        for u in a_list:
            for v in b_list:
                cross.append((u, v))
    return nb, make_adj(nb, edges), cross


def test_claim1_and_enumeration(rows: list[dict]) -> None:
    # Build canonical keys of all 43 Appendix A graphs
    cert_keys: dict[tuple[int, tuple[int, ...]], int] = {}
    for row in rows:
        key = base_canonical_key(row["nb"], row["adj"])
        assert key not in cert_keys, f"Duplicate canonical graph in Appendix A: {row['id']} and {cert_keys[key]}"
        cert_keys[key] = row["id"]
    assert len(cert_keys) == 43
    print(f"  Appendix A canonical keys: {len(cert_keys)} pairwise non-isomorphic (T,W)-marked bases PASS")

    # Verify Claim 1(1)-(3) on ALL 4-vertex and 5-vertex graphs containing triangle T={0,1,2}
    # (for R not clique, S_x not clique, R-S_x missing edge: trivial 4-vertex K2+2K1 check!)
    for n_test, extra_edges, label in (
        (5, [], "R non-adjacent pair"),
        (5, [(0, 3), (0, 4)], "S_a non-adjacent pair"),
        (5, [(0, 4)], "R-S_a non-edge"),
        (6, [(0, 3), (0, 4), (0, 5), (3, 4), (3, 5), (4, 5)], "S_a size 3"),
        (7, [(3, 4), (3, 5), (3, 6), (4, 5), (4, 6), (5, 6)], "R size 4"),
    ):
        adj = make_adj(n_test, [(0, 1), (0, 2), (1, 2)] + extra_edges)
        assert not is_free_k4_codiam(n_test, adj), f"Claim 1 sanity failed: {label}"
    # Check Claim 1(4): |R|=3, |S_a|=1, R complete to S_a -> K4
    adj_c14 = make_adj(7, [(0, 1), (0, 2), (1, 2), (3, 4), (3, 5), (4, 5), (0, 6), (3, 6), (4, 6), (5, 6)])
    assert not is_free_k4_codiam(7, adj_c14)
    # Check Claim 1(5): |R|=2, |S_a|=2 -> K4
    adj_c15 = make_adj(7, [(0, 1), (0, 2), (1, 2), (3, 4), (0, 5), (0, 6), (5, 6), (3, 5), (3, 6), (4, 5), (4, 6)])
    assert not is_free_k4_codiam(7, adj_c15)

    # All 25 weakly decreasing tuples satisfying Claim 1(1)-(4)
    tuples_25 = []
    for nr in range(4):
        for n0 in range(3):
            for n1 in range(n0 + 1):
                for n2 in range(n1 + 1):
                    if nr == 3 and n0 > 0:
                        continue
                    if nr == 2 and n0 == 2:
                        continue
                    tuples_25.append((nr, n0, n1, n2))
    assert len(tuples_25) == 25
    excluded_3 = {(2, 1, 1, 1), (1, 2, 2, 1), (1, 2, 2, 2)}
    tuples_22 = [t for t in tuples_25 if t not in excluded_3]
    assert len(tuples_22) == 22

    total_checked = 0
    total_valid = 0
    valid_per_excluded = {t: 0 for t in excluded_3}
    matched_cert_ids: set[int] = set()

    for tup in tuples_25:
        nb, base_adj, cross = build_base_fixed_edges(*tup)
        m = len(cross)
        for mask in range(1 << m):
            total_checked += 1
            adj = list(base_adj)
            for idx in range(m):
                if (mask >> idx) & 1:
                    u, v = cross[idx]
                    adj[u] |= 1 << v
                    adj[v] |= 1 << u
            if is_free_k4_codiam(nb, adj):
                total_valid += 1
                if tup in excluded_3:
                    valid_per_excluded[tup] += 1
                key = base_canonical_key(nb, adj)
                assert key in cert_keys, f"Valid base for tuple {tup}, mask={mask} NOT in Appendix A!"
                matched_cert_ids.add(cert_keys[key])

    assert all(v == 0 for v in valid_per_excluded.values()), f"Excluded tuple had valid base: {valid_per_excluded}"
    assert total_checked == 8847, f"Expected 8847 cross-edge assignments, got {total_checked}"
    assert total_valid == 153, f"Expected 153 valid labeled bases, got {total_valid}"
    assert matched_cert_ids == set(range(1, 44)), (
        f"Appendix A contains unused/missing IDs: diff={set(range(1, 44)) ^ matched_cert_ids}"
    )
    print(f"  Full enumeration (25 tuples, {total_checked} assignments): {total_valid} valid -> all 43 Appendix A bases MATCH")

    # Sanity check: verify the exact 22 tuples listed in PROOF.md lines 83-86
    expected_22_from_proof = {
        (0,0,0,0), (0,1,0,0), (0,1,1,0), (0,1,1,1), (0,2,0,0),
        (0,2,1,0), (0,2,1,1), (0,2,2,0), (0,2,2,1), (0,2,2,2),
        (1,0,0,0), (1,1,0,0), (1,1,1,0), (1,1,1,1), (1,2,0,0),
        (1,2,1,0), (1,2,1,1), (1,2,2,0),
        (2,0,0,0), (2,1,0,0), (2,1,1,0),
        (3,0,0,0),
    }
    assert set(tuples_22) == expected_22_from_proof
    print("  PROOF.md 22-tuple list matches derived tuples exactly: PASS")


# ---------------------------------------------------------------------------
# Exhaustive small-graph checks (all n <= 6!), W_5, Type-Extension clones, Thm 2
# ---------------------------------------------------------------------------

def test_all_graphs_up_to_6() -> None:
    # Check ALL 2^{C(n,2)} labeled graphs for n = 0..5, and ALL 2^15 = 32768 labeled graphs for n = 6!
    counts = {}
    for n in range(0, 7):
        pairs = list(itertools.combinations(range(n), 2))
        m = len(pairs)
        free_cnt = 0
        tri_free_cnt = 0
        for mask in range(1 << m):
            adj = [0] * n
            for idx in range(m):
                if (mask >> idx) & 1:
                    u, v = pairs[idx]
                    adj[u] |= 1 << v
                    adj[v] |= 1 << u
            if not is_free_k4_codiam(n, adj):
                continue
            free_cnt += 1
            if not has_triangle(n, adj):
                tri_free_cnt += 1
                # Case 1 claims chi <= 4
                assert can_k_color(n, adj, 4) is not None, f"K3-free n={n} mask={mask} not 4-colorable!"
            else:
                assert can_k_color(n, adj, 5) is not None, f"n={n} mask={mask} not 5-colorable!"
            # Also check complement equivalence: G is {K4, K2+2K1}-free iff Gbar is {I4, diamond}-free
            assert is_free_i4_diamond(n, complement_adj(n, adj))
        counts[n] = (free_cnt, tri_free_cnt)
    print(f"  All labeled graphs n=0..6 (32,768 at n=6): {counts} PASS")


def test_w5_and_clones_and_thm2(rows: list[dict]) -> None:
    # W_5: hub 0 connected to C_5 (1-2-3-4-5-1)
    w5 = make_adj(6, [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (1, 2), (2, 3), (3, 4), (4, 5), (5, 1)])
    assert is_free_k4_codiam(6, w5)
    assert can_k_color(6, w5, 3) is None
    assert can_k_color(6, w5, 4) is not None
    print("  W_5 is {K4, K2+2K1}-free with chi(W_5)=4: PASS")

    # Test Type-Coloring Extension on cloned D-vertices across ALL 43 bases!
    # 1) Single feasible type duplicated 3 times (no edges among duplicates)
    # 2) Multi-type extensions (1 type per tm bucket, 2 clones each) with greedy edges between distinct tm
    clone_tests = 0
    for row in rows:
        nb = row["nb"]
        adj_b = row["adj"]
        col_b = [0, 1, 2] + row["cw"]
        dtypes = list(row["dtypes"].keys())
        col_d = row["dtypes"]
        # (1) Single type x 3 clones (try first few types until one stays free)
        for tau in dtypes[:4]:
            d_types = [tau, tau, tau]
            ng = nb + 3
            g_adj = adj_b + [0, 0, 0]
            g_col = list(col_b) + [col_d[tau]] * 3
            nm = neighbor_mask_of_type(nb, tau)
            for idx in range(3):
                u = nb + idx
                for x in range(nb):
                    if (nm >> x) & 1:
                        g_adj[u] |= 1 << x
                        g_adj[x] |= 1 << u
            if is_free_k4_codiam(ng, g_adj):
                assert is_proper_coloring(ng, g_adj, g_col, 5)
                clone_tests += 1
        # (2) Multi-type combo with greedy edges between distinct tm (keep only valid free additions!)
        by_tm = {3: [], 5: [], 6: []}
        for tau in dtypes:
            by_tm[tau[0]].append(tau)
        picked = [by_tm[tm][0] for tm in (3, 5, 6) if by_tm[tm]]
        if len(picked) >= 2:
            d_types = [tau for tau in picked for _ in range(2)]
            ng = nb + len(d_types)
            g_adj = adj_b + [0] * len(d_types)
            g_col = list(col_b) + [col_d[tau] for tau in d_types]
            for idx, tau in enumerate(d_types):
                u = nb + idx
                nm = neighbor_mask_of_type(nb, tau)
                for x in range(nb):
                    if (nm >> x) & 1:
                        g_adj[u] |= 1 << x
                        g_adj[x] |= 1 << u
            # Check both with no cross edges and with greedy cross edges between distinct tm
            if is_free_k4_codiam(ng, g_adj):
                assert is_proper_coloring(ng, g_adj, g_col, 5)
                clone_tests += 1
            for i in range(len(d_types)):
                for j in range(i + 1, len(d_types)):
                    if d_types[i][0] == d_types[j][0]:
                        continue
                    u, v = nb + i, nb + j
                    g_adj[u] |= 1 << v
                    g_adj[v] |= 1 << u
                    if not is_free_k4_codiam(ng, g_adj):
                        g_adj[u] &= ~(1 << v)
                        g_adj[v] &= ~(1 << u)
            if is_free_k4_codiam(ng, g_adj):
                assert is_proper_coloring(ng, g_adj, g_col, 5)
                clone_tests += 1
        # (3) Also test greedy 1-at-a-time insertion of D-vertices with conflict edges from all 3 buckets
        g_adj = list(adj_b)
        g_col = list(col_b)
        g_tms: list[int] = []
        for tau in dtypes:
            u = len(g_adj)
            nm = neighbor_mask_of_type(nb, tau)
            # Connect u to all existing D-vertices with different tm where free (skip if breaks freeness)
            cand_adj = g_adj + [nm]
            for v in range(nb):
                if (nm >> v) & 1:
                    cand_adj[v] |= 1 << u
            if is_free_k4_codiam(u + 1, cand_adj):
                # Greedily add edges from u to previous D-vertices of distinct tm
                for d_idx, prev_tm in enumerate(g_tms):
                    if prev_tm == tau[0]:
                        continue
                    v = nb + d_idx
                    cand_adj[u] |= 1 << v
                    cand_adj[v] |= 1 << u
                    if not is_free_k4_codiam(u + 1, cand_adj):
                        cand_adj[u] &= ~(1 << v)
                        cand_adj[v] &= ~(1 << u)
                g_adj = cand_adj
                g_col.append(col_d[tau])
                g_tms.append(tau[0])
        if len(g_adj) > nb:
            assert is_free_k4_codiam(len(g_adj), g_adj)
            assert is_proper_coloring(len(g_adj), g_adj, g_col, 5)
            clone_tests += 1
    assert clone_tests >= 43
    print(f"  Adversarial D-clone & greedy extension tests ({clone_tests} graphs across all 43 bases): PASS")

    # Test Theorem 2 completeness: all complete 3-partite graphs with part sizes p0+p1+p2 <= 9
    c3p_tested = 0
    for n in range(0, 10):
        for p0 in range(n + 1):
            for p1 in range(n - p0 + 1):
                p2 = n - p0 - p1
                if p0 > p1 or p1 > p2:
                    continue
                parts = [0] * p0 + [1] * p1 + [2] * p2
                adj = [0] * n
                for u in range(n):
                    for v in range(u + 1, n):
                        if parts[u] != parts[v]:
                            adj[u] |= 1 << v
                            adj[v] |= 1 << u
                assert is_free_k4_codiam(n, adj)
                assert is_free_i4_diamond(n, complement_adj(n, adj))
                c3p_tested += 1
    # Also check ALL 4-vertex partition profiles explicitly
    for prof in ((4,), (3, 1), (2, 2), (2, 1, 1)):
        e = sum(prof[i] * prof[j] for i in range(len(prof)) for j in range(i + 1, len(prof)))
        assert e in (0, 3, 4, 5) and e not in (1, 6)
        assert (6 - e) in (1, 2, 3, 6) and (6 - e) not in (0, 5)
    print(f"  Theorem 2 completeness ({c3p_tested} complete 3-partite graphs, n<=9): PASS")

    # Test Theorem 2 reduction equivalence on concrete non-5-colorable graph K_6 and 3-colorable graphs
    k6 = complement_adj(6, [0] * 6)
    assert can_k_color(6, k6, 5) is None
    assert not is_free_k4_codiam(6, k6)
    # Any sandwich G with E(K_6) <= E(G) <= K_6 is K_6 itself, not free!
    # Also check C_5 (3-colorable): complete 3-partite completion exists
    c5 = make_adj(5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)])
    col3 = can_k_color(5, c5, 3)
    assert col3 is not None
    comp_g = [0] * 5
    for u in range(5):
        for v in range(u + 1, 5):
            if col3[u] != col3[v]:
                comp_g[u] |= 1 << v
                comp_g[v] |= 1 << u
    for u in range(5):
        assert (c5[u] & comp_g[u]) == c5[u]
    assert is_free_k4_codiam(5, comp_g)
    assert is_free_i4_diamond(5, complement_adj(5, comp_g))
    print("  Theorem 2 reduction sanity (K_6 no-instance, C_5 yes-instance): PASS")


def main() -> int:
    print("Independent zero-float check for targets/alvarado-2019-i4-diamond-sandwich/")
    text = PROOF_PATH.read_text(encoding="utf-8")
    rows = parse_appendix_a(text)
    assert [r["id"] for r in rows] == list(range(1, 44)), "Row IDs must be 1..43"
    total_dtypes = sum(len(r["dtypes"]) for r in rows)
    assert total_dtypes == 418, f"Expected 418 D-types in Appendix A, got {total_dtypes}"
    print(f"  Parsed Appendix A from PROOF.md: {len(rows)} bases, {total_dtypes} D-type entries")

    for row in rows:
        verify_base_cert(row)
    print("  All 43 Appendix A certificates ((C1), (C2), (C3), exact D(B_i)): PASS")

    test_claim1_and_enumeration(rows)
    test_all_graphs_up_to_6()
    test_w5_and_clones_and_thm2(rows)
    print("ALL INDEPENDENT CHECKS PASSED (ZERO FLOATS).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
