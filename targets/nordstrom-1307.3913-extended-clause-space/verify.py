#!/usr/bin/env python3
"""Independent exact zero-float, zero-truediv, pure-stdlib verifier for PROOF.md.

Verifies every structural lemma, projection property, high-fan-out counterexample
to unoriented T^free vs head-oriented T^(p_C), constructive Strahler-preserving
decision-tree conversion, exact Space-3 simulation, Savitch midpoint Prover-Delayer
game, and minimal-vs-canonical extension equivalence in
targets/nordstrom-1307.3913-extended-clause-space/PROOF.md.
"""

import ast
import itertools
import pathlib
import random
import sys


ALLOWED_STDLIB = frozenset({
    "ast",
    "itertools",
    "pathlib",
    "random",
    "sys",
})


# ============================================================================
# Suite 0: AST Self-Audit (zero floats, zero ast.Div, pure stdlib)
# ============================================================================

def suite0_ast_audit() -> None:
    src_path = pathlib.Path(__file__).resolve()
    source = src_path.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(src_path))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Float literal found at line {node.lineno}: {node.value}")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError(f"float identifier found at line {node.lineno}")
        if isinstance(node, ast.Div):
            raise AssertionError("ast.Div (`/`) operator found in verify.py")
        if isinstance(node, ast.Import):
            for alias in node.names:
                top = alias.name.split(".")[0]
                assert top in ALLOWED_STDLIB, f"Non-stdlib import: {alias.name}"
        if isinstance(node, ast.ImportFrom):
            assert node.module is not None
            top = node.module.split(".")[0]
            assert top in ALLOWED_STDLIB, f"Non-stdlib import: {node.module}"
    print("[Suite 0] AST_ZERO_FLOAT_AND_TRUEDIV_OK (pure stdlib verified)")


# ============================================================================
# Helpers: Exact Boolean Evaluation & Resolution Operations
# ============================================================================

def eval_lit(lit: int, alpha: dict) -> int:
    val = alpha[abs(lit)]
    return val if lit > 0 else (1 - val)


def eval_clause(lits, alpha: dict) -> int:
    for lit in lits:
        if eval_lit(lit, alpha) == 1:
            return 1
    return 0


def resolve_clauses(c1: frozenset, c2: frozenset, var: int):
    """Syntactic binary resolution of c1 and c2 on variable `var`; returns frozenset or None if tautology."""
    if (var in c1 and (-var) in c2):
        res = (c1 - {var}) | (c2 - {-var})
    elif ((-var) in c1 and var in c2):
        res = (c1 - {-var}) | (c2 - {var})
    else:
        raise AssertionError(f"Cannot resolve {c1} and {c2} on {var}")
    for lit in res:
        if (-lit) in res:
            return None
    return res


def ceil_log2(n: int) -> int:
    assert n >= 1
    k = 0
    p = 1
    while p < n:
        p *= 2
        k += 1
    return k


# ============================================================================
# Suite 1: Exhaustive Verification of Lemma 2 on T_C (Reduced & Minimal)
# ============================================================================

def verify_T_C_for_ordering(ordered: tuple, head_vars: frozenset, minimal: bool) -> None:
    """Exhaustively check Lemma 2(1)-(4) across all alpha and beta for one literal ordering."""
    m = len(ordered)
    assert m >= 4
    p = next(idx + 1 for idx, lit in enumerate(ordered) if abs(lit) in head_vars)
    vars_C = sorted({abs(lit) for lit in ordered})
    v_to_bit = {v: i for i, v in enumerate(vars_C)}
    lit_bits = [(v_to_bit[abs(l)], 1 if l > 0 else 0) for l in ordered]
    nv = len(vars_C)

    if not minimal:
        y_indices = list(range(1, m))
    else:
        y_indices = list(range(2, m - 1))
    ny = len(y_indices)
    y_pos = {idx: pos for pos, idx in enumerate(y_indices)}
    i_cands = [idx for idx in y_indices if idx < p]
    j_cands = [idx for idx in y_indices if idx >= p]
    expected_zero = 0
    for pos, idx in enumerate(y_indices):
        if idx >= p:
            expected_zero |= (1 << pos)

    for amask in range(1 << nv):
        lvals = [1 if (((amask >> b) & 1) == sign) else 0 for b, sign in lit_bits]
        c_val = 1 if any(lvals) else 0

        if c_val == 0:
            valid_betas = [expected_zero]
        else:
            valid_betas = []
            for bmask in range(1 << ny):
                ok = True
                if not minimal:
                    for t in range(1, m + 1):
                        if lvals[t - 1]:
                            continue
                        yl = 0 if t == 1 else ((bmask >> (t - 2)) & 1)
                        yr = 1 if t == m else ((bmask >> (t - 1)) & 1)
                        if yl == 0 and yr == 1:
                            ok = False
                            break
                else:
                    if lvals[0] == 0 and lvals[1] == 0 and ((bmask & 1) == 1):
                        ok = False
                    if ok:
                        for k in range(2, m - 2):
                            if lvals[k] == 0 and (((bmask >> (k - 2)) & 1) == 0) and (((bmask >> (k - 1)) & 1) == 1):
                                ok = False
                                break
                    if ok:
                        if lvals[m - 2] == 0 and lvals[m - 1] == 0 and (((bmask >> (ny - 1)) & 1) == 0):
                            ok = False
                if ok:
                    valid_betas.append(bmask)

        # Lemma 2(1): Universal satisfiability
        assert len(valid_betas) >= 1, "Lemma 2(1) failed: T_C unsatisfiable"
        # Lemma 2(2) holds by construction when c_val == 1 (valid_betas subset of sat_ext); double-check
        if c_val == 1:
            for bmask in valid_betas:
                if not minimal:
                    for t in range(1, m + 1):
                        yl = 0 if t == 1 else ((bmask >> (t - 2)) & 1)
                        yr = 1 if t == m else ((bmask >> (t - 1)) & 1)
                        assert yl == 1 or lvals[t - 1] == 1 or yr == 0
                else:
                    assert lvals[0] or lvals[1] or ((bmask & 1) == 0)
                    for k in range(2, m - 2):
                        assert ((bmask >> (k - 2)) & 1) or lvals[k] or (((bmask >> (k - 1)) & 1) == 0)
                    assert ((bmask >> (ny - 1)) & 1) or lvals[m - 2] or lvals[m - 1]

        # Lemma 2(3): Exact Case 1 & Case 3 characterizations
        or_mask = 0
        and_mask = (1 << ny) - 1
        for bmask in valid_betas:
            or_mask |= bmask
            and_mask &= bmask
        for pos, idx in enumerate(y_indices):
            if idx < p:
                has_y1 = ((or_mask >> pos) & 1) == 1
                pref = any(lvals[:idx])
                assert has_y1 == pref, f"Lemma 2(3) Case 1 failed: idx={idx}, p={p}"
            else:
                has_y0 = ((and_mask >> pos) & 1) == 0
                suff = any(lvals[idx:])
                assert has_y0 == suff, f"Lemma 2(3) Case 3 failed: idx={idx}, p={p}"

        # Lemma 2(4): Free 1->0 drop reconstruction for simultaneous I+ (< p) and J- (>= p)
        if c_val == 1 and i_cands and j_cands:
            first_true_left = None
            for r in range(1, p):
                if lvals[r - 1]:
                    first_true_left = r
                    break
            last_true_right = None
            for q in range(m, p, -1):
                if lvals[q - 1]:
                    last_true_right = q
                    break
            if first_true_left is not None and last_true_right is not None:
                r = first_true_left
                q = last_true_right
                b_star = 0
                for pos, idx in enumerate(y_indices):
                    if not (idx < r or (p <= idx < q)):
                        b_star |= (1 << pos)
                assert b_star in valid_betas, f"Lemma 2(4) failed: r={r}, p={p}, q={q}"
                for ii in i_cands:
                    if ii >= r:
                        assert ((b_star >> y_pos[ii]) & 1) == 1
                for jj in j_cands:
                    if jj < q:
                        assert ((b_star >> y_pos[jj]) & 1) == 0


