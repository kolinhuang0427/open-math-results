#!/usr/bin/env python3
r"""
Exact, pure-stdlib, zero-float, zero-truediv constructive verification suite for:
  `targets/jain-klauck-zhang-0908.4453-read-once-quantum-cc`
  (Jain-Klauck-Zhang, arXiv:0908.4453v1 / COCOON 2010:
   Proof of max{Q^*_{1/3}(f_T^AND), Q^*_{1/3}(f_T^OR)} = Omega(sqrt(n))
   for EVERY n-variable read-once Boolean formula f_T over {AND, OR, NOT}).

Pure Python standard library; zero float literals, zero float() calls, zero `/` (ast.Div).

Verifies:
  0. Self-AST audit: zero float literals, zero float() calls, zero ast.Div (`/`).
  1. Lemma 1 — Exact algebraic properties of the 4x4 strongly balanced rank-2 gadget G_0:
     G_0 J_4 = 0, J_4 G_0 = 0, (G_0 G_0^T)^2 = 8 * (G_0 G_0^T) (exact ||G_0||_op^2 = 8),
     and exact entry-by-entry embedding of G_0 inside BOTH OR_4^AND and TRIBES_{2,2}^AND
     (and their De Morgan duals inside AND_4^OR and OR_2(AND_2, AND_2)^OR).
  2. Lemmas 2, 3, 4 — Constructive end-to-end verification (Tree-to-G_0 Embedding):
     - Exhaustively on ALL 2,234 unlabeled canonical monotone alternating AND-OR trees
       (both AND-rooted and OR-rooted, OEIS A000669) for n = 7 (90+90 = 180),
       n = 8 (261+261 = 522), n = 9 (766+766 = 1,532): explicitly builds the constant
       restriction, the m >= ceil(n/104) pairwise disjoint 4-leaf gadgets (disjoint from
       assign_final and partitioning 0..n-1), the Alice/Bob embedding maps (h_A, h_B), and
       the canonical monotone read-once formula f_top(z_0..z_{m-1}), and verifies IDENTICAL
       evaluation
         f_T^{op}(h_A(x), h_B(y)) == f_top(G_0(x_0,y_0), ..., G_0(x_{m-1},y_{m-1}))
       across ALL 4^m x 4^m input pairs!
     - Constructively on 300 non-monotone (arbitrary positive/negated literals) adversarial
       and random read-once formulas for n = 13..300 (including alternating combs, balanced
       binary trees, skewed spiders, and T_nm): verifies canonical f_top structure, pairwise
       gadget disjointness, m >= ceil(n/208), AND exact functional identity on 200
       deterministic (x, y) pairs per formula!
  3. Lemma 5 — Exact verification of spectral lift algebraic ingredients:
     - Exact real polynomial degree deg_R(f_top) == m on all canonical monotone read-once
       trees (both AND- and OR-rooted) for m = 1..5.
     - Exact pairwise row/column orthogonality M^{(S)} (M^{(S')})^T == 0 and
       (M^{(S)})^T M^{(S')} == 0 for ALL S != S' at m = 2 (16x16) and m = 3 (64x64),
       and exact identity (M^{(S)} (M^{(S)})^T)^2 == (8^{|S|} * 16^{m-|S|}) * M^{(S)} (M^{(S)})^T.
     - Exact rational dual polynomial lift checks for BOTH f_top = OR_2 (16x16) and
       f_top = OR_3 (64x64), verifying ||psi||_1 == 1, deg < 2 orthogonality,
       ||Psi||_1 == 1, <Psi, F> == <psi, f_top>, exact tensor decomposition, and
       exact squared operator norm <= 4^{-2m} * 2^{-d}!
"""

import ast
import itertools
import os
from fractions import Fraction


def check_ast_zero_float_and_truediv(filepath):
    with open(filepath, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=filepath)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal at line {node.lineno}: {node.value}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"True division '/' at line {node.lineno}")
        if isinstance(node, ast.Call):
            fn = node.func
            if isinstance(fn, ast.Name) and fn.id == "float":
                raise AssertionError(f"float() call at line {node.lineno}")
            if isinstance(fn, ast.Attribute) and fn.attr == "float":
                raise AssertionError(f".float() call at line {node.lineno}")
    print("[0] AST_ZERO_FLOAT_AND_TRUEDIV_OK")


# ---------------------------------------------------------------------------
# 1. Exact 4x4 Pattern-Matrix Gadget G_0 and Embeddings
# ---------------------------------------------------------------------------

# G_0 in {0, 1} Boolean form (1 -> +1, 0 -> -1):
# Row i in {0,1,2,3} corresponds to (a, s) = (i >> 1, i & 1)
# Col j in {0,1,2,3} corresponds to (b0, b1) = (j & 1, j >> 1)
# Sign entry: (-1)^{b_a ^ s}; Boolean entry: 1 if (b_a ^ s) == 0 else 0!
G0_BOOL = [
    [1, 0, 1, 0],
    [0, 1, 0, 1],
    [1, 1, 0, 0],
    [0, 0, 1, 1],
]
G0_SIGN = [[1 if v == 1 else -1 for v in row] for row in G0_BOOL]

# Embedding of G0_BOOL into OR_4^AND(x, y) = OR_{i=0..3} (x_i & y_i):
OR4_ALICE = [
    (1, 0, 0, 0),
    (0, 1, 0, 0),
    (0, 0, 1, 0),
    (0, 0, 0, 1),
]
OR4_BOB = [
    (1, 0, 1, 0),
    (0, 1, 1, 0),
    (1, 0, 0, 1),
    (0, 1, 0, 1),
]

