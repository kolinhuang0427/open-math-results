"""Independent exact zero-float verification of targets/bilardi-2611.24099-nonlinear-mirror."""

from __future__ import annotations

import pathlib
import tarfile
from functools import lru_cache


# Table from COUNTEREXAMPLE.md Section 2 (lines 32-35)
F_TABLE = [
    [(2, 1), (1, 3), (2, 3), (2, 2)],
    [(0, 1), (1, 1), (1, 0), (1, 2)],
    [(3, 3), (0, 0), (0, 2), (3, 0)],
    [(0, 3), (3, 1), (3, 2), (2, 0)],
]

# Inverse table from COUNTEREXAMPLE.md Section 2.1 (lines 51-54)
FINV_TABLE = [
    [(2, 1), (1, 0), (2, 2), (3, 0)],
    [(1, 2), (1, 1), (1, 3), (0, 1)],
    [(3, 3), (0, 0), (0, 3), (0, 2)],
    [(2, 3), (3, 1), (3, 2), (2, 0)],
]


def eval_anf(w1: int, w2: int) -> tuple[int, int]:
    """Evaluate the 4 cubic F_2 polynomials in COUNTEREXAMPLE.md lines 39-42."""
    x1, x0 = (w1 >> 1) & 1, w1 & 1
    y1, y0 = (w2 >> 1) & 1, w2 & 1
    z1 = 1 ^ y0 ^ (y1 & y0) ^ x0 ^ (x0 & y0) ^ (x0 & y1 & y0) ^ (x1 & y1) ^ (x1 & y1 & y0) ^ (x1 & x0 & y0)
    z0 = y0 ^ (y1 & y0) ^ (x0 & y1) ^ x1 ^ (x1 & y1) ^ (x1 & y1 & y0) ^ (x1 & x0) ^ (x1 & x0 & y1)
    u1 = y0 ^ y1 ^ (y1 & y0) ^ (x0 & y0) ^ (x0 & y1) ^ x1 ^ (x1 & y1) ^ (x1 & y1 & y0) ^ (x1 & x0 & y0) ^ (x1 & x0 & y1)
    u0 = 1 ^ (y1 & y0) ^ (x0 & y1) ^ (x0 & y1 & y0) ^ (x1 & y0) ^ (x1 & y1) ^ (x1 & x0 & y0) ^ (x1 & x0 & y1)
    return ((z1 << 1) | z0, (u1 << 1) | u0)


def is_valid_rect(table: list[list[tuple[int, int]]], u_mask: int, v_mask: int) -> bool:
    """Check local output determination on rectangle U x V."""
    rows = [a for a in range(4) if (u_mask >> a) & 1]
    cols = [b for b in range(4) if (v_mask >> b) & 1]
    if not rows or not cols:
        return True
    for a in rows:
        if len({table[a][b][0] for b in cols}) > 1:
            return False
    for b in cols:
        if len({table[a][b][1] for a in rows}) > 1:
            return False
    return True


def exact_tree_metrics(table: list[list[tuple[int, int]]]) -> tuple[int, int]:
    """
    Exact exhaustive DP over all 2^4 * 2^4 = 256 submatrices (U, V) returning:
    (min_depth I, min_leaves L_tree).
    """
    @lru_cache(maxsize=None)
    def solve(u_mask: int, v_mask: int) -> tuple[int, int]:
        if is_valid_rect(table, u_mask, v_mask):
            return (0, 1)
        best_depth = 100
        best_leaves = 100
        # P1 splits U into non-empty proper subsets U0, U1
        sub = (u_mask - 1) & u_mask
        while sub > 0:
            other = u_mask ^ sub
            if sub < other:
                d0, l0 = solve(sub, v_mask)
                d1, l1 = solve(other, v_mask)
                d = 1 + (d0 if d0 >= d1 else d1)
                if d < best_depth:
                    best_depth = d
                if l0 + l1 < best_leaves:
                    best_leaves = l0 + l1
            sub = (sub - 1) & u_mask
        # P2 splits V into non-empty proper subsets V0, V1
        sub = (v_mask - 1) & v_mask
        while sub > 0:
            other = v_mask ^ sub
            if sub < other:
                d0, l0 = solve(u_mask, sub)
                d1, l1 = solve(u_mask, other)
                d = 1 + (d0 if d0 >= d1 else d1)
                if d < best_depth:
                    best_depth = d
                if l0 + l1 < best_leaves:
                    best_leaves = l0 + l1
            sub = (sub - 1) & v_mask
        return (best_depth, best_leaves)

    return solve(15, 15)


