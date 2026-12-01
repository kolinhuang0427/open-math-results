#!/usr/bin/env python3
"""Deterministic exact verification suite for targets/creignou-2011-argrel-affine-1valid.

No floats, no division (/ or //), no math module, no randomness.
Verifies:
1. AST self-audit (zero floats, zero divisions, zero random/math).
2. Post's clone characterization for L_1 and L_2 inside L (all 3-ary affine functions
   and 1-shift homogeneous linear equivalence).
3. Exact equivalence between semantic (C1)-(C3) truth-table enumeration and
   the binary-matroid Whitney-Tutte connectivity + shortest-path symmetric-difference
   witness algorithm across exhaustive small cases and structured edge cases.
4. Constructive minimal-circuit invariant check (Lemma 2: D is a single circuit
   containing both psi and alpha*, with rank(D) == |D| - 1).
5. Logspace reduction correctness: SPAN_GF2 <= Arg-Rel(L_2) (odd-weight formulas only).
6. Deterministic large-scale stress suite (up to n=16, m=24).
"""

import ast
import itertools
import sys
from collections import deque
from pathlib import Path


def ast_self_audit() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal found at line {node.lineno}")
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError(f"Division operator found at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in ("random", "math", "fractions", "decimal"):
                    raise AssertionError(f"Disallowed import {alias.name} at line {node.lineno}")
        if isinstance(node, ast.ImportFrom):
            if node.module in ("random", "math", "fractions", "decimal"):
                raise AssertionError(f"Disallowed import-from {node.module} at line {node.lineno}")


def gf2_rank(vecs: list[int], nvars: int) -> int:
    rows = list(vecs)
    r = 0
    for bit in range(nvars):
        piv = None
        for i in range(r, len(rows)):
            if (rows[i] >> bit) & 1:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and ((rows[i] >> bit) & 1):
                rows[i] ^= rows[r]
        r += 1
    return r


def gf2_in_span(vecs: list[int], target: int, nvars: int) -> bool:
    return gf2_rank(vecs, nvars) == gf2_rank(vecs + [target], nvars)


def gf2_rref(rows: list[int], ncols_basis: int) -> tuple[list[int], list[tuple[int, int]]]:
    rows = list(rows)
    pivots = []
    r = 0
    for c in range(ncols_basis):
        piv = None
        for i in range(r, len(rows)):
            if (rows[i] >> c) & 1:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and ((rows[i] >> c) & 1):
                rows[i] ^= rows[r]
        pivots.append((r, c))
        r += 1
    return rows, pivots


def arg_rel_L1_solve(
    delta_vecs: list[int], alpha_vec: int, psi_idx: int, nvars: int
) -> tuple[list[int] | None, set[int] | None]:
    """Exact polynomial-time solver for Arg-Rel(B), L_2 <= [B] <= L_1.

    Returns (Phi_indices, full_circuit_D) where D subseteq delta_prime union {alpha*}.
    """
    m_orig = len(delta_vecs)
    if psi_idx < 0 or psi_idx >= m_orig:
        raise ValueError("Invalid psi_idx")
    if alpha_vec == 0 or delta_vecs[psi_idx] == 0:
        return None, None

    # Keep original indices for non-tautological formulas in Delta
    kept_orig_indices = [i for i in range(m_orig) if delta_vecs[i] != 0]
    vecs = [delta_vecs[i] for i in kept_orig_indices] + [alpha_vec]
    psi_pos = kept_orig_indices.index(psi_idx)
    a_pos = len(vecs) - 1

    # Greedy basis B_0
    B_pos: list[int] = []
    nonB_pos: list[int] = []
    cur_basis_vecs: list[int] = []
    for j in range(len(vecs)):
        if gf2_rank(cur_basis_vecs + [vecs[j]], nvars) > len(cur_basis_vecs):
            cur_basis_vecs.append(vecs[j])
            B_pos.append(j)
        else:
            nonB_pos.append(j)

    k = len(B_pos)
    aug_rows: list[int] = []
    for coord in range(nvars):
        row = 0
        for bi, b_idx in enumerate(B_pos):
            if (vecs[b_idx] >> coord) & 1:
                row |= 1 << bi
        for ni, n_idx in enumerate(nonB_pos):
            if (vecs[n_idx] >> coord) & 1:
                row |= 1 << (k + ni)
        if row != 0:
            aug_rows.append(row)

    rref, pivs = gf2_rref(aug_rows, k)
    if len(pivs) != k:
        raise AssertionError("Basis matrix should have full column rank k")

    fund: dict[int, set[int]] = {}
    for ni, n_idx in enumerate(nonB_pos):
        cset = {n_idx}
        for r, c in pivs:
            if (rref[r] >> (k + ni)) & 1:
                cset.add(B_pos[c])
        fund[n_idx] = cset

    # BFS in fundamental-circuit bipartite graph G_{B_0}
    B_set = set(B_pos)
    q = deque([psi_pos])
    parent: dict[int, int | None] = {psi_pos: None}
    while q:
        u = q.popleft()
        if u == a_pos:
            break
        if u in B_set:
            nbrs = [f for f in nonB_pos if u in fund[f]]
        else:
            nbrs = [b for b in fund[u] if b != u]
        for v in nbrs:
            if v not in parent:
                parent[v] = u
                q.append(v)

    if a_pos not in parent:
        return None, None

    path: list[int] = []
    cur: int | None = a_pos
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    path.reverse()

    D: set[int] = set()
    for node in path:
        if node not in B_set:
            D ^= fund[node]

    # Verify Lemma 2: D is a single minimal circuit containing psi_pos and a_pos
    if psi_pos not in D or a_pos not in D:
        raise AssertionError("Constructed D missing endpoint")
    xor_sum = 0
    for pos in D:
        xor_sum ^= vecs[pos]
    if xor_sum != 0:
        raise AssertionError("Constructed D does not sum to 0 mod 2")
    if gf2_rank([vecs[pos] for pos in D], nvars) != len(D) - 1:
        raise AssertionError("Constructed D is not a minimal circuit")

    phi_indices = sorted(kept_orig_indices[pos] for pos in D if pos != a_pos)
    return phi_indices, D


def truth_table_arg_rel_L1(
    delta_vecs: list[int], alpha_vec: int, psi_idx: int, nvars: int
) -> list[int] | None:
    """Brute-force semantic (C1)-(C3) checker over all 2^n assignments of x = 1 XOR y."""
    m = len(delta_vecs)

    def sat_mask(a: int) -> int:
        # Formula evaluates to 1 at x iff (c_a + sum a_i x_i) mod 2 == 1,
        # where c_a = 1 ^ (|a|_1 mod 2).
        c_a = 1 ^ (a.bit_count() & 1)
        mask = 0
        for x in range(1 << nvars):
            val = c_a ^ ((a & x).bit_count() & 1)
            if val == 1:
                mask |= 1 << x
        return mask

    f_masks = [sat_mask(a) for a in delta_vecs]
    alpha_mask = sat_mask(alpha_vec)
    all_mask = (1 << (1 << nvars)) - 1

    for sub in range(1, 1 << m):
        if not ((sub >> psi_idx) & 1):
            continue
        inter = all_mask
        for i in range(m):
            if (sub >> i) & 1:
                inter &= f_masks[i]
        # (C1) satisfiable
        if inter == 0:
            continue
        # (C2) Phi |= alpha
        if (inter & alpha_mask) != inter:
            continue
        # (C3) subset-minimal
        minimal = True
        for i in range(m):
            if (sub >> i) & 1:
                sub2 = sub ^ (1 << i)
                inter2 = all_mask
                for j in range(m):
                    if (sub2 >> j) & 1:
                        inter2 &= f_masks[j]
                if (inter2 & alpha_mask) == inter2:
                    minimal = False
                    break
        if minimal:
            return [i for i in range(m) if (sub >> i) & 1]
    return None


def verify_post_clones_and_shift() -> None:
    """Suite 1: Verify all 3-ary affine functions in L, L_0, L_1, L_2, L_3 and 1-shift."""
    all_affine = []
    l0 = []
    l1 = []
    l2 = []
    l3 = []
    for c0 in (0, 1):
        for mask in range(8):
            # Truth table on (x0, x1, x2) in 0..7
            tt = []
            for x in range(8):
                val = c0 ^ ((mask & x).bit_count() & 1)
                tt.append(val)
            all_affine.append((c0, mask, tt))
            is_0repr = tt[0] == 0
            is_1repr = tt[7] == 1
            is_self_dual = all(tt[x] == (1 ^ tt[7 ^ x]) for x in range(8))
            if is_0repr:
                l0.append((c0, mask, tt))
            if is_1repr:
                l1.append((c0, mask, tt))
            if is_0repr and is_1repr:
                l2.append((c0, mask, tt))
            if is_self_dual:
                l3.append((c0, mask, tt))

    if (len(all_affine), len(l0), len(l1), len(l2), len(l3)) != (16, 8, 8, 4, 8):
        raise AssertionError("Unexpected sizes of 3-ary affine clones")

    # Verify 1-shift on every f in L_1: f(x) == 1 iff mask . (1^x) == 0 mod 2
    for c0, mask, tt in l1:
        if c0 != (1 ^ (mask.bit_count() & 1)):
            raise AssertionError("1-reproducing affine constant identity failed")
        for x in range(8):
            y = 7 ^ x
            shifted_eq_zero = 1 if (((mask & y).bit_count() & 1) == 0) else 0
            if tt[x] != shifted_eq_zero:
                raise AssertionError("1-shift equivalence failed")

    # Verify L_2 consists exactly of odd-weight masks (c0 = 0, |mask| odd)
    for c0, mask, _ in l2:
        if c0 != 0 or (mask.bit_count() & 1) != 1:
            raise AssertionError("L_2 characterization failed")

    print("[Suite 1] Post affine clones L_1/L_2 and 1-shift verified (16/8/8/4/8 functions).")


def verify_exhaustive_and_structured() -> None:
    """Suite 2: Exhaustive small cases + rich structured edge-case families vs truth tables."""
    checked = 0
    yes_count = 0

    # 2a. Exhaustive for n=2, m <= 3 over all 4 vectors (including 0 = tautology)
    for m in (1, 2, 3):
        for delta in itertools.product(range(4), repeat=m):
            for alpha in range(4):
                for psi_idx in range(m):
                    bf = truth_table_arg_rel_L1(list(delta), alpha, psi_idx, 2)
                    sol, _ = arg_rel_L1_solve(list(delta), alpha, psi_idx, 2)
                    if (bf is not None) != (sol is not None):
                        raise AssertionError(
                            f"Mismatch n=2 delta={delta} alpha={alpha} psi={psi_idx}: bf={bf}, sol={sol}"
                        )
                    if sol is not None:
                        yes_count += 1
                        verify_witness_truth_table(list(delta), alpha, psi_idx, sol, 2)
                    checked += 1

    # 2b. Deterministic LCG-generated edge cases for n=3,4,5 (with duplicates, tautologies,
    #     parallel elements, cases where another chi == alpha, and L_2-only odd-weight inputs)
    state = 0x13579BDF
    for mode in ("mixed_L1", "pure_L2"):
        for case_id in range(500):
            state = (state * 1103515245 + 12345) & 0x7FFFFFFF
            n = 3 + (state % 3)  # 3, 4, 5
            state = (state * 1103515245 + 12345) & 0x7FFFFFFF
            m = 1 + (state % 7)  # 1..7
            delta = []
            for _ in range(m):
                state = (state * 1103515245 + 12345) & 0x7FFFFFFF
                v = state & ((1 << n) - 1)
                if mode == "pure_L2":
                    if v.bit_count() & 1 == 0:
                        v ^= 1  # force odd Hamming weight (in L_2)
                delta.append(v)
            state = (state * 1103515245 + 12345) & 0x7FFFFFFF
            alpha = state & ((1 << n) - 1)
            if mode == "pure_L2" and (alpha.bit_count() & 1 == 0):
                alpha ^= 1
            psi_idx = case_id % m
            bf = truth_table_arg_rel_L1(delta, alpha, psi_idx, n)
            sol, _ = arg_rel_L1_solve(delta, alpha, psi_idx, n)
            if (bf is not None) != (sol is not None):
                raise AssertionError(
                    f"Mismatch ({mode}) n={n} delta={delta} alpha={alpha} psi={psi_idx}"
                )
            if sol is not None:
                yes_count += 1
                verify_witness_truth_table(delta, alpha, psi_idx, sol, n)
            checked += 1

    # 2c. Explicit tricky edge cases (chi == alpha while psi participates via theta; tautologies; parallel psi)
    tricky = [
        ([0b01, 0b10, 0b11], 0b10, 0, 2),          # chi == alpha, yet {psi, theta} is valid
        ([0b01, 0b01, 0b10, 0b11], 0b10, 1, 2),    # duplicate psi entered after copy
        ([0b00, 0b01, 0b10], 0b11, 0, 2),          # psi is tautology -> NO
        ([0b01, 0b10], 0b00, 0, 2),                # alpha is tautology -> NO
        ([0b01, 0b10, 0b100], 0b100, 0, 3),        # bridge/disconnected -> NO
        ([0b11, 0b11], 0b11, 1, 2),                # psi == chi == alpha -> YES ([1])
    ]
    for delta, alpha, psi_idx, n in tricky:
        bf = truth_table_arg_rel_L1(delta, alpha, psi_idx, n)
        sol, _ = arg_rel_L1_solve(delta, alpha, psi_idx, n)
        if (bf is not None) != (sol is not None):
            raise AssertionError(f"Tricky edge case mismatch: {delta}, {alpha}, {psi_idx}")
        if sol is not None:
            verify_witness_truth_table(delta, alpha, psi_idx, sol, n)
        checked += 1

    print(f"[Suite 2] Exhaustive + structured truth-table checks: {checked} cases, {yes_count} YES witnesses verified.")


def verify_witness_truth_table(
    delta_vecs: list[int], alpha_vec: int, psi_idx: int, phi: list[int], nvars: int
) -> None:
    if psi_idx not in phi:
        raise AssertionError("Witness Phi does not contain psi")
    # Verify (C1)-(C3) directly on all 2^n assignments
    phi_vecs = [delta_vecs[i] for i in phi]
    if any(v == 0 for v in phi_vecs):
        raise AssertionError("Witness contains tautology")

    def entails(sub_vecs: list[int], target: int) -> bool:
        c_t = 1 ^ (target.bit_count() & 1)
        for x in range(1 << nvars):
            sat_all = True
            for v in sub_vecs:
                c_v = 1 ^ (v.bit_count() & 1)
                if (c_v ^ ((v & x).bit_count() & 1)) == 0:
                    sat_all = False
                    break
            if sat_all:
                if (c_t ^ ((target & x).bit_count() & 1)) == 0:
                    return False
        return True

    # (C1): x = all-1s satisfies every 1-reproducing formula
    all_ones = (1 << nvars) - 1
    for v in phi_vecs:
        c_v = 1 ^ (v.bit_count() & 1)
        if (c_v ^ ((v & all_ones).bit_count() & 1)) != 1:
            raise AssertionError("All-ones assignment failed (C1)")
    # (C2)
    if not entails(phi_vecs, alpha_vec):
        raise AssertionError("Witness failed (C2) entailment")
    # (C3)
    for idx in range(len(phi_vecs)):
        sub = phi_vecs[:idx] + phi_vecs[idx + 1 :]
        if entails(sub, alpha_vec):
            raise AssertionError("Witness failed (C3) minimality")


def verify_span_gf2_reduction() -> None:
    """Suite 3: Verify Lemma 3 logspace reduction SPAN_GF2 <= Arg-Rel(L_2)."""
    checked = 0
    in_span_yes = 0
    state = 0x2468ACE0
    for case_id in range(600):
        state = (state * 1103515245 + 12345) & 0x7FFFFFFF
        n = 1 + (state % 6)
        state = (state * 1103515245 + 12345) & 0x7FFFFFFF
        m = state % 7  # allow m=0 too
        us = []
        for _ in range(m):
            state = (state * 1103515245 + 12345) & 0x7FFFFFFF
            us.append(state & ((1 << n) - 1))
        if case_id % 10 == 0:
            w = 0  # explicit zero-target edge case
        elif case_id % 5 == 0 and m > 0:
            # force an explicit linear combination
            state = (state * 1103515245 + 12345) & 0x7FFFFFFF
            comb = state & ((1 << m) - 1)
            w = 0
            for j in range(m):
                if (comb >> j) & 1:
                    w ^= us[j]
        else:
            state = (state * 1103515245 + 12345) & 0x7FFFFFFF
            w = state & ((1 << n) - 1)

        # Reduction: coordinates 0..n-1 = x_1..x_n, bit n = z, bit n+1 = s
        e_z = 1 << n
        e_s = 1 << (n + 1)

        def tilde(v: int) -> int:
            zbit = (v.bit_count() & 1) ^ 1
            return v | (zbit << n)

        delta = [tilde(u) for u in us] + [e_z, e_s]
        psi_idx = len(delta) - 1
        alpha = tilde(w) ^ e_z ^ e_s

        # Every vector in delta union {alpha} must have odd Hamming weight (in L_2)
        for v in delta + [alpha]:
            if (v.bit_count() & 1) != 1:
                raise AssertionError(f"Non-L_2 even-weight formula produced: {bin(v)}")

        in_span = gf2_in_span(us, w, n)
        sol, _ = arg_rel_L1_solve(delta, alpha, psi_idx, n + 2)
        if in_span != (sol is not None):
            raise AssertionError(f"SPAN_GF2 reduction mismatch at case {case_id}")
        if in_span:
            in_span_yes += 1
        checked += 1

    print(f"[Suite 3] SPAN_GF2 <= Arg-Rel(L_2) reduction verified: {checked} cases, {in_span_yes} YES.")


def verify_large_scale_stress() -> None:
    """Suite 4: Large-scale deterministic stress suite up to n=16, m=24."""
    state = 0xCAFEBABE
    yes_cnt = 0
    for trial in range(400):
        state = (state * 1103515245 + 12345) & 0x7FFFFFFF
        n = 8 + (state % 9)   # 8..16
        state = (state * 1103515245 + 12345) & 0x7FFFFFFF
        m = 10 + (state % 15) # 10..24
        delta = []
        for _ in range(m):
            state = (state * 1103515245 + 12345) & 0x7FFFFFFF
            v = state & ((1 << n) - 1)
            if trial % 2 == 0 and (v.bit_count() & 1 == 0):
                v ^= 1
            delta.append(v)
        state = (state * 1103515245 + 12345) & 0x7FFFFFFF
        alpha = state & ((1 << n) - 1)
        if trial % 2 == 0 and (alpha.bit_count() & 1 == 0):
            alpha ^= 1
        psi_idx = trial % m
        sol, _ = arg_rel_L1_solve(delta, alpha, psi_idx, n)
        if sol is not None:
            yes_cnt += 1
            if psi_idx not in sol:
                raise AssertionError("psi_idx missing from witness")
            phi_vecs = [delta[i] for i in sol]
            xor_v = 0
            for v in phi_vecs:
                xor_v ^= v
            if xor_v != alpha:
                raise AssertionError("Witness does not sum to alpha")
            # Linear independence of phi_vecs implies minimal spanning over GF(2)
            if gf2_rank(phi_vecs, n) != len(phi_vecs):
                raise AssertionError("Witness vectors are linearly dependent")

    print(f"[Suite 4] Large-scale stress (n=8..16, m=10..24): 400 cases, {yes_cnt} minimal witnesses verified.")


def main() -> int:
    ast_self_audit()
    print("[Suite 0] AST self-audit PASS (zero floats, zero divisions, zero random/math).")
    verify_post_clones_and_shift()
    verify_exhaustive_and_structured()
    verify_span_gf2_reduction()
    verify_large_scale_stress()
    print("PASS: all verification suites succeeded")
    return 0


if __name__ == "__main__":
    sys.exit(main())