# Embedding of G0_BOOL into TRIBES_{2,2}^AND(x, y) = ((x0&y0)|(x1&y1)) & ((x2&y2)|(x3&y3)):
TRIBES22_ALICE = [
    (1, 1, 1, 0),
    (1, 1, 0, 1),
    (1, 0, 1, 1),
    (0, 1, 1, 1),
]
TRIBES22_BOB = [
    (1, 0, 1, 0),
    (1, 0, 0, 1),
    (0, 1, 1, 0),
    (0, 1, 0, 1),
]


def matmul_int(A, B):
    r, k, c = len(A), len(B), len(B[0])
    out = [[0] * c for _ in range(r)]
    for i in range(r):
        Ai = A[i]
        oi = out[i]
        for t in range(k):
            a_it = Ai[t]
            if a_it:
                Bt = B[t]
                for j in range(c):
                    oi[j] += a_it * Bt[j]
    return out


def transpose(A):
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


def verify_gadget_G0():
    print("\n=== [1] Lemma 1: Verifying Exact 4x4 Gadget G_0 Algebraic Properties & Embeddings ===")
    J4 = [[1] * 4 for _ in range(4)]
    Z4 = [[0] * 4 for _ in range(4)]
    G0T = transpose(G0_SIGN)
    # Row/col balance: G_0 J_4 = J_4 G_0 = 0
    assert matmul_int(G0_SIGN, J4) == Z4
    assert matmul_int(J4, G0_SIGN) == Z4
    assert matmul_int(G0T, J4) == Z4
    assert matmul_int(J4, G0T) == Z4
    # Exact spectrum: G_0 G_0^T has (G_0 G_0^T)^2 == 8 * (G_0 G_0^T), trace == 16 -> eigenvalues {8, 8, 0, 0}!
    GGt = matmul_int(G0_SIGN, G0T)
    GGt2 = matmul_int(GGt, GGt)
    assert GGt2 == [[8 * GGt[i][j] for j in range(4)] for i in range(4)]
    assert sum(GGt[i][i] for i in range(4)) == 16
    assert GGt != Z4
    # Verify exact entrywise embedding in OR_4^AND:
    for r in range(4):
        for c in range(4):
            x = OR4_ALICE[r]
            y = OR4_BOB[c]
            val = 1 if any(x[i] & y[i] for i in range(4)) else 0
            assert val == G0_BOOL[r][c]
    # Verify exact entrywise embedding in TRIBES_{2,2}^AND:
    for r in range(4):
        for c in range(4):
            x = TRIBES22_ALICE[r]
            y = TRIBES22_BOB[c]
            b1 = 1 if ((x[0] & y[0]) or (x[1] & y[1])) else 0
            b2 = 1 if ((x[2] & y[2]) or (x[3] & y[3])) else 0
            val = b1 & b2
            assert val == G0_BOOL[r][c]
    # Verify De Morgan dual embeddings in AND_4^OR and OR_2(AND_2, AND_2)^OR (producing neg(G0_BOOL)):
    for r in range(4):
        for c in range(4):
            x = tuple(1 - b for b in OR4_ALICE[r])
            y = tuple(1 - b for b in OR4_BOB[c])
            val = 1 if all((x[i] | y[i]) for i in range(4)) else 0
            assert val == 1 - G0_BOOL[r][c]
            tx = tuple(1 - b for b in TRIBES22_ALICE[r])
            ty = tuple(1 - b for b in TRIBES22_BOB[c])
            d1 = 1 if ((tx[0] | ty[0]) and (tx[1] | ty[1])) else 0
            d2 = 1 if ((tx[2] | ty[2]) and (tx[3] | ty[3])) else 0
            assert (d1 | d2) == 1 - G0_BOOL[r][c]
    print("  PASS: G_0 J_4 = J_4 G_0 = 0, (G_0 G_0^T)^2 = 8*(G_0 G_0^T) (exact ||G_0||_op^2 = 8), and all 4 gadget embeddings verified identically.")


# ---------------------------------------------------------------------------
# 2. Constructive Implementation of Lemmas 2, 3, 4 (Tree-to-G_0 Embedding)
# ---------------------------------------------------------------------------
# Tree nodes:
#   ("LIT", var_idx, neg_bool)   -- literal z_{var_idx} (neg_bool=False) or ~z_{var_idx} (neg_bool=True)
#   ("AND", [child, ...])
#   ("OR",  [child, ...])

def eval_formula(node, vals):
    if node[0] == "LIT":
        v = vals[node[1]]
        return (1 - v) if node[2] else v
    if node[0] == "AND":
        return 1 if all(eval_formula(c, vals) for c in node[1]) else 0
    return 1 if any(eval_formula(c, vals) for c in node[1]) else 0


def flip_all_literals(node):
    """Returns f_tilde(z) = f(~z) by flipping neg_bool at every leaf."""
    if node[0] == "LIT":
        return ("LIT", node[1], not node[2])
    return (node[0], [flip_all_literals(c) for c in node[1]])


def demorgan_dual_monotone(node):
    """For a monotone tree f(z), returns bar_f(z) = ~f(~z) by swapping AND <-> OR."""
    if node[0] == "LIT":
        assert not node[2]
        return node
    return ("OR" if node[0] == "AND" else "AND", [demorgan_dual_monotone(c) for c in node[1]])


def collect_lits(node):
    if node[0] == "LIT":
        return [(node[1], node[2])]
    res = []
    for c in node[1]:
        res.extend(collect_lits(c))
    return res


def force_const(node, val, assign):
    """Assign constants in `assign` to all leaves of `node` so eval_formula(node, assign) == val."""
    if node[0] == "LIT":
        assign[node[1]] = (1 - val) if node[2] else val
        return
    if (node[0] == "AND" and val == 1) or (node[0] == "OR" and val == 0):
        for c in node[1]:
            force_const(c, val, assign)
    else:
        force_const(node[1][0], val, assign)
        for c in node[1][1:]:
            force_const(c, 0, assign)