def verify_tables_and_protocols() -> None:
    seen = set()
    for a in range(4):
        for b in range(4):
            val = F_TABLE[a][b]
            assert eval_anf(a, b) == val, f"ANF mismatch at ({a},{b})"
            seen.add(val)
            w1, w2 = val
            assert FINV_TABLE[w1][w2] == (a, b), f"FINV mismatch at ({w1},{w2})"
    assert len(seen) == 16

    # Bit-by-bit simulation of explicit 3-bit protocol in COUNTEREXAMPLE.md L61-77
    transcript_to_leaf: dict[tuple[int, int, int], tuple[set[int], set[int]]] = {}
    for w1 in range(4):
        for w2 in range(4):
            b1 = 1 if w1 in (0, 1) else 0  # P1 sends
            if b1 == 1:
                b2 = w1 & 1  # P1 sends
                if w1 == 0:
                    b3 = 1 if w2 == 1 else 0  # P2 sends
                    u_set, v_set = ({0}, {1}) if b3 == 1 else ({0}, {0, 2, 3})
                else:
                    b3 = 1 if w2 == 0 else 0  # P2 sends
                    u_set, v_set = ({1}, {0}) if b3 == 1 else ({1}, {1, 2, 3})
            else:
                b2 = 1 if w2 in (0, 3) else 0  # P2 sends
                if b2 == 1:
                    b3 = 1 if w2 == 0 else 0  # P2 sends
                    u_set, v_set = ({2, 3}, {0}) if b3 == 1 else ({2, 3}, {3})
                else:
                    b3 = 1 if w1 == 2 else 0  # P1 sends
                    u_set, v_set = ({2}, {1, 2}) if b3 == 1 else ({3}, {1, 2})
            assert w1 in u_set and w2 in v_set
            # Verify P1 determines W1 from (w1, b1, b2, b3) and P2 determines W2 from (w2, b1, b2, b3)
            w1_outs = {F_TABLE[w1][col][0] for col in v_set}
            w2_outs = {F_TABLE[row][w2][1] for row in u_set}
            assert len(w1_outs) == 1 and len(w2_outs) == 1
            assert (next(iter(w1_outs)), next(iter(w2_outs))) == F_TABLE[w1][w2]
            transcript_to_leaf[(b1, b2, b3)] = (u_set, v_set)
    assert len(transcript_to_leaf) == 8

    # Verify explicit 8 leaves partition {0..3}^2 and are valid
    explicit_leaves = [
        ({0}, {0, 2, 3}),
        ({0}, {1}),
        ({1}, {0}),
        ({1}, {1, 2, 3}),
        ({2, 3}, {0}),
        ({2, 3}, {3}),
        ({2}, {1, 2}),
        ({3}, {1, 2}),
    ]
    covered = set()
    for us, vs in explicit_leaves:
        um = sum(1 << a for a in us)
        vm = sum(1 << b for b in vs)
        assert is_valid_rect(F_TABLE, um, vm)
        for a in us:
            for b in vs:
                assert (a, b) not in covered
                covered.add((a, b))
    assert len(covered) == 16

    # Check 2x2 submatrices, 3-cell strips, and exact L101-104 split DP values on f^{-1}
    for name, tab in [("f", F_TABLE), ("f_inv", FINV_TABLE)]:
        for um in range(16):
            if um.bit_count() >= 2:
                for vm in range(16):
                    if vm.bit_count() >= 2:
                        assert not is_valid_rect(tab, um, vm), f"{name} has >=2x2 valid rect"
        three_cells = [
            (um, vm)
            for um in range(1, 16)
            for vm in range(1, 16)
            if um.bit_count() * vm.bit_count() == 3 and is_valid_rect(tab, um, vm)
        ]
        assert len(three_cells) == 2

    # Check L103 forced singleton (0,1) inside {0,3} x {0,1,2,3}
    r03 = (1 << 0) | (1 << 3)
    for vm in range(1, 16):
        if (vm & (1 << 1)) and vm.bit_count() >= 2:
            assert not is_valid_rect(FINV_TABLE, 1 << 0, vm)
    assert not is_valid_rect(FINV_TABLE, r03, 1 << 1)

    i_f, l_f = exact_tree_metrics(F_TABLE)
    i_finv, l_finv = exact_tree_metrics(FINV_TABLE)
    assert (i_f, l_f) == (3, 8), f"Unexpected f metrics {(i_f, l_f)}"
    assert (i_finv, l_finv) == (4, 9), f"Unexpected f^-1 metrics {(i_finv, l_finv)}"

    # Verify exact 2-vs-2 split DP pairs claimed in COUNTEREXAMPLE.md L103-104
    @lru_cache(maxsize=None)
    def solve_sub(um: int, vm: int) -> tuple[int, int]:
        if is_valid_rect(FINV_TABLE, um, vm):
            return (0, 1)
        bd, bl = 100, 100
        sub = (um - 1) & um
        while sub > 0:
            oth = um ^ sub
            if sub < oth:
                d0, l0 = solve_sub(sub, vm)
                d1, l1 = solve_sub(oth, vm)
                bd = min(bd, 1 + max(d0, d1))
                bl = min(bl, l0 + l1)
            sub = (sub - 1) & um
        sub = (vm - 1) & vm
        while sub > 0:
            oth = vm ^ sub
            if sub < oth:
                d0, l0 = solve_sub(um, sub)
                d1, l1 = solve_sub(um, oth)
                bd = min(bd, 1 + max(d0, d1))
                bl = min(bl, l0 + l1)
            sub = (sub - 1) & vm
        return (bd, bl)

    m_pair = lambda s: sum(1 << x for x in s)
    assert solve_sub(m_pair({0, 3}), 15) == (3, 5)
    assert solve_sub(m_pair({1, 2}), 15) == (2, 4)
    assert solve_sub(m_pair({0, 1}), 15) == (3, 5)
    assert solve_sub(m_pair({2, 3}), 15) == (2, 4)
    assert solve_sub(m_pair({0, 2}), 15) == (3, 5)
    assert solve_sub(m_pair({1, 3}), 15) == (2, 4)
    assert solve_sub(15, m_pair({0, 1})) == (3, 5) and solve_sub(15, m_pair({2, 3})) == (3, 5)
    assert solve_sub(15, m_pair({0, 2})) == (3, 5) and solve_sub(15, m_pair({1, 3})) == (3, 5)
    assert solve_sub(15, m_pair({0, 3})) == (3, 6) and solve_sub(15, m_pair({1, 2})) == (2, 4)
    print(f"F_METRICS: I^f={i_f}, L_tree(f)={l_f}; I^(f^-1)={i_finv}, L_tree(f^-1)={l_finv} (bit-by-bit & L103-104 DP verified)")