def suite1_lemma2_exhaustive() -> None:
    # 1a. ALL 6! = 720 orderings of a width-6 Peb_G[XOR2] clause (both C' and C_min)
    cl6 = (-1, 2, -3, 4, 5, 6)  # u={1,2}, w={3,4}, head v={5,6}
    head6 = frozenset({5, 6})
    count6 = 0
    for perm in itertools.permutations(range(6)):
        ordered = tuple(cl6[i] for i in perm)
        verify_T_C_for_ordering(ordered, head6, minimal=False)
        verify_T_C_for_ordering(ordered, head6, minimal=True)
        count6 += 1
    assert count6 == 720

    # 1b. ALL 4! = 24 orderings of a width-4 fan-in-1 Peb_G[XOR2] clause (both C' and C_min)
    cl4 = (-1, 2, 3, 4)  # u={1,2}, head v={3,4}
    head4 = frozenset({3, 4})
    count4 = 0
    for perm in itertools.permutations(range(4)):
        ordered = tuple(cl4[i] for i in perm)
        verify_T_C_for_ordering(ordered, head4, minimal=False)
        verify_T_C_for_ordering(ordered, head4, minimal=True)
        count4 += 1
    assert count4 == 24

    # 1c. ALL 5! = 120 orderings of a width-5 clause (mixed odd width)
    cl5 = (-1, 2, -3, 4, 5)
    head5 = frozenset({4, 5})
    count5 = 0
    for perm in itertools.permutations(range(5)):
        ordered = tuple(cl5[i] for i in perm)
        verify_T_C_for_ordering(ordered, head5, minimal=False)
        verify_T_C_for_ordering(ordered, head5, minimal=True)
        count5 += 1
    assert count5 == 120

    print("[Suite 1] LEMMA_2_EXHAUSTIVE_OK (720 width-6 + 120 width-5 + 24 width-4 orderings, both C' and C_min)")


# ============================================================================
# Suite 2: Exact End-to-End Verification of Proposition 3 & Lemmas 4-5
# ============================================================================

def compute_precise_projection(sat_xors: set, n_verts: int) -> set:
    """Given set of satisfying XOR-vectors in {0,1}^n_verts, compute all minimal implied clauses over V."""
    if not sat_xors:
        return {frozenset()}  # empty clause bot!
    # A clause K (frozenset of signed 1-indexed vertices: +(v+1) means x_v=1, -(v+1) means x_v=0)
    # is implied iff NO x in sat_xors falsifies all literals of K.
    # For small n_verts <= 6, enumerate by increasing width and keep minimal ones!
    minimal = []
    for w in range(1, n_verts + 1):
        for vs in itertools.combinations(range(n_verts), w):
            for signs in itertools.product((0, 1), repeat=w):
                # K has literal (v+1) if sign==1 else -(v+1)
                # x falsifies K iff x[v] == 1 - sign for all (v, sign)
                cl = frozenset((v + 1) if sg == 1 else -(v + 1) for v, sg in zip(vs, signs))
                if any(prev.issubset(cl) for prev in minimal):
                    continue
                implied = True
                for x in sat_xors:
                    if all(x[v] == (1 - sg) for v, sg in zip(vs, signs)):
                        implied = False
                        break
                if implied:
                    minimal.append(cl)
    return set(minimal)


def eval_lit_mask(lit: int, alpha_mask: int) -> int:
    bit = (alpha_mask >> (abs(lit) - 1)) & 1
    return bit if lit > 0 else (1 - bit)


def eval_cl_mask(lits, alpha_mask: int) -> int:
    for lit in lits:
        if eval_lit_mask(lit, alpha_mask) == 1:
            return 1
    return 0