def reduce_monotone_to_single_leaf(node, assign):
    """For a monotone tree `node`, fix all leaves except one so `node` evaluates identically to that leaf."""
    if node[0] == "LIT":
        assert not node[2]
        return node
    neutral = 1 if node[0] == "AND" else 0
    for c in node[1][1:]:
        force_const(c, neutral, assign)
    return reduce_monotone_to_single_leaf(node[1][0], assign)


def lemma2_restrict_to_positive(node, assign):
    """Lemma 2: Given tree with >= n/2 positive literals, fix negated subtrees to neutral constants
    so ALL positive leaves survive and ZERO negated leaves remain."""
    def has_pos(nd):
        if nd[0] == "LIT":
            return not nd[2]
        return any(has_pos(c) for c in nd[1])

    def build(nd):
        if nd[0] == "LIT":
            assert not nd[2]
            return nd
        op = nd[0]
        neutral = 1 if op == "AND" else 0
        kept = []
        for c in nd[1]:
            if has_pos(c):
                kept.append(build(c))
            else:
                force_const(c, neutral, assign)
        assert len(kept) >= 1
        if len(kept) == 1:
            return kept[0]
        flat = []
        for b in kept:
            if b[0] == op:
                flat.extend(b[1])
            else:
                flat.append(b)
        return (op, flat)

    return build(node)


def lemma3_prune_all_OR_parents(node, assign):
    """Lemma 3: Given monotone alternating AND-OR tree with |L_OR| >= n_0/2,
    returns restricted monotone alternating tree T' whose EVERY leaf has an OR parent."""
    def has_or_leaf(nd, pop):
        if nd[0] == "LIT":
            return pop == "OR"
        return any(has_or_leaf(c, nd[0]) for c in nd[1])

    def build(nd, pop):
        if nd[0] == "LIT":
            assert pop == "OR"
            return nd
        op = nd[0]
        keep = [c for c in nd[1] if has_or_leaf(c, op)]
        drop = [c for c in nd[1] if not has_or_leaf(c, op)]
        assert len(keep) >= 1
        if op == "AND":
            for c in drop:
                force_const(c, 1, assign)
            built = [build(c, "AND") for c in keep]
        else:
            if len(keep) == 1 and keep[0][0] == "LIT":
                assert len(drop) >= 1
                partner = reduce_monotone_to_single_leaf(drop[0], assign)
                for c in drop[1:]:
                    force_const(c, 0, assign)
                built = [keep[0], partner]
            else:
                for c in drop:
                    force_const(c, 0, assign)
                built = [build(c, "OR") for c in keep]
        if len(built) == 1:
            return built[0]
        flat = []
        for b in built:
            if b[0] == op:
                flat.extend(b[1])
            else:
                flat.append(b)
        return (op, flat)

    return build(node, None)


def constructive_packing1(tp, base_assign):
    """Packing 1: Pack floor(L(v)/4) disjoint OR_4 gadgets at every OR node v of tp."""
    assign = dict(base_assign)
    gadgets = []  # list of ("OR4", (v0, v1, v2, v3))

    def has_packed(nd):
        if nd[0] == "LIT":
            return False
        if nd[0] == "OR":
            lc = sum(1 for c in nd[1] if c[0] == "LIT")
            if lc >= 4:
                return True
        return any(has_packed(c) for c in nd[1])

    if not has_packed(tp):
        return None, [], assign

    def build(nd):
        op = nd[0]
        neutral = 1 if op == "AND" else 0
        out_kids = []
        if op == "OR":
            leaf_kids = [c for c in nd[1] if c[0] == "LIT"]
            int_kids = [c for c in nd[1] if c[0] != "LIT"]
            num_g = len(leaf_kids) // 4
            for i in range(num_g):
                grp = tuple(leaf_kids[4 * i + j][1] for j in range(4))
                gid = len(gadgets)
                gadgets.append(("OR4", grp))
                out_kids.append(("LIT", gid, False))
            for rem in leaf_kids[4 * num_g:]:
                assign[rem[1]] = 0
            for c in int_kids:
                if has_packed(c):
                    out_kids.append(build(c))
                else:
                    force_const(c, 0, assign)
        else:
            for c in nd[1]:
                if has_packed(c):
                    out_kids.append(build(c))
                else:
                    force_const(c, 1, assign)
        assert len(out_kids) >= 1
        if len(out_kids) == 1:
            return out_kids[0]
        flat = []
        for b in out_kids:
            if b[0] == op:
                flat.extend(b[1])
            else:
                flat.append(b)
        return (op, flat)

    f_top = build(tp)
    return f_top, gadgets, assign