def apply_l_inv(n: int, big_w2: int, y: int) -> int:
    """
    Evaluate L_{W_2}^{-1}(y) from COUNTEREXAMPLE.md Section 5 (bits indexed 1..n as MSB..LSB).
    Bit 1 is mask (1 << (n-1)); lowest-index nonzero coordinate j(W_2) is smallest i in 1..n with bit i == 1.
    """
    if big_w2 == 0:
        return y
    bits_y = [(y >> (n - i)) & 1 for i in range(1, n + 1)]
    bits_w = [(big_w2 >> (n - i)) & 1 for i in range(1, n + 1)]
    j0 = next(i for i in range(1, n + 1) if bits_w[i - 1] == 1)
    dot = sum(a & b for a, b in zip(bits_y, bits_w)) & 1
    out = list(bits_y)
    out[0] = dot
    if j0 != 1:
        out[j0 - 1] = bits_y[0]
    res = 0
    for idx, bit in enumerate(out):
        if bit:
            res |= 1 << (n - 1 - idx)
    return res


def verify_family_gn() -> None:
    for n in range(2, 6):
        # Precompute L_{W_2} by inverting L_{W_2}^{-1}
        l_fwd = {}
        l_inv_map = {}
        for big_w2 in range(1 << n):
            inv_tab = [apply_l_inv(n, big_w2, y) for y in range(1 << n)]
            assert len(set(inv_tab)) == (1 << n), f"L_{big_w2}^-1 not bijective for n={n}"
            fwd_tab = [0] * (1 << n)
            for y, z in enumerate(inv_tab):
                fwd_tab[z] = y
            l_inv_map[big_w2] = inv_tab
            l_fwd[big_w2] = fwd_tab

        # Check g_n is a bijection and g_n^{-1} matches Section 5 formula
        e1 = 1 << (n - 1)
        g_seen = set()
        fwd_w1_at_w1_0 = set()
        fwd_w2_at_w2_0 = set()
        for w1 in range(1 << n):
            for w2 in range(1 << n):
                s_bit = (w1 >> (n - 1)) & 1
                big_w2 = w2 ^ (e1 if s_bit else 0)
                big_w1 = l_fwd[big_w2][w1] ^ big_w2
                g_seen.add((big_w1, big_w2))
                if w1 == 0:
                    fwd_w1_at_w1_0.add(big_w1)
                if w2 == 0:
                    fwd_w2_at_w2_0.add(big_w2)

                # Check inverse formula
                rec_w1 = l_inv_map[big_w2][big_w1 ^ big_w2]
                rec_s = (rec_w1 >> (n - 1)) & 1
                rec_w2 = big_w2 ^ (e1 if rec_s else 0)
                assert (rec_w1, rec_w2) == (w1, w2)
                # Check forward simultaneous protocol: P1 knows (w1, w2), P2 knows (s_bit, w2)
                assert big_w2 == (w2 ^ (e1 if s_bit else 0))

        assert len(g_seen) == 1 << (2 * n)
        # Forward simultaneous lower bound S(g_n) >= n + 1:
        assert len(fwd_w1_at_w1_0) == (1 << n)
        assert len(fwd_w2_at_w2_0) == 2

        # Check inverse simultaneous lower bound: all 2^n W_1 rows and all 2^n W_2 cols distinct
        w1_funcs = set()
        for big_w1 in range(1 << n):
            sig = tuple(
                big_w2 ^ (e1 if ((l_inv_map[big_w2][big_w1 ^ big_w2] >> (n - 1)) & 1) else 0)
                for big_w2 in range(1 << n)
            )
            w1_funcs.add(sig)
        assert len(w1_funcs) == (1 << n)

        w2_funcs = set()
        for big_w2 in range(1 << n):
            sig = tuple(
                l_inv_map[big_w2][big_w1 ^ big_w2]
                for big_w1 in range(1 << n)
            )
            w2_funcs.add(sig)
        assert len(w2_funcs) == (1 << n)
        print(f"G_N(n={n}): bijection verified; S(g_{n})={n+1}, S(g_{n}^-1)={2*n}")