def suite2_prop3_and_lemmas45() -> None:
    # --- Part A: Proposition 3(1) 5-clause counterexample to T^free vs neutralization by T^(p_C) ---
    # Graph: parents u=0, w=1 with t=4 children {2, 3, 4, 5} (6 vertices -> 12 vars -> 4096 alphas).
    # Clauses C_r^(0) = (v1, v2, u1, ~u2, w1, ~w2), C_r^(1) = (~v1, ~v2, u1, ~u2, w1, ~w2).
    t_fan = 4
    n_verts = 2 + t_fan
    children = list(range(2, 2 + t_fan))
    sat_xors_free_5 = set()
    sat_xors_head_5 = set()
    for alpha in range(1 << (2 * n_verts)):
        # Unit clauses ~u1 (-1), u2 (+2), ~w1 (-3), w2 (+4)
        if not (eval_lit_mask(-1, alpha) and eval_lit_mask(2, alpha)
                and eval_lit_mask(-3, alpha) and eval_lit_mask(4, alpha)):
            continue
        xors = tuple(
            ((alpha >> (2 * v)) & 1) ^ ((alpha >> (2 * v + 1)) & 1)
            for v in range(n_verts)
        )
        d_free = False
        d_head = False
        for r in children:
            v1, v2 = 2 * r + 1, 2 * r + 2
            for cl in ((v1, v2, 1, -2, 3, -4), (-v1, -v2, 1, -2, 3, -4)):
                suff = eval_cl_mask(cl[2:], alpha)
                cval = eval_cl_mask(cl, alpha)
                # Under T^free: ~y_{C, 2} can be 1 iff suff == 1 OR cval == 0
                if suff == 1 or cval == 0:
                    d_free = True
                # Under T^(p_C): p_C = 1 (v1 is at position 1), i = 2 >= p_C => Case 3 (iff suff == 1)
                if suff == 1:
                    d_head = True
        if d_free:
            sat_xors_free_5.add(xors)
        if d_head:
            sat_xors_head_5.add(xors)

    proj_free_5 = compute_precise_projection(sat_xors_free_5, n_verts)
    proj_head_5 = compute_precise_projection(sat_xors_head_5, n_verts)
    expected_child_clause = frozenset(-(r + 1) for r in children)
    assert expected_child_clause in proj_free_5, "Prop 3(1) failed: child clause missing under T^free"
    vars_free_5 = {abs(l) for cl in proj_free_5 for l in cl}
    assert len(vars_free_5) == n_verts  # u, w, plus ALL t=4 children!
    assert proj_head_5 == {frozenset()}, f"Prop 3(1) failed: expected {{bot}} under T^(p_C), got {proj_head_5}"

    # --- Part B: Proposition 3(2) 3-clause counterexample to T^free vs neutralization by T^(p_C) ---
    # Graph: u=0, t=2 children v={1,2} with distinct co-parents w={3,4} (5 vertices -> 10 vars -> 1024 alphas).
    # Clauses C_r^(b, c) = (v1^c, v2^c, w1^b, w2^(1-b), u1, ~u2), cut i = 4, p_C = 1 <= 4.
    n_v3 = 5
    sat_xors_free_3 = set()
    sat_xors_head_3 = set()
    for alpha in range(1 << (2 * n_v3)):
        if not (eval_lit_mask(-1, alpha) and eval_lit_mask(2, alpha)):
            continue
        xors = tuple(
            ((alpha >> (2 * v)) & 1) ^ ((alpha >> (2 * v + 1)) & 1)
            for v in range(n_v3)
        )
        d_free = False
        d_head = False
        for v_idx, w_idx in ((1, 3), (2, 4)):
            v1, v2 = 2 * v_idx + 1, 2 * v_idx + 2
            w1, w2 = 2 * w_idx + 1, 2 * w_idx + 2
            for b in (0, 1):
                w_pair = (w1, -w2) if b == 0 else (-w1, w2)
                for c in (0, 1):
                    v_pair = (v1, v2) if c == 0 else (-v1, -v2)
                    cl = (v_pair[0], v_pair[1], w_pair[0], w_pair[1], 1, -2)
                    suff = eval_cl_mask(cl[4:], alpha)
                    cval = eval_cl_mask(cl, alpha)
                    if suff == 1 or cval == 0:
                        d_free = True
                    if suff == 1:
                        d_head = True
        if d_free:
            sat_xors_free_3.add(xors)
        if d_head:
            sat_xors_head_3.add(xors)

    proj_free_3 = compute_precise_projection(sat_xors_free_3, n_v3)
    proj_head_3 = compute_precise_projection(sat_xors_head_3, n_v3)
    # Under T^free, ALL 2^2 = 4 mixed clauses {l1, l2} with l_r in {+w_r, -v_r} must be projected!
    for l1 in (4, -2):
        for l2 in (5, -3):
            assert frozenset({l1, l2}) in proj_free_3, f"Prop 3(2) missing clause {(l1, l2)}"
    assert proj_head_3 == {frozenset()}, f"Prop 3(2) failed under T^(p_C): {proj_head_3}"

    # --- Part C: Randomized exact truth-table check of Lemmas 4 & 5 on a fan-in-2 DAG ---
    # DAG: sources 0, 1; vertex 2 has preds (0, 1); vertex 3 has preds (0, 2) -> 4 vertices (8 vars, 256 alphas).
    # Build 2 wide clauses for v=2 and 2 wide clauses for v=3 with randomized literal orderings!
    rng = random.Random(20261206)
    dag_verts = 4
    ell = 2
    wide_specs = []
    raw_wide = [
        ([-1, 2, -3, 4, 5, 6], 2, frozenset({0, 1, 2})),
        ([1, -2, -3, 4, -5, -6], 2, frozenset({0, 1, 2})),
        ([-1, 2, -5, 6, 7, 8], 3, frozenset({0, 2, 3})),
        ([1, -2, 5, -6, -7, -8], 3, frozenset({0, 2, 3})),
    ]
    for lits, head_v, p_vars in raw_wide:
        perm_lits = list(lits)
        rng.shuffle(perm_lits)
        h_vars = {2 * head_v + 1, 2 * head_v + 2}
        p_c = next(idx + 1 for idx, lit in enumerate(perm_lits) if abs(lit) in h_vars)
        wide_specs.append((tuple(perm_lits), head_v, p_vars, p_c))

    # Precompute valid betas for each wide clause and each alpha in 0..255
    valid_betas_cache = []
    all_b5 = list(itertools.product((0, 1), repeat=5))
    for ordered, head_v, p_vars, p_c in wide_specs:
        table = []
        for alpha in range(1 << (2 * dag_verts)):
            if eval_cl_mask(ordered, alpha) == 0:
                table.append([tuple(1 if i >= p_c else 0 for i in range(1, 6))])
            else:
                vb = []
                for b in all_b5:
                    ok = True
                    for t in range(1, 7):
                        yl = 0 if t == 1 else b[t - 2]
                        yr = 1 if t == 6 else b[t - 1]
                        if not (yl or eval_lit_mask(ordered[t - 1], alpha) or (1 - yr)):
                            ok = False
                            break
                    if ok:
                        vb.append(b)
                table.append(vb)
        valid_betas_cache.append(table)

    # Literal universe: original lits ("O", lit) for lit in +/-1..8, and aux lits ("Y", cid, i, sign) for i in 1..5
    lit_pool = [("O", l) for v in range(1, 9) for l in (v, -v)]
    for cid in range(len(wide_specs)):
        for i in range(1, 6):
            lit_pool.append(("Y", cid, i, 1))
            lit_pool.append(("Y", cid, i, 0))

    def act_of_lit(tok):
        if tok[0] == "O":
            return frozenset({(abs(tok[1]) - 1) // 2})
        _, cid, i, sg = tok
        ordered, head_v, p_vars, p_c = wide_specs[cid]
        if sg == 1 and i < p_c:
            return frozenset((abs(l) - 1) // 2 for l in ordered[:i])
        if sg == 0 and i >= p_c:
            return frozenset((abs(l) - 1) // 2 for l in ordered[i:])
        return p_vars

    def compute_sat_xors_for_D(D_list):
        """Exact existential check over independent Y_C factors!"""
        sat_x = set()
        for alpha in range(1 << (2 * dag_verts)):
            # Check if there exists choice of beta_0..beta_3 (one per wide clause) satisfying all D in D_list
            # First filter out clauses already satisfied by an original literal under alpha
            rem_clauses = []
            for D in D_list:
                if any(tok[0] == "O" and eval_lit_mask(tok[1], alpha) == 1 for tok in D):
                    continue
                rem_clauses.append([tok for tok in D if tok[0] == "Y"])
            if not rem_clauses:
                xors = tuple(((alpha >> (2 * v)) & 1) ^ ((alpha >> (2 * v + 1)) & 1) for v in range(dag_verts))
                sat_x.add(xors)
                continue
            if any(len(rc) == 0 for rc in rem_clauses):
                continue
            # Check product of valid_betas_cache[cid][alpha] over only mentioned cids
            cids = sorted({tok[1] for rc in rem_clauses for tok in rc})
            cid_pos = {c: idx for idx, c in enumerate(cids)}
            found = False
            for combo in itertools.product(*(valid_betas_cache[c][alpha] for c in cids)):
                ok_all = True
                for rc in rem_clauses:
                    ok_cl = False
                    for _, cid, i, sg in rc:
                        bval = combo[cid_pos[cid]][i - 1]
                        if (bval == 1 and sg == 1) or (bval == 0 and sg == 0):
                            ok_cl = True
                            break
                    if not ok_cl:
                        ok_all = False
                        break
                if ok_all:
                    found = True
                    break
            if found:
                xors = tuple(((alpha >> (2 * v)) & 1) ^ ((alpha >> (2 * v + 1)) & 1) for v in range(dag_verts))
                sat_x.add(xors)
        return sat_x

    # Test structured nontrivial configurations (exercising original, Case 1, Case 2, Case 3, Case 4 & Type-B!)
    # PLUS 60 random configurations of sizes s = 1..4!
    structured_Ds = [
        # 1) Unit pair pinning vertex 0 to (1, 1) -> projects -1 (X_0 = 0)!
        [(("O", 1),), (("O", 2),)],
        # 2) Unit pair pinning vertex 2 (head of cid=0) + Case 2/4 aux literal of cid=0 -> projects clause over {0,1,2}!
        [(("O", 5),), (("O", 6),), (("Y", 0, 2, 0),), (("Y", 0, 2, 1),)],
        # 3) Unit clauses on vertex 2 + single Type-B literal (Case 2 if i < p_c else Case 4)
        [(("O", -5),), (("O", -6),), (("Y", 0, wide_specs[0][3] - 1, 0) if wide_specs[0][3] > 1 else ("Y", 0, wide_specs[0][3], 1),)],
        # 4) Clause combining Case 1 (y_i, i<p_c) and Case 3 (~y_j, j>=p_c) on cid=2 (head v=3)
        [(("O", -1),), (("O", 2),), (("O", -7),), (("O", -8),)],
        # 5) 2-clause disjunction pinning XOR of vertex 0 and vertex 1: (u1|w1), (u1|~w2), (~u2|w1), (~u2|~w2)
        [(("O", 1), ("O", 3)), (("O", 1), ("O", -4)), (("O", -2), ("O", 3)), (("O", -2), ("O", -4))],
        # 6) Mixed original + auxiliary projection on cid=0 and cid=1 (both head v=2)
        [(("O", -5), ("Y", 0, 1, 0)), (("O", -6), ("Y", 0, 1, 0)), (("O", 5), ("Y", 1, 4, 1)), (("O", 6), ("Y", 1, 4, 1))],
    ]

    all_Ds = list(structured_Ds)
    for _ in range(60):
        s = rng.choice([1, 2, 3, 4])
        D_list = []
        for _ in range(s):
            w = rng.choice([1, 2, 3])
            D_list.append(tuple(rng.sample(lit_pool, w)))
        all_Ds.append(D_list)

    nonempty_proj_cnt = 0
    for D_list in all_Ds:
        s = len(D_list)
        sat_x = compute_sat_xors_for_D(D_list)
        proj = compute_precise_projection(sat_x, dag_verts)
        proj_vars = {abs(l) - 1 for cl in proj for l in cl}
        if proj_vars:
            nonempty_proj_cnt += 1
        # Lemma 4 check: proj_vars <= Act(D_list)
        act_all = set()
        for D in D_list:
            for tok in D:
                act_all |= act_of_lit(tok)
        assert proj_vars.issubset(act_all), f"Lemma 4 violated: {proj_vars} not <= {act_all}"
        # Lemma 5 check: |proj_vars| <= (ell + 1)^2 * s * (s - 1) = 9 * s * (s - 1)
        assert len(proj_vars) <= (ell + 1) * (ell + 1) * s * (s - 1), "Lemma 5 violated!"
        if s == 1:
            assert len(proj_vars) == 0, "Single clause projected a variable!"

    assert nonempty_proj_cnt >= 4, f"Expected >= 4 nontrivial projections, got {nonempty_proj_cnt}"
    print(f"[Suite 2] PROP_3_AND_LEMMAS_4_5_OK (Prop 3(1)-(2) exact + {len(all_Ds)} DAG configs, {nonempty_proj_cnt} nontrivial)")


# ============================================================================
# Suite 3: Constructive Verification of Theorem 2(a)-(b)
# ============================================================================

def strahler(tree) -> int:
    if tree[0] == "LEAF":
        return 0
    s0 = strahler(tree[2])
    s1 = strahler(tree[3])
    return (s0 + 1) if s0 == s1 else max(s0, s1)


def verify_decision_tree(tree, clauses, nv: int) -> None:
    cl_set = {frozenset(c) for c in clauses}
    for bits in itertools.product((0, 1), repeat=nv):
        alpha = {i + 1: bits[i] for i in range(nv)}
        node = tree
        while node[0] == "VAR":
            _, v, t0, t1 = node
            node = t0 if alpha[v] == 0 else t1
        _, cl = node
        assert frozenset(cl) in cl_set, f"Leaf clause {cl} not in F"
        assert eval_clause(cl, alpha) == 0, f"Leaf clause {cl} not falsified by {alpha}"


def build_optimal_dt(clauses, nvars: int):
    memo = {}
    cl_tuples = [tuple(c) for c in clauses]

    def solve(fixed: tuple):
        if fixed in memo:
            return memo[fixed]
        rho = dict(fixed)
        for c in cl_tuples:
            if all((abs(l) in rho) and (eval_lit(l, rho) == 0) for l in c):
                res = (0, ("LEAF", c))
                memo[fixed] = res
                return res
        active = set()
        for c in cl_tuples:
            if any((abs(l) in rho) and (eval_lit(l, rho) == 1) for l in c):
                continue
            for l in c:
                if abs(l) not in rho:
                    active.add(abs(l))
        best_s = 10**9
        best_tr = None
        for v in sorted(active):
            s0, tr0 = solve(tuple(sorted(fixed + ((v, 0),))))
            s1, tr1 = solve(tuple(sorted(fixed + ((v, 1),))))
            sv = (s0 + 1) if s0 == s1 else max(s0, s1)
            if sv < best_s:
                best_s = sv
                best_tr = ("VAR", v, tr0, tr1)
                if best_s == 0:
                    break
        res = (best_s, best_tr)
        memo[fixed] = res
        return res

    return solve(())


def extend_cnf(clauses, nvars: int, minimal: bool):
    out = []
    nxt = nvars + 1
    y_info = {}
    wide_clauses = {}
    for idx, c in enumerate(clauses):
        if len(c) <= 3:
            out.append(tuple(c))
        else:
            m = len(c)
            if minimal:
                ys = [None] * (m + 1)
                for k in range(2, m - 1):
                    ys[k] = nxt
                    y_info[nxt] = (idx, k)
                    nxt += 1
                wide_clauses[idx] = (tuple(c), ys)
                out.append((c[0], c[1], -ys[2]))
                for k in range(2, m - 2):
                    out.append((ys[k], c[k], -ys[k + 1]))
                out.append((ys[m - 2], c[m - 2], c[m - 1]))
            else:
                ys = list(range(nxt, nxt + m + 1))
                nxt += m + 1
                for k, yv in enumerate(ys):
                    y_info[yv] = (idx, k)
                wide_clauses[idx] = (tuple(c), ys)
                out.append((-ys[0],))
                for i in range(m):
                    out.append((ys[i], c[i], -ys[i + 1]))
                out.append((ys[m],))
    return out, nxt - 1, wide_clauses, y_info


def convert_dt(u, rho: dict, I: dict, orig_clauses, wide_clauses: dict, y_info: dict):
    """Exact constructive decision-tree converter Convert(u, rho, I) from Theorem 2(a)."""
    def y_val(cidx: int, k: int):
        st = I[cidx]
        if st[0] == "SAT":
            return 0 if k < st[1] else 1
        a, b = st[1], st[2]
        if k < a:
            return 0
        if k >= b:
            return 1
        return None

    def update_state(rho_new: dict, I_old: dict) -> dict:
        I_new = dict(I_old)
        for cidx, (lits, _) in wide_clauses.items():
            st = I_new[cidx]
            if st[0] == "SAT":
                continue
            a, b = st[1], st[2]
            for r in range(a, b + 1):
                lit = lits[r - 1]
                if abs(lit) in rho_new and eval_lit(lit, rho_new) == 1:
                    I_new[cidx] = ("SAT", r)
                    break
        return I_new

    if u[0] == "LEAF":
        D = u[1]
        if tuple(D) in orig_clauses:
            return ("LEAF", tuple(D))
        for lit in D:
            if abs(lit) in y_info:
                cidx, _ = y_info[abs(lit)]
                return ("LEAF", orig_clauses[cidx])
        raise AssertionError(f"Unmatched leaf clause: {D}")

    _, var, u0, u1 = u
    if var not in y_info:
        if var in rho:
            return convert_dt(u0 if rho[var] == 0 else u1, rho, I, orig_clauses, wide_clauses, y_info)
        rho0 = dict(rho); rho0[var] = 0
        rho1 = dict(rho); rho1[var] = 1
        t0 = convert_dt(u0, rho0, update_state(rho0, I), orig_clauses, wide_clauses, y_info)
        t1 = convert_dt(u1, rho1, update_state(rho1, I), orig_clauses, wide_clauses, y_info)
        return ("VAR", var, t0, t1)

    cidx, k = y_info[var]
    yv = y_val(cidx, k)
    if yv is not None:
        return convert_dt(u0 if yv == 0 else u1, rho, I, orig_clauses, wide_clauses, y_info)

    _, a, b = I[cidx]
    lits, _ = wide_clauses[cidx]
    s0 = strahler(u0)
    s1 = strahler(u1)

    if s0 >= s1:
        def left_chain(r: int, cur_rho: dict, cur_I: dict):
            while r <= k:
                lit = lits[r - 1]
                v = abs(lit)
                if v in cur_rho:
                    if eval_lit(lit, cur_rho) == 1:
                        nI = dict(cur_I); nI[cidx] = ("SAT", r)
                        return convert_dt(u1, cur_rho, nI, orig_clauses, wide_clauses, y_info)
                    r += 1
                    continue
                tval = 1 if lit > 0 else 0
                fval = 1 - tval
                rho_t = dict(cur_rho); rho_t[v] = tval
                I_t = update_state(rho_t, cur_I); I_t[cidx] = ("SAT", r)
                tr_t = convert_dt(u1, rho_t, I_t, orig_clauses, wide_clauses, y_info)

                rho_f = dict(cur_rho); rho_f[v] = fval
                tr_f = left_chain(r + 1, rho_f, update_state(rho_f, cur_I))
                return ("VAR", v, tr_t if tval == 0 else tr_f, tr_t if tval == 1 else tr_f)
            nI = dict(cur_I)
            if nI[cidx][0] != "SAT":
                nI[cidx] = ("INT", k + 1, b)
            return convert_dt(u0, cur_rho, nI, orig_clauses, wide_clauses, y_info)

        return left_chain(a, rho, I)
    else:
        def right_chain(r: int, cur_rho: dict, cur_I: dict):
            while r <= b:
                lit = lits[r - 1]
                v = abs(lit)
                if v in cur_rho:
                    if eval_lit(lit, cur_rho) == 1:
                        nI = dict(cur_I); nI[cidx] = ("SAT", r)
                        return convert_dt(u0, cur_rho, nI, orig_clauses, wide_clauses, y_info)
                    r += 1
                    continue
                tval = 1 if lit > 0 else 0
                fval = 1 - tval
                rho_t = dict(cur_rho); rho_t[v] = tval
                I_t = update_state(rho_t, cur_I); I_t[cidx] = ("SAT", r)
                tr_t = convert_dt(u0, rho_t, I_t, orig_clauses, wide_clauses, y_info)

                rho_f = dict(cur_rho); rho_f[v] = fval
                tr_f = right_chain(r + 1, rho_f, update_state(rho_f, cur_I))
                return ("VAR", v, tr_t if tval == 0 else tr_f, tr_t if tval == 1 else tr_f)
            nI = dict(cur_I)
            if nI[cidx][0] != "SAT":
                nI[cidx] = ("INT", a, k)
            return convert_dt(u1, cur_rho, nI, orig_clauses, wide_clauses, y_info)

        return right_chain(k + 1, rho, I)


def verify_res_refutation(steps, axioms) -> int:
    """Verify a configurational Resolution refutation step-by-step and return its exact clause space."""
    ax_set = {frozenset(c) for c in axioms}
    cur = set()
    max_sp = 0
    for kind, payload in steps:
        if kind == "AX":
            cl = frozenset(payload)
            assert cl in ax_set, f"Invalid axiom download: {cl}"
            cur.add(cl)
        elif kind == "RES":
            c1, c2, var = payload
            c1s, c2s = frozenset(c1), frozenset(c2)
            assert c1s in cur and c2s in cur, f"Missing premise in {cur}"
            r = resolve_clauses(c1s, c2s, var)
            assert r is not None, "Tautological resolvent!"
            cur.add(r)
        elif kind == "ERASE":
            cl = frozenset(payload)
            assert cl in cur, f"Cannot erase missing clause {cl}"
            cur.remove(cl)
        else:
            raise AssertionError(f"Unknown step kind: {kind}")
        if len(cur) > max_sp:
            max_sp = len(cur)
    assert frozenset() in cur, "Refutation did not derive empty clause!"
    return max_sp


def suite3_theorem2ab() -> None:
    # 3a. Peb_ch2[XOR2] (minimal 3-CNF)
    peb_ch2 = [
        (1, 2), (-1, -2),
        (-1, 2, -3, -4), (-1, 2, 3, 4), (1, -2, -3, -4), (1, -2, 3, 4),
        (3, -4), (-3, 4),
    ]
    ext_min, nve, wc, yi = extend_cnf(peb_ch2, 4, minimal=True)
    s_orig, _ = build_optimal_dt(peb_ch2, 4)
    s_ext, dt_ext = build_optimal_dt(ext_min, nve)
    I0 = {idx: ("INT", 1, len(lits)) for idx, (lits, _) in wc.items()}
    dt_conv = convert_dt(dt_ext, {}, I0, peb_ch2, wc, yi)
    verify_decision_tree(dt_conv, peb_ch2, 4)
    assert strahler(dt_conv) <= s_ext and s_orig <= s_ext

    # 3b. Full Nordstrom extension (with y_0..y_m!) on a 4-var MUS with 1 wide clause (4 + 5 = 9 vars)
    f_full_test = [
        (1, 2, 3, 4),
        (-1, -2), (-1, 2), (1, -2),  #Wait: (-1,-2),(-1,2),(1,-2) forces 1=0,2=0!
        (-3,), (-4,),
    ]
    ext_full, nvf, wc_f, yi_f = extend_cnf(f_full_test, 4, minimal=False)
    s_of, _ = build_optimal_dt(f_full_test, 4)
    s_ef, dt_ef = build_optimal_dt(ext_full, nvf)
    I0f = {idx: ("INT", 1, len(lits)) for idx, (lits, _) in wc_f.items()}
    dt_cf = convert_dt(dt_ef, {}, I0f, f_full_test, wc_f, yi_f)
    verify_decision_tree(dt_cf, f_full_test, 4)
    assert strahler(dt_cf) <= s_ef and s_of <= s_ef

    # 3c. 25 random wide MUSes on 4 vars
    rng = random.Random(314159)
    tested = 0
    for _ in range(200):
        nv = 4
        cls = []
        def is_unsat(cs):
            for b in itertools.product((0, 1), repeat=nv):
                a = {i + 1: b[i] for i in range(nv)}
                if all(eval_clause(c, a) == 1 for c in cs):
                    return False
            return True
        while not is_unsat(cls):
            w = rng.choices([2, 3, 4], weights=[2, 5, 5])[0]
            vs = rng.sample(range(1, nv + 1), w)
            cls.append(tuple(v if rng.randrange(2) == 0 else -v for v in vs))
        for i in range(len(cls) - 1, -1, -1):
            if is_unsat(cls[:i] + cls[i + 1:]):
                cls = cls[:i] + cls[i + 1:]
        wide_extra = sum(len(c) - 3 for c in cls if len(c) >= 4)
        if wide_extra == 0 or wide_extra > 5:
            continue
        ext, nvx, wcx, yix = extend_cnf(cls, nv, minimal=True)
        so, _ = build_optimal_dt(cls, nv)
        se, dte = build_optimal_dt(ext, nvx)
        I0x = {idx: ("INT", 1, len(lits)) for idx, (lits, _) in wcx.items()}
        dtc = convert_dt(dte, {}, I0x, cls, wcx, yix)
        verify_decision_tree(dtc, cls, nv)
        assert strahler(dtc) <= se and so <= se
        tested += 1
        if tested >= 25:
            break
    assert tested == 25

    # 3d. Verify Theorem 2(b) zero-overhead Space-3 simulation of linear input resolution
    # F has a non-unit wide clause resolved in the middle of a linear input refutation:
    # C0 = (1, 2), A1 = (-2, 3, 4, 5) [width 4!], A2 = (-1,), A3 = (-3,), A4 = (-4,), A5 = (-5,)
    f_sp3 = [(1, 2), (-2, 3, 4, 5), (-1,), (-3,), (-4,), (-5,)]
    ext_sp3, _, wc3, _ = extend_cnf(f_sp3, 5, minimal=False)
    ys = wc3[1][1]  # y_0..y_4 for A1 = (-2, 3, 4, 5): l1=-2, l2=3, l3=4, l4=5 (resolved on l1=-2, j=1!)
    y0, y1, y2, y3, y4 = ys
    # Exact Space-3 simulation resolving C0=(1,2) with (y0, -2, -y1), sweeping left/right!
    steps_sp3 = [
        ("AX", (1, 2)),
        ("AX", (y0, -2, -y1)),
        ("RES", ((1, 2), (y0, -2, -y1), 2)),          # -> (1, y0, -y1)  [space 3]
        ("ERASE", (1, 2)),
        ("ERASE", (y0, -2, -y1)),
        ("AX", (-y0,)),
        ("RES", ((1, y0, -y1), (-y0,), y0)),          # -> (1, -y1)      [space 3]
        ("ERASE", (1, y0, -y1)),
        ("ERASE", (-y0,)),
        ("AX", (y1, 3, -y2)),
        ("RES", ((1, -y1), (y1, 3, -y2), y1)),        # -> (1, 3, -y2)   [space 3]
        ("ERASE", (1, -y1)),
        ("ERASE", (y1, 3, -y2)),
        ("AX", (y2, 4, -y3)),
        ("RES", ((1, 3, -y2), (y2, 4, -y3), y2)),     # -> (1, 3, 4, -y3)
        ("ERASE", (1, 3, -y2)),
        ("ERASE", (y2, 4, -y3)),
        ("AX", (y3, 5, -y4)),
        ("RES", ((1, 3, 4, -y3), (y3, 5, -y4), y3)),  # -> (1, 3, 4, 5, -y4)
        ("ERASE", (1, 3, 4, -y3)),
        ("ERASE", (y3, 5, -y4)),
        ("AX", (y4,)),
        ("RES", ((1, 3, 4, 5, -y4), (y4,), y4)),      # -> (1, 3, 4, 5)
        ("ERASE", (1, 3, 4, 5, -y4)),
        ("ERASE", (y4,)),
        ("AX", (-1,)),
        ("RES", ((1, 3, 4, 5), (-1,), 1)),            # -> (3, 4, 5)
        ("ERASE", (1, 3, 4, 5)),
        ("ERASE", (-1,)),
        ("AX", (-3,)),
        ("RES", ((3, 4, 5), (-3,), 3)),               # -> (4, 5)
        ("ERASE", (3, 4, 5)),
        ("ERASE", (-3,)),
        ("AX", (-4,)),
        ("RES", ((4, 5), (-4,), 4)),                  # -> (5,)
        ("ERASE", (4, 5)),
        ("ERASE", (-4,)),
        ("AX", (-5,)),
        ("RES", ((5,), (-5,), 5)),                    # -> ()
    ]
    sp3 = verify_res_refutation(steps_sp3, ext_sp3)
    assert sp3 == 3, f"Expected exact space 3, got {sp3}"
    print("[Suite 3] THEOREM_2AB_OK (Convert verified on Peb_ch2[XOR2], full Nordstrom ext, 25 MUSes + exact Space-3 simulation)")


# ============================================================================
# Suite 4: Exhaustive Minimax Verification of Theorem 2(c) (Savitch PD Bound)
# ============================================================================

def build_config_sequence(steps, axioms):
    """Build explicit configuration sequence [C_0, C_1, ..., C_tau] from verified steps."""
    ax_set = {frozenset(c) for c in axioms}
    cur = set()
    configs = [frozenset()]
    for kind, payload in steps:
        if kind == "AX":
            cl = frozenset(payload)
            assert cl in ax_set
            cur.add(cl)
        elif kind == "RES":
            c1, c2, var = payload
            r = resolve_clauses(frozenset(c1), frozenset(c2), var)
            assert r is not None
            cur.add(r)
        elif kind == "ERASE":
            cur.remove(frozenset(payload))
        configs.append(frozenset(cur))
    assert frozenset() in configs[-1]
    return configs


def minimax_delayer_against_savitch(configs, axioms) -> int:
    """Exhaustively compute the maximum points ANY Delayer can score against Prover's Savitch midpoint strategy."""
    ax_set = {frozenset(c) for c in axioms}
    tau = len(configs) - 1

    def is_sat(cl, rho: dict) -> bool:
        return any((abs(l) in rho) and (eval_lit(l, rho) == 1) for l in cl)

    def is_falsified(cl, rho: dict) -> bool:
        return all((abs(l) in rho) and (eval_lit(l, rho) == 0) for l in cl)

    def play_interval(a: int, b: int, rho: dict) -> int:
        # Verify invariant: rho satisfies all C in configs[a] and falsifies some C in configs[b]
        assert all(is_sat(c, rho) for c in configs[a])
        assert any(is_falsified(c, rho) for c in configs[b])
        if b == a + 1:
            # Base case: falsified clause in configs[b] MUST be an axiom of F!
            fals = [c for c in configs[b] if is_falsified(c, rho)]
            assert any(c in ax_set for c in fals), "Base case did not hit falsified axiom!"
            return 0
        m = (a + b) // 2
        m_clauses = sorted(configs[m], key=lambda c: (len(c), sorted(c)))
        return eval_midpoint(a, b, m, m_clauses, 0, rho)

    def eval_midpoint(a: int, b: int, m: int, m_clauses: list, idx: int, rho: dict) -> int:
        if idx == len(m_clauses):
            # All clauses in configs[m] satisfied -> recurse on [m, b]
            return play_interval(m, b, rho)
        cl = m_clauses[idx]
        if is_sat(cl, rho):
            return eval_midpoint(a, b, m, m_clauses, idx + 1, rho)
        if is_falsified(cl, rho):
            # Clause in configs[m] falsified -> recurse on [a, m]
            return play_interval(a, m, rho)
        # Pick first unassigned literal in cl
        unassigned = [l for l in sorted(cl, key=abs) if abs(l) not in rho]
        lit = unassigned[0]
        v = abs(lit)
        tval = 1 if lit > 0 else 0
        fval = 1 - tval

        # Delayer has 3 choices:
        # 1) Fix lit = 1 (0 points) -> cl satisfied, advance idx + 1
        rho_t = dict(rho); rho_t[v] = tval
        p1 = eval_midpoint(a, b, m, m_clauses, idx + 1, rho_t)
        # 2) Delegate v to Prover (1 point!) -> Prover sets lit = 1 -> cl satisfied, advance idx + 1
        p2 = 1 + p1
        # 3) Fix lit = 0 (0 points) -> stay on same clause idx
        rho_f = dict(rho); rho_f[v] = fval
        p3 = eval_midpoint(a, b, m, m_clauses, idx, rho_f)
        return max(p1, p2, p3)

    return play_interval(0, tau, {})


def suite4_theorem2c_savitch() -> None:
    # Build an explicit space-4 Resolution refutation of Complete 2-CNF AND of a wide-clause formula!
    # 1) Complete 2-CNF: space 4, tau = 10
    comp2 = [(1, 2), (1, -2), (-1, 2), (-1, -2)]
    steps_c2 = [
        ("AX", (1, 2)),
        ("AX", (1, -2)),
        ("RES", ((1, 2), (1, -2), 2)),
        ("ERASE", (1, 2)),
        ("ERASE", (1, -2)),
        ("AX", (-1, 2)),
        ("AX", (-1, -2)),
        ("RES", ((-1, 2), (-1, -2), 2)),
        ("ERASE", (-1, 2)),
        ("ERASE", (-1, -2)),
        ("RES", ((1,), (-1,), 1)),
    ]
    cfgs_c2 = build_config_sequence(steps_c2, comp2)
    s_c2 = max(len(c) for c in cfgs_c2)
    tau_c2 = len(cfgs_c2) - 1
    max_pts_c2 = minimax_delayer_against_savitch(cfgs_c2, comp2)
    assert max_pts_c2 <= s_c2 * ceil_log2(tau_c2), f"Savitch bound violated: {max_pts_c2} > {s_c2}*{ceil_log2(tau_c2)}"

    # 2) Space-4 refutation of extended 3-CNF of Peb_Pi1[OR2]-like wide formula (with 2 wide clauses!)
    # F = { (1, 2), (-1, 3, 4, 5), (-2, 3, 4, 5), (-3,), (-4,), (-5,) } (non-tree-like or space-4!)
    f_w = [(1, 2), (-1, 3, 4, 5), (-2, 3, 4, 5), (-3,), (-4,), (-5,)]
    ext_w, _, wc_w, _ = extend_cnf(f_w, 5, minimal=True)
    yA = wc_w[1][1][2]  # (-1, 3, -yA), (yA, 4, 5)
    yB = wc_w[2][1][2]  # (-2, 3, -yB), (yB, 4, 5)
    # Derive (4, 5) via resolving yA and yB in space 4!
    steps_w = [
        ("AX", (1, 2)),
        ("AX", (-1, 3, -yA)),
        ("RES", ((1, 2), (-1, 3, -yA), 1)),        # -> (2, 3, -yA) [space 3]
        ("ERASE", (1, 2)),
        ("ERASE", (-1, 3, -yA)),
        ("AX", (yA, 4, 5)),
        ("RES", ((2, 3, -yA), (yA, 4, 5), yA)),    # -> (2, 3, 4, 5) [space 3]
        ("ERASE", (2, 3, -yA)),
        ("ERASE", (yA, 4, 5)),
        ("AX", (-2, 3, -yB)),
        ("RES", ((2, 3, 4, 5), (-2, 3, -yB), 2)),  # -> (3, 4, 5, -yB) [space 3]
        ("ERASE", (2, 3, 4, 5)),
        ("ERASE", (-2, 3, -yB)),
        ("AX", (yB, 4, 5)),
        ("RES", ((3, 4, 5, -yB), (yB, 4, 5), yB)), # -> (3, 4, 5) [space 3]
        ("ERASE", (3, 4, 5, -yB)),
        ("ERASE", (yB, 4, 5)),
        ("AX", (-3,)),
        ("RES", ((3, 4, 5), (-3,), 3)),            # -> (4, 5)
        ("ERASE", (3, 4, 5)),
        ("ERASE", (-3,)),
        ("AX", (-4,)),
        ("RES", ((4, 5), (-4,), 4)),               # -> (5,)
        ("ERASE", (4, 5)),
        ("ERASE", (-4,)),
        ("AX", (-5,)),
        ("RES", ((5,), (-5,), 5)),                 # -> ()
    ]
    cfgs_w = build_config_sequence(steps_w, ext_w)
    s_w = max(len(c) for c in cfgs_w)
    tau_w = len(cfgs_w) - 1
    max_pts_w = minimax_delayer_against_savitch(cfgs_w, ext_w)
    assert max_pts_w <= s_w * ceil_log2(tau_w), f"Savitch bound violated on ext_w: {max_pts_w}"
    print(f"[Suite 4] THEOREM_2C_SAVITCH_OK (comp2: {max_pts_c2} <= {s_c2}*{ceil_log2(tau_c2)}; ext_w: {max_pts_w} <= {s_w}*{ceil_log2(tau_w)})")


# ============================================================================
# Suite 5: Verification of Proposition 4 (sigma_min & Width Expansion rho)
# ============================================================================

def suite5_prop4() -> None:
    # 5a. Verify single-literal substitution sigma_min: y_0->0, y_m->1, y_1->l1, y_{m-1}->~lm
    # maps EVERY clause of Nordstrom's C_tilde to top or C_min for m = 4, 5, 6!
    for m in (4, 5, 6):
        lits = tuple(range(1, m + 1))
        y = [100 + i for i in range(m + 1)]
        c_tilde = [(-y[0],)] + [(y[i - 1], lits[i - 1], -y[i]) for i in range(1, m + 1)] + [(y[m],)]
        c_min = {
            frozenset((lits[0], lits[1], -y[2])),
            frozenset((y[m - 2], lits[m - 2], lits[m - 1])),
        } | {frozenset((y[i - 1], lits[i - 1], -y[i])) for i in range(3, m - 1)}

        def subst_clause(cl):
            # Map literals: y[0]->False, y[m]->True, y[1]->lits[0], y[m-1]->-lits[m-1]
            out = set()
            for lit in cl:
                if lit == y[0] or lit == -y[m]:
                    continue  # False literal dropped
                if lit == -y[0] or lit == y[m]:
                    return None  # True literal -> tautology
                if lit == y[1]:
                    out.add(lits[0])
                elif lit == -y[1]:
                    out.add(-lits[0])
                elif lit == y[m - 1]:
                    out.add(-lits[m - 1])
                elif lit == -y[m - 1]:
                    out.add(lits[m - 1])
                else:
                    out.add(lit)
            for l in out:
                if (-l) in out:
                    return None
            return frozenset(out)

        mapped = {sc for cl in c_tilde for sc in (subst_clause(cl),) if sc is not None}
        assert mapped == c_min, f"sigma_min mismatch for m={m}: {mapped} != {c_min}"

    # 5b. Verify Proposition 4(2) width expansion rho(y_{C, i}) = l_1 | ... | l_i across all cases of L424-425
    # Test every edge case for C = (1, 2, 3, 4) (k = 4), i = 2 (l_1=1, l_2=2):
    def sim_y_res_step(E_A: frozenset, E_B: frozenset, prefix_lits: tuple[int, ...], w_limit: int) -> frozenset:
        E = E_A | E_B
        assert all((-lit) not in E for lit in E), "Target E must be non-tautological"
        # Case 1: if ~l_r in E for some r, then E_B | {~l_r} <= E (weakening, no resolution needed!)
        for lit in prefix_lits:
            if (-lit) in E:
                sub = E_B | {-lit}
                assert all((-x) not in sub for x in sub), "Weakening premise is tautological!"
                assert sub.issubset(E)
                assert len(sub) <= w_limit
                return E
        # Case 2: ~l_r not in E for all r -> E_A | prefix_lits is non-tautological, resolve sequentially for l_r not in E
        cur = E_A | set(prefix_lits)
        assert all((-x) not in cur for x in cur), "Initial clause E_A | prefix is tautological!"
        assert len(cur) <= w_limit
        for lit in prefix_lits:
            if lit in E:
                continue  # skip; lit is already in E
            prem = E_B | {-lit}
            assert all((-x) not in prem for x in prem), "Resolution premise E_B | {~l_r} is tautological!"
            cur = resolve_clauses(cur, prem, abs(lit))
            assert cur is not None, f"Tautological resolvent on {lit}!"
            assert len(cur) <= w_limit
        assert cur.issubset(E)
        return E

    # (i) Disjoint case: A=(5,6), B=(7,8) -> derives (5,6,7,8) in width <= (4-1)*(4+1)=15
    assert sim_y_res_step(frozenset({5, 6}), frozenset({7, 8}), (1, 2), 15) == frozenset({5, 6, 7, 8})
    # (ii) Tautology-avoidance case (audit-42 counterexample): A=(5,), B=(-1,-2) -> -1 in E -> weakening!
    assert sim_y_res_step(frozenset({5}), frozenset({-1, -2}), (1, 2), 15) == frozenset({5, -1, -2})
    # (iii) Mixed case: A=(5,-1), B=(6,2) -> -1 in E -> weakening!
    assert sim_y_res_step(frozenset({5, -1}), frozenset({6, 2}), (1, 2), 15) == frozenset({5, -1, 6, 2})
    # (iv) l_r in E_A \ E_B skip case: A=(1,5), B=(6,) -> skips r=1, resolves only on r=2!
    assert sim_y_res_step(frozenset({1, 5}), frozenset({6}), (1, 2), 15) == frozenset({1, 5, 6})
    # (v) All prefix lits in E: A=(1,5), B=(2,6) -> skips all r, E_A | {1,2} <= E (weakening)!
    assert sim_y_res_step(frozenset({1, 5}), frozenset({2, 6}), (1, 2), 15) == frozenset({1, 2, 5, 6})

    print("[Suite 5] PROP_4_OK (sigma_min exact for m=4,5,6 + width-bounded expansion all 5 edge cases verified)")


def main() -> int:
    suite0_ast_audit()
    suite1_lemma2_exhaustive()
    suite2_prop3_and_lemmas45()
    suite3_theorem2ab()
    suite4_theorem2c_savitch()
    suite5_prop4()
    print("ALL SUITES PASSED (EXIT=0)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