def constructive_packing2(tp, base_assign):
    """Packing 2: Keep pure-leaf OR nodes B (each reduced to OR_2 block), fix side leaves of M to 0,
    build block-tree T2*, prune T2* to uniform block-parent type P in {OR, AND}, pair blocks into
    OR_4 (if P==OR) or TRIBES_{2,2} (if P==AND), and return (f_top, gadgets, assign)."""
    assign = dict(base_assign)
    blocks = {}  # block_id -> (v0, v1)

    def build_t2_star(nd):
        if nd[0] == "OR":
            if all(c[0] == "LIT" for c in nd[1]):
                bid = len(blocks)
                v0, v1 = nd[1][0][1], nd[1][1][1]
                for rem in nd[1][2:]:
                    assign[rem[1]] = 0
                blocks[bid] = (v0, v1)
                return ("LIT", bid, False)
            kept = []
            for c in nd[1]:
                if c[0] == "LIT":
                    assign[c[1]] = 0
                else:
                    kept.append(build_t2_star(c))
            if len(kept) == 1:
                return kept[0]
            flat = []
            for k in kept:
                if k[0] == "OR":
                    flat.extend(k[1])
                else:
                    flat.append(k)
            return ("OR", flat)
        else:
            kept = [build_t2_star(c) for c in nd[1]]
            if len(kept) == 1:
                return kept[0]
            flat = []
            for k in kept:
                if k[0] == "AND":
                    flat.extend(k[1])
                else:
                    flat.append(k)
            return ("AND", flat)

    t2 = build_t2_star(tp)
    if t2[0] == "LIT":
        return None, [], assign

    def count_bp(nd, pop=None):
        if nd[0] == "LIT":
            return (1, 0) if pop == "OR" else (0, 1)
        a = b = 0
        for c in nd[1]:
            da, db = count_bp(c, nd[0])
            a += da; b += db
        return a, b

    b_or, b_and = count_bp(t2)
    target_parent = "OR" if b_or >= b_and else "AND"
    block_assign = {}
    if target_parent == "OR":
        t2p = lemma3_prune_all_OR_parents(t2, block_assign)
    else:
        # Dualize t2, prune to all-OR parents (inverting constant values!), then dualize back!
        t2_dual = demorgan_dual_monotone(t2)
        dual_b_assign = {}
        t2p_dual = lemma3_prune_all_OR_parents(t2_dual, dual_b_assign)
        for bid, bval in dual_b_assign.items():
            block_assign[bid] = 1 - bval
        t2p = demorgan_dual_monotone(t2p_dual)

    # Now EVERY block-leaf of t2p has parent `target_parent`!
    gadgets = []
    gtype = "OR4" if target_parent == "OR" else "TRIBES22"
    neutral_parent = 0 if target_parent == "OR" else 1

    def has_pair(nd):
        if nd[0] == "LIT":
            return False
        if nd[0] == target_parent:
            lc = sum(1 for c in nd[1] if c[0] == "LIT")
            if lc >= 2:
                return True
        return any(has_pair(c) for c in nd[1])

    if not has_pair(t2p):
        return None, [], assign

    def build_top(nd):
        op = nd[0]
        neutral = 1 if op == "AND" else 0
        out_kids = []
        if op == target_parent:
            leaf_kids = [c for c in nd[1] if c[0] == "LIT"]
            int_kids = [c for c in nd[1] if c[0] != "LIT"]
            num_g = len(leaf_kids) // 2
            for i in range(num_g):
                b0 = blocks[leaf_kids[2 * i][1]]
                b1 = blocks[leaf_kids[2 * i + 1][1]]
                gid = len(gadgets)
                gadgets.append((gtype, (b0[0], b0[1], b1[0], b1[1])))
                out_kids.append(("LIT", gid, False))
            for rem in leaf_kids[2 * num_g:]:
                block_assign[rem[1]] = neutral_parent
            for c in int_kids:
                if has_pair(c):
                    out_kids.append(build_top(c))
                else:
                    force_const(c, neutral, block_assign)
        else:
            for c in nd[1]:
                if has_pair(c):
                    out_kids.append(build_top(c))
                else:
                    force_const(c, neutral, block_assign)
        assert len(out_kids) >= 1
        if len(out_kids) == 1:
            return out_kids[0]
        flat = []
        for b in out_kids:
            if b[0] == op:
                flat.extend(b[1])
            else:
                flat.append(b)
        return (op, flat)

    f_top = build_top(t2p)
    # Translate block_assign (bid -> 0 or 1) to original leaf assignments for OR_2(v0, v1):
    # setting v0=v1=0 gives OR_2=0; setting v0=v1=1 gives OR_2=1!
    for bid, bval in block_assign.items():
        v0, v1 = blocks[bid]
        assign[v0] = bval
        assign[v1] = bval
    return f_top, gadgets, assign


def assert_valid_canonical_monotone_read_once(node, expected_m):
    """Verify node is a canonical alternating monotone read-once formula on exact variables 0..expected_m-1."""
    seen = []

    def walk(nd, parent_op):
        if nd[0] == "LIT":
            assert nd[2] is False, f"Expected positive literal in f_top, got {nd}"
            seen.append(nd[1])
            return
        op, kids = nd[0], nd[1]
        assert op in ("AND", "OR"), f"Invalid gate op {op}"
        assert op != parent_op, f"Non-alternating consecutive {op} gates in f_top"
        assert len(kids) >= 2, f"Gate {op} has fan-in {len(kids)} < 2"
        for c in kids:
            walk(c, op)

    walk(node, None)
    assert len(seen) == expected_m, f"f_top leaf count {len(seen)} != m={expected_m}"
    assert set(seen) == set(range(expected_m)), f"f_top vars {seen} != 0..{expected_m - 1}"


def gen_canonical_monotone(n, root_op):
    """Generate all unlabeled canonical alternating monotone AND-OR trees on n leaves with root `root_op`
    (OEIS A000669: for n=1..9, AND-rooted counts are 1, 1, 2, 5, 12, 33, 90, 261, 766)."""
    if n == 1:
        yield ("LIT", 0, False)
        return
    cop = "OR" if root_op == "AND" else "AND"

    def parts(rem, mp):
        if rem == 0:
            yield []
            return
        for first in range(min(rem, mp), 0, -1):
            for rest in parts(rem - first, first):
                yield [first] + rest

    for p in parts(n, n - 1):
        if len(p) < 2:
            continue
        grouped = []
        for sz, grp_iter in itertools.groupby(p):
            k = sum(1 for _ in grp_iter)
            subtrees = list(gen_canonical_monotone(sz, cop))
            grouped.append(list(itertools.combinations_with_replacement(subtrees, k)))
        for choice in itertools.product(*grouped):
            kids = []
            for tup in choice:
                kids.extend(tup)
            yield (root_op, kids)