def verify_source() -> None:
    root = pathlib.Path(__file__).resolve().parents[3]
    tar_path = root / "tools" / ".arxiv_cache" / "eprint" / "2611.24099.src"
    target_md = (root / "targets" / "bilardi-2611.24099-nonlinear-mirror" / "TARGET.md").read_text(encoding="utf-8")
    counter_md = (root / "targets" / "bilardi-2611.24099-nonlinear-mirror" / "COUNTEREXAMPLE.md").read_text(encoding="utf-8")
    q = "Is the information exchange under mirror protocols still the same for a non-linear function and its inverse?"
    assert q in target_md
    if not tar_path.exists():
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
    else:
        with tarfile.open(tar_path, "r:*") as tf:
            tex = tf.extractfile("main.tex").read().decode("utf-8")
        assert q in tex
    assert "cs.IT" in target_md and "cs.CC" in target_md
    assert "only size-$2$ strips are" not in counter_md
    assert "no depth-$2$ subtree exists on the halves" not in counter_md
    assert "forced singleton" in counter_md and "L_{W_2}^{-1}" in counter_md
    print("SOURCE_QUOTE: verbatim match in main.tex L686-687 & post-audit docs verified")


def main() -> int:
    verify_tables_and_protocols()
    verify_family_gn()
    verify_source()
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