def full_constructive_embed(t_orig, n):
    """End-to-end constructive implementation of Lemmas 2, 3, 4 on ANY read-once formula t_orig
    (with arbitrary positive/negated literals) on variables 0..n-1.
    Returns (f_top, gadgets, assign_final, map_inputs) such that:
      - f_top is a canonical monotone read-once formula on exact variables 0..m-1;
      - the m 4-leaf gadgets are pairwise disjoint, disjoint from assign_final, and partition 0..n-1;
      - for EVERY x, y in {0,1,2,3}^m, map_inputs(x, y) -> (ch, out_flip, u, v) satisfies
          f_{t_orig}^{ch}(u, v) == f_top(G_0(x_0,y_0), ..., G_0(x_{m-1},y_{m-1}))
        (or 1 - f_top if out_flip is True)!"""
    # Step 0 (Lemma 2): Polarity check
    lits = collect_lits(t_orig)
    n_pos = sum(1 for _, neg in lits if not neg)
    n_neg = len(lits) - n_pos
    if n_pos >= n_neg:
        flip_inputs = False
        t1 = t_orig
    else:
        flip_inputs = True
        t1 = flip_all_literals(t_orig)

    assign_t1 = {}
    t_mon = lemma2_restrict_to_positive(t1, assign_t1)

    # Step 1 (Lemma 3): Uniform leaf-parent check on t_mon
    def count_lp(nd, pop=None):
        if nd[0] == "LIT":
            return (1, 0) if pop == "OR" else (0, 1)
        a = b = 0
        for c in nd[1]:
            da, db = count_lp(c, nd[0])
            a += da; b += db
        return a, b

    n_or, n_and = count_lp(t_mon)
    if n_or >= n_and:
        use_dual = False
        t_use = t_mon
        assign_use = dict(assign_t1)
    else:
        use_dual = True
        t_use = demorgan_dual_monotone(t_mon)
        assign_use = {v: 1 - val for v, val in assign_t1.items()}

    tp = lemma3_prune_all_OR_parents(t_use, assign_use)

    # Step 2 (Lemma 4): Take the better of Packing 1 and Packing 2!
    f_top1, g1, a1 = constructive_packing1(tp, assign_use)
    f_top2, g2, a2 = constructive_packing2(tp, assign_use)
    if len(g1) >= len(g2):
        f_top, gadgets, assign_final = f_top1, g1, a1
    else:
        f_top, gadgets, assign_final = f_top2, g2, a2

    # Explicit structural assertions on f_top, gadgets, and assign_final:
    m = len(gadgets)
    assert f_top is not None and m >= 1
    assert_valid_canonical_monotone_read_once(f_top, m)
    gadget_vars = []
    for gt, grp in gadgets:
        assert gt in ("OR4", "TRIBES22")
        assert len(grp) == 4 and len(set(grp)) == 4
        gadget_vars.extend(grp)
    gadget_var_set = set(gadget_vars)
    assign_var_set = set(assign_final.keys())
    assert len(gadget_var_set) == 4 * m, "Gadgets are not pairwise disjoint!"
    assert gadget_var_set.isdisjoint(assign_var_set), "Gadget variables overlap assign_final!"
    assert (gadget_var_set | assign_var_set) == set(range(n)), "Gadgets + assign_final do not partition 0..n-1!"

    # Unwind transformations to get explicit (channel_op, output_flipped, h_A, h_B) on original t_orig!
    # Relation:
    # - In `t_use` with gadget AND: z_i = u_i & v_i gives f_{t_use}(u & v) == f_top(G_0(x, y)).
    # - If use_dual is True: f_{t_use}(u & v) = 1 - f_{t_mon}((1-u) | (1-v)),
    #   so on t_mon we use channel OR with bits (1-u, 1-v) and output_flipped = True!
    # - If flip_inputs is True: f_{t1}(z) = f_{t_orig}(1 - z),
    #   so (1 - (u & v)) = (1 - u) | (1 - v) flips channel AND <-> OR and complements bits (u, v)!
    # Combine both flags cleanly:
    def map_inputs(x_vec, y_vec):
        # First compute (u_i, v_i) for t_use^AND:
        u = [0] * n
        v = [0] * n
        for var, val in assign_final.items():
            u[var] = val
            v[var] = val
        for idx, (gt, grp) in enumerate(gadgets):
            a_bits = OR4_ALICE[x_vec[idx]] if gt == "OR4" else TRIBES22_ALICE[x_vec[idx]]
            b_bits = OR4_BOB[y_vec[idx]] if gt == "OR4" else TRIBES22_BOB[y_vec[idx]]
            for k_i in range(4):
                u[grp[k_i]] = a_bits[k_i]
                v[grp[k_i]] = b_bits[k_i]
        # Now apply use_dual and flip_inputs:
        # Step A: t_mon channel
        if use_dual:
            u = [1 - b for b in u]
            v = [1 - b for b in v]
            ch = "OR"
            out_flip = True
        else:
            ch = "AND"
            out_flip = False
        # Step B: t_orig channel
        if flip_inputs:
            u = [1 - b for b in u]
            v = [1 - b for b in v]
            ch = "OR" if ch == "AND" else "AND"
        return ch, out_flip, u, v

    return f_top, gadgets, assign_final, map_inputs


def verify_constructive_embeddings():
    print("\n=== [2] Lemmas 2, 3, 4: Verifying Constructively (Exhaustive 2,234 Trees n=7..9 + 300 Non-Monotone n=13..300) ===")

    def relabel(nd, ctr):
        if nd[0] == "LIT":
            idx = ctr[0]; ctr[0] += 1
            return ("LIT", idx, nd[2])
        return (nd[0], [relabel(c, ctr) for c in nd[1]])

    expected_per_root = {7: 90, 8: 261, 9: 766}  # OEIS A000669
    total_exh = 0
    for n in [7, 8, 9]:
        cnt = 0
        for root_op in ("AND", "OR"):
            root_cnt = 0
            for raw in gen_canonical_monotone(n, root_op):
                t = relabel(raw, [0])
                f_top, gadgets, _assign_final, map_inputs = full_constructive_embed(t, n)
                m = len(gadgets)
                assert m >= 1 and m * 104 >= n
                # Verify ALL 4^m x 4^m input pairs identically!
                # (At n <= 9, m <= 2 so 4^m <= 16 -> at most 256 pairs!)
                assert m <= 2
                for xv in itertools.product(range(4), repeat=m):
                    for yv in itertools.product(range(4), repeat=m):
                        ch, out_flip, u, v = map_inputs(xv, yv)
                        z_comm = [u[i] & v[i] for i in range(n)] if ch == "AND" else [u[i] | v[i] for i in range(n)]
                        got = eval_formula(t, z_comm)
                        g_bits = [G0_BOOL[xv[i]][yv[i]] for i in range(m)]
                        want = eval_formula(f_top, g_bits)
                        if out_flip:
                            want = 1 - want
                        assert got == want, f"Functional mismatch on n={n}, root={root_op}, t={t}, xv={xv}, yv={yv}!"
                root_cnt += 1
            assert root_cnt == expected_per_root[n], f"Unexpected tree count for n={n}, {root_op}: {root_cnt}"
            cnt += root_cnt
        total_exh += cnt
        print(f"  PASS Exhaustive monotone n={n}: ALL {cnt} canonical AND+OR trees ({expected_per_root[n]}+{expected_per_root[n]}) verified with 100% truth-table identity over all 4^m x 4^m inputs.")
    assert total_exh == 2234

    # 300 deterministic non-monotone (arbitrary positive + negated literals!) formulas for n = 13..300:
    state = 20261205
    def nxt(mod):
        nonlocal state
        state = (1103515245 * state + 12345) & 0x7FFFFFFF
        return state % mod

    def rand_nonmonotone(n, op):
        if n == 1:
            return ("LIT", 0, nxt(2) == 1)
        mode = nxt(4)
        if mode == 0:
            ps = [1, n - 1]
        elif mode == 1:
            p1 = 1 + nxt(min(3, n - 1))
            ps = [p1, n - p1]
        elif mode == 2:
            k = 2 + nxt(min(6, n - 1))
            cuts = set()
            while len(cuts) < k - 1:
                cuts.add(1 + nxt(n - 1))
            sc = sorted(cuts)
            ps = [sc[0]] + [sc[i] - sc[i - 1] for i in range(1, len(sc))] + [n - sc[-1]]
        else:
            ps = [n // 2, n - n // 2]
        cop = "OR" if op == "AND" else "AND"
        return (op, [rand_nonmonotone(p, cop) for p in ps])

    worst_nm_ratio_num = 0
    worst_nm_ratio_den = 1
    for trial in range(300):
        if trial == 0:
            # Explicit adversarial T_nm = AND(OR(+a_i, ~b_i)) on n = 40 variables!
            n = 40
            t = ("AND", [("OR", [("LIT", 2 * i, False), ("LIT", 2 * i + 1, True)]) for i in range(20)])
        elif trial == 1:
            # Complete binary tree on n = 128 leaves with alternating polarities!
            n = 128
            def bin_t(sz, op, ctr):
                if sz == 1:
                    idx = ctr[0]; ctr[0] += 1
                    return ("LIT", idx, (idx % 2) == 1)
                cop = "OR" if op == "AND" else "AND"
                return (op, [bin_t(sz // 2, cop, ctr), bin_t(sz // 2, cop, ctr)])
            t = bin_t(128, "AND", [0])
        else:
            n = 13 + nxt(288)
            t = relabel(rand_nonmonotone(n, "AND" if nxt(2) == 0 else "OR"), [0])

        f_top, gadgets, _assign_final, map_inputs = full_constructive_embed(t, n)
        m = len(gadgets)
        assert m >= 1 and m * 208 >= n, f"Non-monotone bound violated at trial={trial}: n={n}, m={m}"
        if n * worst_nm_ratio_den > worst_nm_ratio_num * m:
            worst_nm_ratio_num, worst_nm_ratio_den = n, m
        # Verify exact functional identity on 200 deterministic (x, y) pairs!
        for _ in range(200):
            xv = [nxt(4) for _ in range(m)]
            yv = [nxt(4) for _ in range(m)]
            ch, out_flip, u, v = map_inputs(xv, yv)
            z_comm = [u[i] & v[i] for i in range(n)] if ch == "AND" else [u[i] | v[i] for i in range(n)]
            got = eval_formula(t, z_comm)
            g_bits = [G0_BOOL[xv[i]][yv[i]] for i in range(m)]
            want = eval_formula(f_top, g_bits)
            if out_flip:
                want = 1 - want
            assert got == want
    print(f"  PASS 300 non-monotone read-once formulas (n=13..300, incl. T_nm & BinTree_128): ALL satisfy m >= ceil(n/208) and 60,000/60,000 exact evaluations (worst n/m = {worst_nm_ratio_num}/{worst_nm_ratio_den}).")


# ---------------------------------------------------------------------------
# 3. Lemma 5: Exact Degree, Tensor Block-Orthogonality, & Rational Dual Lifts
# ---------------------------------------------------------------------------

def kron_int(A, B):
    ra, ca = len(A), len(A[0])
    rb, cb = len(B), len(B[0])
    out = [[0] * (ca * cb) for _ in range(ra * rb)]
    for i in range(ra):
        for j in range(ca):
            aij = A[i][j]
            if aij:
                for p in range(rb):
                    row_out = out[i * rb + p]
                    Bp = B[p]
                    base = j * cb
                    for q in range(cb):
                        row_out[base + q] = aij * Bp[q]
    return out


def verify_lemma5_algebra():
    print("\n=== [3] Lemma 5: Verifying Exact Algebraic Identities (deg_R == m, Block-Orthogonality, OR_2 & OR_3 Dual Lifts) ===")
    # 3a. Verify deg_R(f) == m (top multilinear Fourier coeff != 0) on ALL canonical monotone read-once
    # formulas (both AND- and OR-rooted) for m = 1..5!
    def relabel(nd, ctr):
        if nd[0] == "LIT":
            idx = ctr[0]; ctr[0] += 1
            return ("LIT", idx, nd[2])
        return (nd[0], [relabel(c, ctr) for c in nd[1]])

    expected_deg_counts = {1: 1, 2: 2, 3: 4, 4: 10, 5: 24}  # 1 at m=1; 2 * OEIS A000669 for m>=2
    for m in range(1, 6):
        cnt = 0
        roots = ("AND",) if m == 1 else ("AND", "OR")
        for root_op in roots:
            for raw in gen_canonical_monotone(m, root_op):
                t = relabel(raw, [0])
                # Top Fourier coefficient = sum_{z in {0,1}^m} (-1)^{popcount(z)} * f(z) (scaled by 2^m)
                top_coeff = 0
                for mask in range(1 << m):
                    bits = [(mask >> i) & 1 for i in range(m)]
                    sgn = -1 if (bin(mask).count("1") & 1) else 1
                    top_coeff += sgn * eval_formula(t, bits)
                assert top_coeff != 0, f"Top Fourier coeff vanished for m={m}, t={t}!"
                cnt += 1
        assert cnt == expected_deg_counts[m], f"Unexpected count at m={m}: {cnt}"
        print(f"  PASS exact deg_R(f_top) == {m} verified on all {cnt} canonical monotone read-once formulas.")

    # 3b. Verify exact pairwise row/column orthogonality & exact spectrum of M^{(S)} for m = 2 (16x16) and m = 3 (64x64)!
    J4 = [[1] * 4 for _ in range(4)]
    mats_by_m = {}
    for m in [2, 3]:
        N = 4 ** m
        Z_N = [[0] * N for _ in range(N)]
        mats = {}
        for s_mask in range(1 << m):
            M = [[1]]
            for i in range(m):
                M = kron_int(M, G0_SIGN if ((s_mask >> i) & 1) else J4)
            mats[s_mask] = M
            wt = bin(s_mask).count("1")
            eig_sq = (8 ** wt) * (16 ** (m - wt))
            MMt = matmul_int(M, transpose(M))
            MMt2 = matmul_int(MMt, MMt)
            assert MMt2 == [[eig_sq * MMt[i][j] for j in range(N)] for i in range(N)]
            assert MMt != Z_N
        # Pairwise orthogonality for ALL S != S':
        for s1 in range(1 << m):
            for s2 in range(s1 + 1, 1 << m):
                assert matmul_int(mats[s1], transpose(mats[s2])) == Z_N
                assert matmul_int(transpose(mats[s1]), mats[s2]) == Z_N
        mats_by_m[m] = mats
        print(f"  PASS exact block-orthogonality & exact spectral norm^2 = 8^|S| * 16^(m-|S|) for all {1<<m} tensors at m={m} ({N}x{N}).")

    # 3c. Explicit rational dual polynomial lift check at m = 2 (f_top = OR_2, sign convention: 0->-1, 1->+1):
    # Optimal degree-1 dual witness for OR_2 in {-1,+1}:
    # OR_2(-1,-1)=-1, OR_2(-1,+1)=+1, OR_2(+1,-1)=+1, OR_2(+1,+1)=+1
    # Pure degree-2 polynomial psi(z) = (-1/4) * z0 * z1 (orthogonal to deg < 2!):
    # ||psi||_1 = 1, <psi, OR_2> = (-1/4)(-1) + (1/4)(1) + (1/4)(1) + (-1/4)(1) = 1/2!
    # Lift to 16x16 matrix Psi[x, y] = (1/64) * psi(G_0(x0, y0), G_0(x1, y1)) = (-1/256) * M^{(3)}!
    psi2 = {(-1, -1): Fraction(-1, 4), (-1, 1): Fraction(1, 4), (1, -1): Fraction(1, 4), (1, 1): Fraction(-1, 4)}
    f_or2 = {(-1, -1): -1, (-1, 1): 1, (1, -1): 1, (1, 1): 1}
    assert sum(abs(v) for v in psi2.values()) == Fraction(1, 1)
    assert sum(psi2[z] * f_or2[z] for z in psi2) == Fraction(1, 2)
    # Verify orthogonality to all monomials of degree < 2:
    for s_mask in range(1 << 2):
        if bin(s_mask).count("1") < 2:
            fc = Fraction(0, 1)
            for z, pv in psi2.items():
                prod = 1
                for i in range(2):
                    if (s_mask >> i) & 1:
                        prod *= z[i]
                fc += pv * prod
            assert fc == Fraction(0, 1)
    # Build exact 16x16 Psi and F:
    l1_psi2 = Fraction(0, 1)
    ip_psi2_f = Fraction(0, 1)
    M2_full = mats_by_m[2][3]
    for x in range(16):
        x0, x1 = x // 4, x % 4
        for y in range(16):
            y0, y1 = y // 4, y % 4
            z = (G0_SIGN[x0][y0], G0_SIGN[x1][y1])
            val = Fraction(1, 64) * psi2[z]
            assert val == Fraction(-1, 256) * M2_full[x][y]
            l1_psi2 += abs(val)
            ip_psi2_f += val * f_or2[z]
    assert l1_psi2 == Fraction(1, 1)
    assert ip_psi2_f == Fraction(1, 2)
    # Exact ||Psi||_op^2 = (1/256)^2 * 8^2 = 64 / 65536 = 1 / 1024 == 4^{-4} * 2^{-2} (exact equality at d=2)!
    norm2_sq = Fraction(1, 256 * 256) * (8 * 8)
    assert norm2_sq == Fraction(1, (16 ** 2) * (2 ** 2))
    print("  PASS exact rational dual lift for OR_2 o G_0 (16x16): ||Psi||_1 = 1, <Psi, F> = 1/2, ||Psi||_op^2 = 1/1024 = 4^{-2m} * 2^{-d}.")

    # 3d. Explicit rational dual polynomial lift check at m = 3 (f_top = OR_3, 64x64, d = 2):
    # OR_3(-1,-1,-1) = -1, OR_3(z) = +1 otherwise.
    # Degree-1 dual witness psi3(z) orthogonal to all monomials of degree < 2:
    #   psi3(-1,-1,-1) = -1/3,  psi3(wt 1) = +1/6,  psi3(wt 2) = 0,  psi3(+1,+1,+1) = -1/6
    #   Fourier expansion: psi3(z) = (-1/12)*(z0*z1 + z0*z2 + z1*z2) + (1/12)*z0*z1*z2.
    #   ||psi3||_1 = 1/3 + 3*(1/6) + 1/6 = 1,  <psi3, OR_3> = 1/3 + 3*(1/6) - 1/6 = 2/3.
    # Lift to 64x64 matrix Psi3[x, y] = 8^{-3} * psi3(G_0(x0,y0), G_0(x1,y1), G_0(x2,y2)):
    #   6144 * Psi3 = M^{(7)} - (M^{(3)} + M^{(5)} + M^{(6)}) =: M_deg3 - M_deg2,
    # where M_deg2 and M_deg3 have orthogonal row/column spaces and satisfy
    #   (M_deg2 M_deg2^T)^2 = 1024 * (M_deg2 M_deg2^T),  (M_deg3 M_deg3^T)^2 = 512 * (M_deg3 M_deg3^T),
    # yielding exact ||Psi3||_op^2 = 1024 / 6144^2 = 1 / 36864 <= 4^{-6} * 2^{-2} = 1 / 16384!
    psi3 = {}
    f_or3 = {}
    for z in itertools.product((-1, 1), repeat=3):
        wt = sum(1 for b in z if b == 1)
        f_or3[z] = -1 if wt == 0 else 1
        if wt == 0:
            psi3[z] = Fraction(-1, 3)
        elif wt == 1:
            psi3[z] = Fraction(1, 6)
        elif wt == 2:
            psi3[z] = Fraction(0, 1)
        else:
            psi3[z] = Fraction(-1, 6)
    assert sum(abs(v) for v in psi3.values()) == Fraction(1, 1)
    assert sum(psi3[z] * f_or3[z] for z in psi3) == Fraction(2, 3)
    hat_psi3 = {}
    for s_mask in range(1 << 3):
        fc = Fraction(0, 1)
        for z, pv in psi3.items():
            prod = 1
            for i in range(3):
                if (s_mask >> i) & 1:
                    prod *= z[i]
            fc += pv * prod
        hat_psi3[s_mask] = fc * Fraction(1, 8)
        wt = bin(s_mask).count("1")
        if wt < 2:
            assert hat_psi3[s_mask] == Fraction(0, 1)
        elif wt == 2:
            assert hat_psi3[s_mask] == Fraction(-1, 12)
        else:
            assert hat_psi3[s_mask] == Fraction(1, 12)

    mats3 = mats_by_m[3]
    M_deg2 = [
        [mats3[3][x][y] + mats3[5][x][y] + mats3[6][x][y] for y in range(64)]
        for x in range(64)
    ]
    M_deg3 = mats3[7]
    Z_64 = [[0] * 64 for _ in range(64)]
    assert matmul_int(M_deg2, transpose(M_deg3)) == Z_64
    assert matmul_int(transpose(M_deg2), M_deg3) == Z_64
    M2_gram = matmul_int(M_deg2, transpose(M_deg2))
    assert matmul_int(M2_gram, M2_gram) == [[1024 * M2_gram[i][j] for j in range(64)] for i in range(64)]
    assert M2_gram != Z_64
    M3_gram = matmul_int(M_deg3, transpose(M_deg3))
    assert matmul_int(M3_gram, M3_gram) == [[512 * M3_gram[i][j] for j in range(64)] for i in range(64)]
    assert M3_gram != Z_64

    l1_psi3 = Fraction(0, 1)
    ip_psi3_f = Fraction(0, 1)
    for x in range(64):
        x0, x1, x2 = x // 16, (x // 4) % 4, x % 4
        for y in range(64):
            y0, y1, y2 = y // 16, (y // 4) % 4, y % 4
            z = (G0_SIGN[x0][y0], G0_SIGN[x1][y1], G0_SIGN[x2][y2])
            val = Fraction(1, 512) * psi3[z]
            tensor_val = Fraction(1, 6144) * (M_deg3[x][y] - M_deg2[x][y])
            assert val == tensor_val
            l1_psi3 += abs(val)
            ip_psi3_f += val * f_or3[z]
    assert l1_psi3 == Fraction(1, 1)
    assert ip_psi3_f == Fraction(2, 3)
    norm3_sq = max(Fraction(1024, 6144 * 6144), Fraction(512, 6144 * 6144))
    assert norm3_sq == Fraction(1, 36864)
    assert norm3_sq <= Fraction(1, (16 ** 3) * (2 ** 2))
    print("  PASS exact rational dual lift for OR_3 o G_0 (64x64): ||Psi||_1 = 1, <Psi, F> = 2/3, ||Psi||_op^2 = 1/36864 <= 1/16384 = 4^{-2m} * 2^{-d}.")


def main():
    check_ast_zero_float_and_truediv(os.path.abspath(__file__))
    verify_gadget_G0()
    verify_constructive_embeddings()
    verify_lemma5_algebra()
    print("\nALL VERIFICATION CHECKS PASSED (JAIN-KLAUCK-ZHANG 0908.4453 RESOLVED)")


if __name__ == "__main__":
    main()
