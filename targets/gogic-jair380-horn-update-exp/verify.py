from __future__ import annotations

import ast
import itertools
from pathlib import Path

# ---------------------------------------------------------------------------
# Suite 0: AST Self-Audit (pure integer arithmetic, strict import allowlist)
# ---------------------------------------------------------------------------

ALLOWED_IMPORTS = {"__future__", "ast", "itertools", "pathlib"}
BANNED_NAMES = {
    "float",
    "complex",
    "Decimal",
    "Fraction",
    "pow",
    "round",
    "divmod",
    "eval",
    "exec",
    "compile",
    "__import__",
    "math",
    "cmath",
    "decimal",
    "fractions",
}
BANNED_BINOPS = (ast.Div, ast.FloorDiv, ast.Pow, ast.Mod)


def run_ast_self_audit() -> tuple[list[str], int]:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(__file__))
    imports: set[str] = set()
    violations: list[str] = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                top = alias.name.split(".")[0]
                imports.add(top)
                if top not in ALLOWED_IMPORTS:
                    violations.append(f"L{node.lineno}:import:{top}")
        elif isinstance(node, ast.ImportFrom):
            top = (node.module or "").split(".")[0]
            imports.add(top)
            if top not in ALLOWED_IMPORTS:
                violations.append(f"L{node.lineno}:from:{top}")
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float" or tname == "complex":
                violations.append(f"L{node.lineno}:const:{tname}")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, BANNED_BINOPS):
            violations.append(f"L{node.lineno}:binop:{type(node.op).__name__}")
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, BANNED_BINOPS):
            violations.append(f"L{node.lineno}:augop:{type(node.op).__name__}")
        elif isinstance(node, ast.Name) and node.id in BANNED_NAMES:
            violations.append(f"L{node.lineno}:name:{node.id}")
        elif isinstance(node, ast.Attribute) and node.attr in BANNED_NAMES:
            violations.append(f"L{node.lineno}:attr:{node.attr}")

    assert not violations, f"AST self-audit failed: {violations}"
    return sorted(imports), len(violations)


# ---------------------------------------------------------------------------
# Bitmask Propositional Horn Engine (pure exact integer operations)
# ---------------------------------------------------------------------------
# A Horn clause is (body_mask, head_idx) where:
# - body_mask is an int bitmask of negative literals (variables in the body)
# - head_idx is either an int variable index >= 0 (definite Horn) or -1 (negative clause)


def clause_satisfied(clause: tuple[int, int], assignment: int) -> bool:
    body_mask, head_idx = clause
    if (assignment & body_mask) != body_mask:
        return True
    if head_idx < 0:
        return False
    return ((assignment >> head_idx) & 1) == 1


def cnf_models(clauses: list[tuple[int, int]], num_vars: int) -> set[int]:
    models: set[int] = set()
    limit = 1 << num_vars
    for a in range(limit):
        ok = True
        for cl in clauses:
            if not clause_satisfied(cl, a):
                ok = False
                break
        if ok:
            models.add(a)
    return models


def is_horn_model_set(models: set[int]) -> bool:
    mlist = list(models)
    for i in range(len(mlist)):
        mi = mlist[i]
        for j in range(i, len(mlist)):
            if (mi & mlist[j]) not in models:
                return False
    return True


def horn_envelope_models(models: set[int]) -> set[int]:
    """Exact coordinatewise-AND closure cl_and(models) = mu(Env(Psi))."""
    closed = set(models)
    frontier = list(models)
    while frontier:
        next_frontier: list[int] = []
        current = list(closed)
        for x in frontier:
            for y in current:
                z = x & y
                if z not in closed:
                    closed.add(z)
                    next_frontier.append(z)
        frontier = next_frontier
    assert is_horn_model_set(closed)
    return closed


# ---------------------------------------------------------------------------
# Exact Model-Based Update / Revision Operators (Gogic-Papadimitriou-Sideri §2)
# ---------------------------------------------------------------------------


def subset_min_diffs(target_models: set[int], m: int) -> set[int]:
    """Return min_subseteq(target_models, m) under symmetric difference (exact, general)."""
    if m in target_models:
        return {m}
    # Bucket diffs by popcount (0..max_bits): a strict subset always has strictly smaller popcount.
    by_weight: dict[int, list[tuple[int, int]]] = {}
    for t in target_models:
        d = m ^ t
        w = d.bit_count()
        if w in by_weight:
            by_weight[w].append((t, d))
        else:
            by_weight[w] = [(t, d)]
    min_diffs: list[int] = []
    best: set[int] = set()
    for w in sorted(by_weight):
        for t, d in by_weight[w]:
            dominated = False
            for d2 in min_diffs:
                if (d2 & d) == d2:
                    dominated = True
                    break
            if not dominated:
                min_diffs.append(d)
                best.add(t)
    return best


def hamming_min_diffs(target_models: set[int], m: int) -> set[int]:
    """Return argmin_{t in target_models} d_H(m, t) (exact, general)."""
    if m in target_models:
        return {m}
    best_dist: int | None = None
    best: set[int] = set()
    for t in target_models:
        dist = (m ^ t).bit_count()
        if best_dist is None or dist < best_dist:
            best_dist = dist
            best = {t}
        elif dist == best_dist:
            best.add(t)
    return best


def update_winslett(gamma_models: set[int], phi_models: set[int]) -> set[int]:
    """Winslett (1988, 1990): union over m in mu(Gamma) of subset-minimal models of phi."""
    if not gamma_models or not phi_models:
        return set()
    res: set[int] = set()
    for m in gamma_models:
        res.update(subset_min_diffs(phi_models, m))
    return res


def update_borgida(gamma_models: set[int], phi_models: set[int]) -> set[int]:
    """Borgida (1985): Gamma & phi if consistent; else Winslett."""
    inter = gamma_models & phi_models
    if inter:
        return inter
    return update_winslett(gamma_models, phi_models)


def update_forbus(gamma_models: set[int], phi_models: set[int]) -> set[int]:
    """Forbus (1989) per §2 p. 27: Gamma & phi if consistent; else per-model min Hamming."""
    inter = gamma_models & phi_models
    if inter:
        return inter
    if not gamma_models or not phi_models:
        return set()
    res: set[int] = set()
    for m in gamma_models:
        res.update(hamming_min_diffs(phi_models, m))
    return res


def update_forbus_unconditional(gamma_models: set[int], phi_models: set[int]) -> set[int]:
    """Forbus per-model min Hamming without consistency shortcut (agrees on UNSAT)."""
    if not gamma_models or not phi_models:
        return set()
    res: set[int] = set()
    for m in gamma_models:
        res.update(hamming_min_diffs(phi_models, m))
    return res


def update_dalal(gamma_models: set[int], phi_models: set[int]) -> set[int]:
    """Dalal (1988): models of phi achieving global minimum Hamming distance to mu(Gamma)."""
    if not gamma_models or not phi_models:
        return set()
    inter = gamma_models & phi_models
    if inter:
        return inter
    min_d: int | None = None
    for m in gamma_models:
        for t in phi_models:
            d = (m ^ t).bit_count()
            if min_d is None or d < min_d:
                min_d = d
    assert min_d is not None
    res: set[int] = set()
    for t in phi_models:
        for m in gamma_models:
            if (m ^ t).bit_count() == min_d:
                res.add(t)
                break
    return res


def update_satoh(gamma_models: set[int], phi_models: set[int]) -> set[int]:
    """Satoh (1988): models of phi achieving globally subset-minimal symmetric difference."""
    if not gamma_models or not phi_models:
        return set()
    inter = gamma_models & phi_models
    if inter:
        return inter
    all_diffs: set[int] = set()
    for m in gamma_models:
        for t in phi_models:
            all_diffs.add(m ^ t)
    by_weight: dict[int, list[int]] = {}
    for d in all_diffs:
        w = d.bit_count()
        if w in by_weight:
            by_weight[w].append(d)
        else:
            by_weight[w] = [d]
    min_diffs: set[int] = set()
    for w in sorted(by_weight):
        for d in by_weight[w]:
            dominated = False
            for d2 in min_diffs:
                if (d2 & d) == d2:
                    dominated = True
                    break
            if not dominated:
                min_diffs.add(d)
    res: set[int] = set()
    for t in phi_models:
        for m in gamma_models:
            if (m ^ t) in min_diffs:
                res.add(t)
                break
    return res


# ---------------------------------------------------------------------------
# Counterexample Family Constructions Gamma_m and Gamma'_m
# ---------------------------------------------------------------------------
# Variable indexing for V_m (num_vars = 3m + 3):
#   0: x1
#   1: z
#   2: w
#   3 .. 3+m-1:        u_0 .. u_{m-1}
#   3+m .. 3+2m-1:     v_0 .. v_{m-1}
#   3+2m .. 3+3m-1:    t_0 .. t_{m-1}
# For V'_m (num_vars = 3m + 4):
#   3+3m: x3


def build_gamma_m(m: int) -> tuple[int, list[tuple[int, int]]]:
    num_vars = 3 * m + 3
    idx_x1 = 0
    idx_z = 1
    idx_w = 2
    clauses: list[tuple[int, int]] = []
    # (not x1 or not z)
    clauses.append(((1 << idx_x1) | (1 << idx_z), -1))
    # (x1 -> w)
    clauses.append((1 << idx_x1, idx_w))
    t_all_mask = 0
    for i in range(m):
        idx_u = 3 + i
        idx_v = 3 + m + i
        idx_t = 3 + 2 * m + i
        # (z & u_i -> t_i) and (z & v_i -> t_i)
        clauses.append(((1 << idx_z) | (1 << idx_u), idx_t))
        clauses.append(((1 << idx_z) | (1 << idx_v), idx_t))
        t_all_mask |= 1 << idx_t
    # (z & t_1 & ... & t_m -> w)
    clauses.append(((1 << idx_z) | t_all_mask, idx_w))
    assert len(clauses) == 2 * m + 3
    return num_vars, clauses


def build_gamma_prime_m(m: int) -> tuple[int, list[tuple[int, int]]]:
    num_vars, clauses = build_gamma_m(m)
    idx_x3 = num_vars
    clauses_p = list(clauses) + [(1 << idx_x3, -1)]  # (not x3)
    assert len(clauses_p) == 2 * m + 4
    return num_vars + 1, clauses_p


def build_h1_clauses(m: int) -> list[tuple[int, int]]:
    """H_1^(m) on Y_m (using V_m indices 2 .. 3m+2, ignoring x1=0, z=1)."""
    idx_w = 2
    clauses: list[tuple[int, int]] = []
    t_all_mask = 0
    for i in range(m):
        idx_u = 3 + i
        idx_v = 3 + m + i
        idx_t = 3 + 2 * m + i
        clauses.append((1 << idx_u, idx_t))
        clauses.append((1 << idx_v, idx_t))
        t_all_mask |= 1 << idx_t
    clauses.append((t_all_mask, idx_w))
    return clauses


def all_valid_horn_clauses_falsified_by(
    env_models: set[int], alpha: int, num_vars: int
) -> list[tuple[int, int]]:
    """
    Exhaustively enumerate ALL Horn clauses C over num_vars variables such that:
    (1) alpha falsifies C, and
    (2) every model in env_models satisfies C.
    Because alpha falsifies C, Body(C) must be a subset of {v : alpha[v] == 1},
    and Head(C) must be either -1 or some v with alpha[v] == 0.
    """
    ones = [v for v in range(num_vars) if ((alpha >> v) & 1) == 1]
    zeros = [v for v in range(num_vars) if ((alpha >> v) & 1) == 0]
    candidate_heads = [-1] + zeros
    valid: list[tuple[int, int]] = []
    # Iterate over all subsets of `ones`
    num_ones = len(ones)
    for sub in range(1 << num_ones):
        body = 0
        for bit_pos in range(num_ones):
            if (sub >> bit_pos) & 1:
                body |= 1 << ones[bit_pos]
        for head in candidate_heads:
            cl = (body, head)
            ok = True
            for mod in env_models:
                if not clause_satisfied(cl, mod):
                    ok = False
                    break
            if ok:
                valid.append(cl)
    return valid


# ---------------------------------------------------------------------------
# Suite 1: Exact Brute-Force Semantic Verification of Theorems 1-4 (m = 1, 2, 3)
# ---------------------------------------------------------------------------


def run_suite1_theorems_1_to_4() -> dict[str, int]:
    stats = {
        "thm1_winslett_clauses_checked": 0,
        "thm2_dalal_satoh_clauses_checked": 0,
        "thm3_bfw_clauses_checked": 0,
        "thm4_or_clauses_checked": 0,
    }

    for m in (1, 2, 3):
        num_vars, gamma_clauses = build_gamma_m(m)
        gamma_models = cnf_models(gamma_clauses, num_vars)
        assert is_horn_model_set(gamma_models)
        y_mask = ((1 << num_vars) - 1) ^ ((1 << 0) | (1 << 1))
        idx_w = 2

        # Compute exact M_0 = cl_and(mu_Y(H1^(m)) U mu_Y(w)) using shifted Y_m bits
        h1_clauses = build_h1_clauses(m)
        h1_y_models: set[int] = set()
        w_y_models: set[int] = set()
        for y_shift in range(1 << (num_vars - 2)):
            ym = y_shift << 2
            if ((ym >> idx_w) & 1) == 1:
                w_y_models.add(ym)
            ok = True
            for cl in h1_clauses:
                if not clause_satisfied(cl, ym):
                    ok = False
                    break
            if ok:
                h1_y_models.add(ym)
        m0_models = horn_envelope_models(h1_y_models | w_y_models)

        # Verify Gamma_m four-slice decomposition
        slice_00 = {a & y_mask for a in gamma_models if (a & 3) == 0}
        slice_10 = {a & y_mask for a in gamma_models if (a & 3) == 1}
        slice_01 = {a & y_mask for a in gamma_models if (a & 3) == 2}
        slice_11 = {a & y_mask for a in gamma_models if (a & 3) == 3}
        assert len(slice_00) == (1 << (num_vars - 2))
        assert slice_10 == w_y_models
        assert slice_01 == h1_y_models
        assert not slice_11

        # All 2^m choice vectors c in prod_{i=0}^{m-1} {u_i, v_i}
        choices: list[int] = []
        for bits in range(1 << m):
            cmask = 0
            for i in range(m):
                if (bits >> i) & 1:
                    cmask |= 1 << (3 + m + i)  # v_i
                else:
                    cmask |= 1 << (3 + i)  # u_i
            choices.append(cmask)
        assert len(choices) == (1 << m)

        # ---- Theorem 1: Winslett with single definite Horn clause phi_W = (not x1 or z) ----
        phi_w_models = cnf_models([(1 << 0, 1)], num_vars)
        assert gamma_models & phi_w_models, "Gamma_m & phi_W must be satisfiable"
        upd_w = update_winslett(gamma_models, phi_w_models)
        env_w = horn_envelope_models(upd_w)
        # Check exact (0,1) slice = M_0
        env_w_01 = {a & y_mask for a in env_w if (a & 3) == 2}
        assert env_w_01 == m0_models
        for cmask in choices:
            alpha = (1 << 1) | cmask  # x1=0, z=1, c_i=1, all others 0
            assert alpha not in env_w
            valid = all_valid_horn_clauses_falsified_by(env_w, alpha, num_vars)
            # Must be literally unique: (z & c_1 & ... & c_m -> w)
            expected = ((1 << 1) | cmask, idx_w)
            assert valid == [expected], f"Thm1 m={m}: got {valid}, expected {[expected]}"
            stats["thm1_winslett_clauses_checked"] += 1

        # ---- Theorem 2: Dalal & Satoh with 2-var definite Horn phi_DS = (x1 & z), UNSAT ----
        phi_ds_models = cnf_models([(0, 0), (0, 1)], num_vars)
        assert not (gamma_models & phi_ds_models), "Gamma_m & phi_DS must be UNSAT"
        upd_d = update_dalal(gamma_models, phi_ds_models)
        upd_s = update_satoh(gamma_models, phi_ds_models)
        assert upd_d == upd_s
        env_ds = horn_envelope_models(upd_d)
        env_ds_11 = {a & y_mask for a in env_ds if (a & 3) == 3}
        assert env_ds_11 == m0_models
        assert len(env_ds) == len(m0_models)  # only (1,1) slice exists
        for cmask in choices:
            alpha = (1 << 0) | (1 << 1) | cmask  # x1=1, z=1, c_i=1
            assert alpha not in env_ds
            valid = all_valid_horn_clauses_falsified_by(env_ds, alpha, num_vars)
            assert valid, f"Thm2 m={m}: no valid clause"
            for body, head in valid:
                assert head == idx_w
                assert (body & y_mask) == cmask
            stats["thm2_dalal_satoh_clauses_checked"] += 1

        # ---- Theorem 4: Borgida, Forbus, Dalal, Satoh with single 2-clause phi_or = (x1 or z) ----
        phi_or_models = {a for a in range(1 << num_vars) if (a & 3) != 0}
        assert gamma_models & phi_or_models, "Gamma_m & phi_or must be SAT"
        upd_b4 = update_borgida(gamma_models, phi_or_models)
        upd_f4 = update_forbus(gamma_models, phi_or_models)
        upd_d4 = update_dalal(gamma_models, phi_or_models)
        upd_s4 = update_satoh(gamma_models, phi_or_models)
        assert upd_b4 == upd_f4 == upd_d4 == upd_s4 == (gamma_models & phi_or_models)
        env_4 = horn_envelope_models(upd_b4)
        env_4_00 = {a & y_mask for a in env_4 if (a & 3) == 0}
        assert env_4_00 == m0_models
        for cmask in choices:
            alpha = cmask  # x1=0, z=0, c_i=1
            assert alpha not in env_4
            valid = all_valid_horn_clauses_falsified_by(env_4, alpha, num_vars)
            # Must be literally unique: (c_1 & ... & c_m -> w)
            expected = (cmask, idx_w)
            assert valid == [expected], f"Thm4 m={m}: got {valid}, expected {[expected]}"
            stats["thm4_or_clauses_checked"] += 1

        # ---- Theorem 3: Borgida, Forbus, Winslett with 3-var definite Horn phi_BFW, UNSAT ----
        # Run brute-force for m = 1, 2 (and m = 3: 2^13 = 8192 models, use fast per-model update)
        nv_p, gp_clauses = build_gamma_prime_m(m)
        idx_x3 = nv_p - 1
        gp_models = cnf_models(gp_clauses, nv_p)
        assert is_horn_model_set(gp_models)
        # phi_BFW = x3 & (x1 -> z) & (z -> x1)
        phi_bfw_clauses = [(0, idx_x3), (1 << 0, 1), (1 << 1, 0)]
        phi_bfw_models = cnf_models(phi_bfw_clauses, nv_p)
        assert not (gp_models & phi_bfw_models), "Gamma'_m & phi_BFW must be UNSAT"

        # Direct general brute-force semantic update against ALL models of phi_BFW
        upd_b3 = update_borgida(gp_models, phi_bfw_models)
        upd_f3 = update_forbus(gp_models, phi_bfw_models)
        upd_fu3 = update_forbus_unconditional(gp_models, phi_bfw_models)
        upd_w3 = update_winslett(gp_models, phi_bfw_models)
        assert upd_b3 == upd_f3 == upd_fu3 == upd_w3

        env_3 = horn_envelope_models(upd_b3)
        x0_mask = (1 << 0) | (1 << 1) | (1 << idx_x3)
        target_111 = (1 << 0) | (1 << 1) | (1 << idx_x3)
        env_3_111 = {a & y_mask for a in env_3 if (a & x0_mask) == target_111}
        assert env_3_111 == m0_models
        for cmask in choices:
            alpha = target_111 | cmask
            assert alpha not in env_3
            valid = all_valid_horn_clauses_falsified_by(env_3, alpha, nv_p)
            assert valid, f"Thm3 m={m}: no valid clause"
            for body, head in valid:
                assert head == idx_w
                assert (body & y_mask) == cmask
                # Must also include at least one of {x1, z} because (0,0,1,alpha_c) is in upd_b3
                assert (body & ((1 << 0) | (1 << 1))) != 0
            stats["thm3_bfw_clauses_checked"] += 1

    return stats


# ---------------------------------------------------------------------------
# Suite 2: Direct Witness & Clause-Count Separation for m = 1..8
# ---------------------------------------------------------------------------


def run_suite2_high_m_witnesses() -> dict[str, int]:
    witnesses_verified = 0
    for m in range(1, 9):
        nv, gamma_clauses = build_gamma_m(m)
        nv_p, gp_clauses = build_gamma_prime_m(m)
        assert nv == 3 * m + 3
        assert len(gamma_clauses) == 2 * m + 3
        assert nv_p == 3 * m + 4
        assert len(gp_clauses) == 2 * m + 4
        # Every clause in Gamma_m and Gamma'_m is syntactically Horn (head_idx in {-1} U [0..nv-1])
        for body, head in gamma_clauses:
            assert -1 <= head < nv
            assert 0 <= body < (1 << nv)
        for body, head in gp_clauses:
            assert -1 <= head < nv_p
            assert 0 <= body < (1 << nv_p)

        idx_x1 = 0
        idx_z = 1
        idx_w = 2
        all_y = ((1 << nv) - 1) ^ ((1 << idx_x1) | (1 << idx_z))

        # Check all-1s witness (0,1,1^Y) and (1,0,1^Y) in Gamma_m
        for x_bits in (1 << idx_x1, 1 << idx_z, 0):
            assgn = x_bits | all_y
            for cl in gamma_clauses:
                assert clause_satisfied(cl, assgn)
            witnesses_verified += 1

        # Check beta^(y) witnesses in mu_Y(w) -> (1,0,beta^(y)) in Gamma_m
        for y_idx in range(3, nv):  # all Y_m variables except w
            beta_y = all_y ^ (1 << y_idx)
            assgn = (1 << idx_x1) | beta_y
            for cl in gamma_clauses:
                assert clause_satisfied(cl, assgn)
            witnesses_verified += 1

        # Check gamma^(j) witnesses in mu_Y(H_1^(m)) -> (0,1,gamma^(j)) in Gamma_m
        for j in range(m):
            zero_mask = (1 << idx_w) | (1 << (3 + j)) | (1 << (3 + m + j)) | (1 << (3 + 2 * m + j))
            gamma_j = all_y ^ zero_mask
            assgn = (1 << idx_z) | gamma_j
            for cl in gamma_clauses:
                assert clause_satisfied(cl, assgn)
            witnesses_verified += 1

        # Check exponential separation exceeds input size for all m >= 4
        lower_bound = 1 << m
        if m >= 4:
            assert lower_bound > len(gamma_clauses)
            assert lower_bound > len(gp_clauses)

    return {
        "max_m": 8,
        "gamma8_clauses": 2 * 8 + 3,
        "gamma8_lower_bound": 1 << 8,
        "witnesses_verified": witnesses_verified,
    }


# ---------------------------------------------------------------------------
# Suite 3: Exact Sharpness Theorem 5 (k = 1 all 5 formalisms; k = 2 UNSAT Horn B/F/W)
# ---------------------------------------------------------------------------


def dp_eliminate_var_horn(clauses: list[tuple[int, int]], var_idx: int) -> list[tuple[int, int]]:
    """
    Exact Davis-Putnam variable elimination of `var_idx` from a Horn CNF.
    Returns a Horn CNF over V \\ {var_idx} equivalent to exists var_idx . Gamma.
    """
    var_bit = 1 << var_idx
    pos_clauses: list[int] = []  # body masks B_i for (B_i -> x)
    neg_clauses: list[tuple[int, int]] = []  # (C_j, d_j) for (x & C_j -> d_j)
    rem_clauses: list[tuple[int, int]] = []

    for body, head in clauses:
        # Drop tautological clauses (head in body)
        if head >= 0 and ((body >> head) & 1) == 1:
            continue
        in_body = ((body >> var_idx) & 1) == 1
        is_head = head == var_idx
        if is_head:
            # cannot also be in_body (tautology dropped above)
            pos_clauses.append(body)
        elif in_body:
            neg_clauses.append((body ^ var_bit, head))
        else:
            rem_clauses.append((body, head))

    out: list[tuple[int, int]] = list(rem_clauses)
    for b_mask in pos_clauses:
        for c_mask, d_head in neg_clauses:
            new_body = b_mask | c_mask
            # Drop tautology if d_head is in new_body
            if d_head >= 0 and ((new_body >> d_head) & 1) == 1:
                continue
            out.append((new_body, d_head))
    return out


def subst_horn(clauses: list[tuple[int, int]], var_idx: int, val: int) -> list[tuple[int, int]]:
    """Substitute var_idx <- val (0 or 1) into Horn CNF, returning Horn CNF on remaining vars."""
    var_bit = 1 << var_idx
    out: list[tuple[int, int]] = []
    for body, head in clauses:
        in_body = ((body >> var_idx) & 1) == 1
        is_head = head == var_idx
        if val == 0:
            if in_body:
                continue  # clause satisfied
            if is_head:
                out.append((body, -1))
            else:
                out.append((body, head))
        else:
            if is_head:
                continue  # clause satisfied
            if in_body:
                out.append((body ^ var_bit, head))
            else:
                out.append((body, head))
    return out


def solve_k1_update(
    clauses: list[tuple[int, int]], num_vars: int, var_idx: int, phi_mode: str, formalism: str
) -> list[tuple[int, int]]:
    """
    Polynomial-time exact algorithm of Theorem 5(a) for k = 1 variable.
    phi_mode in {"top", "pos", "neg"}.
    formalism in {"winslett", "borgida", "forbus", "dalal", "satoh"}.
    """
    g_models = cnf_models(clauses, num_vars)
    if not g_models:
        return [(0, -1)]  # UNSAT -> bot
    if phi_mode == "top":
        return list(clauses)
    unit_clause = (0, var_idx) if phi_mode == "pos" else (1 << var_idx, -1)
    if formalism == "winslett":
        elim = dp_eliminate_var_horn(clauses, var_idx)
        return [unit_clause] + elim
    # Borgida, Forbus, Dalal, Satoh
    target_val = 1 if phi_mode == "pos" else 0
    if cnf_models(clauses + [unit_clause], num_vars):
        return list(clauses) + [unit_clause]
    # Unsatisfiable: Gamma |= not phi -> substitute var_idx <- 1 - target_val
    return [unit_clause] + subst_horn(clauses, var_idx, 1 - target_val)


def solve_k2_unsat_horn_bfw(
    clauses: list[tuple[int, int]], num_vars: int, m_phi: set[int]
) -> list[tuple[int, int]]:
    """
    Polynomial-time exact algorithm of Theorem 5(b) for k = 2 variables X0 = {0, 1},
    Horn phi (non-empty AND-closed m_phi subset of {0,1,2,3}), and Gamma & phi UNSAT,
    under Borgida, Forbus, and Winslett.
    """
    assert m_phi and is_horn_model_set(m_phi)
    sz = len(m_phi)
    assert sz in (1, 2, 3), "sz=4 cannot be UNSAT with satisfiable Gamma"

    if sz == 1:
        a_star = next(iter(m_phi))
        elim = dp_eliminate_var_horn(dp_eliminate_var_horn(clauses, 0), 1)
        u0 = (0, 0) if (a_star & 1) else (1 << 0, -1)
        u1 = (0, 1) if (a_star & 2) else (1 << 1, -1)
        return [u0, u1] + elim

    if sz == 2:
        # Check if 1-variable formula
        if m_phi == {0, 2}:  # not x0
            return solve_k1_update(clauses, num_vars, 0, "neg", "borgida")
        if m_phi == {1, 3}:  # x0
            return solve_k1_update(clauses, num_vars, 0, "pos", "borgida")
        if m_phi == {0, 1}:  # not x1
            return solve_k1_update(clauses, num_vars, 1, "neg", "borgida")
        if m_phi == {2, 3}:  # x1
            return solve_k1_update(clauses, num_vars, 1, "pos", "borgida")
        # Remaining AND-closed size-2 subset is {0, 3}: (x0 <-> x1)
        assert m_phi == {0, 3}
        # Since Gamma & phi UNSAT and Gamma Horn & SAT, exactly one of (1,0) or (0,1) is SAT
        g10 = subst_horn(subst_horn(clauses, 0, 1), 1, 0)
        g01 = subst_horn(subst_horn(clauses, 0, 0), 1, 1)
        sat10 = bool(cnf_models(g10, num_vars))
        sat01 = bool(cnf_models(g01, num_vars))
        assert sat10 != sat01, "Horn property forbids both (1,0) and (0,1) when (0,0) UNSAT"
        gamma_prime = g10 if sat10 else g01
        return [(1 << 0, 1), (1 << 1, 0)] + gamma_prime

    # sz == 3: single 2-literal Horn clause, Gamma & phi UNSAT -> Gogic et al. Thm 2 (p. 29)
    # Note: the Horn envelope of the update is linear size; return exact update models?
    # Wait: for sz == 3, Gamma + phi itself is NOT Horn (Gogic et al. Thm 2(iii)),
    # its Horn ENVELOPE is Horn! Return the exact Horn envelope formula of Thm 2 (p. 29):
    if m_phi == {0, 1, 2}:  # phi = (not x0 or not x1), so Gamma |= x0 & x1
        gamma_prime = subst_horn(subst_horn(clauses, 0, 1), 1, 1)
        return [(1 << 0 | 1 << 1, -1)] + gamma_prime
    if m_phi == {0, 2, 3}:  # phi = (x0 -> x1), so Gamma |= x0 & not x1
        gamma_prime = subst_horn(subst_horn(clauses, 0, 1), 1, 0)
        # Update is (x0 <-> x1) & Gamma' — ALREADY Horn!
        return [(1 << 0, 1), (1 << 1, 0)] + gamma_prime
    if m_phi == {0, 1, 3}:  # phi = (x1 -> x0), so Gamma |= not x0 & x1
        gamma_prime = subst_horn(subst_horn(clauses, 0, 0), 1, 1)
        return [(1 << 0, 1), (1 << 1, 0)] + gamma_prime
    raise AssertionError(f"Unexpected Horn subset {m_phi}")


def generate_test_horn_cnfs_4var() -> list[list[tuple[int, int]]]:
    """Generate a deterministic, diverse library of 4-variable Horn CNFs."""
    # Pool of representative Horn clauses on {0, 1, 2, 3}
    clause_pool: list[tuple[int, int]] = [
        (0, 0),
        (1 << 0, -1),
        (0, 1),
        (1 << 1, -1),
        (1 << 0, 1),
        (1 << 1, 0),
        ((1 << 0) | (1 << 1), -1),
        (1 << 0, 2),
        (1 << 2, 0),
        ((1 << 0) | (1 << 2), 3),
        ((1 << 1) | (1 << 2), 3),
        ((1 << 2) | (1 << 3), 0),
        ((1 << 0) | (1 << 3), 1),
        ((1 << 1) | (1 << 3), -1),
        ((1 << 0) | (1 << 1) | (1 << 2), 3),
        ((1 << 2) | (1 << 3), -1),
        (1 << 2, 3),
        (1 << 3, 2),
        # Include a tautology (x0 -> x0) to test tautology handling
        (1 << 0, 0),
    ]
    cnfs: list[list[tuple[int, int]]] = [[]]
    # All pairs and selected triples/quadruples
    for a, b in itertools.combinations(range(len(clause_pool)), 2):
        cnfs.append([clause_pool[a], clause_pool[b]])
    for i in range(0, len(clause_pool) - 3):
        cnfs.append([clause_pool[i], clause_pool[i + 1], clause_pool[i + 2], clause_pool[i + 3]])
    # Explicit UNSAT Horn CNF
    cnfs.append([(0, 0), (1 << 0, -1)])
    # Explicit Horn CNFs with conflicting x0, x1 patterns for k=2 tests
    cnfs.append([(0, 0), (1 << 1, -1), (1 << 2, 3)])
    cnfs.append([(1 << 0, -1), (0, 1), (1 << 2, 3)])
    cnfs.append([(0, 0), (0, 1), (1 << 2, 3)])
    cnfs.append([(1 << 0, -1), (1 << 1, -1), (1 << 2, 3)])
    cnfs.append([((1 << 0) | (1 << 1), -1), (1 << 0, 2), (1 << 1, 3)])
    return cnfs


def run_suite3_sharpness() -> dict[str, int]:
    num_vars = 4
    cnfs = generate_test_horn_cnfs_4var()
    k1_checks = 0

    phi_map_k1 = {
        "top": set(range(1 << num_vars)),
        "pos": {a for a in range(1 << num_vars) if (a & 1) == 1},
        "neg": {a for a in range(1 << num_vars) if (a & 1) == 0},
    }
    formalism_fns = {
        "winslett": update_winslett,
        "borgida": update_borgida,
        "forbus": update_forbus,
        "dalal": update_dalal,
        "satoh": update_satoh,
    }

    for cnf in cnfs:
        g_models = cnf_models(cnf, num_vars)
        c_len = len(cnf)
        for phi_mode, phi_models in phi_map_k1.items():
            for fname, ufn in formalism_fns.items():
                expected_models = ufn(g_models, phi_models)
                # Must ALREADY be Horn (Theorem 5(a))
                assert is_horn_model_set(expected_models)
                out_cnf = solve_k1_update(cnf, num_vars, 0, phi_mode, fname)
                assert cnf_models(out_cnf, num_vars) == expected_models
                # Check exact clause bound 1 + c + floor(c^2 / 4) without floor division:
                if fname == "winslett" and phi_mode != "top" and g_models:
                    excess = len(out_cnf) - 1 - c_len
                    assert 4 * excess <= c_len * c_len
                k1_checks += 1

    # Verify exact count of non-empty Horn subsets of {0,1}^2 = 13
    horn_2var: list[set[int]] = []
    for mask in range(1, 16):
        sub = {b for b in range(4) if (mask >> b) & 1}
        if is_horn_model_set(sub):
            horn_2var.append(sub)
    assert len(horn_2var) == 13

    k2_unsat_checks = 0
    for cnf in cnfs:
        g_models = cnf_models(cnf, num_vars)
        if not g_models:
            continue
        for m_phi in horn_2var:
            phi_models = {a for a in range(1 << num_vars) if (a & 3) in m_phi}
            if g_models & phi_models:
                continue  # only inconsistent Gamma & phi
            upd_b = update_borgida(g_models, phi_models)
            upd_f = update_forbus(g_models, phi_models)
            upd_w = update_winslett(g_models, phi_models)
            assert upd_b == upd_f == upd_w
            env_expected = horn_envelope_models(upd_b)
            out_cnf = solve_k2_unsat_horn_bfw(cnf, num_vars, m_phi)
            assert cnf_models(out_cnf, num_vars) == env_expected
            # When |m_phi| in {1, 2}, the update ITSELF is already Horn!
            if len(m_phi) in (1, 2):
                assert upd_b == env_expected
            k2_unsat_checks += 1

    assert k2_unsat_checks >= 50
    return {
        "cnfs_tested": len(cnfs),
        "k1_checks": k1_checks,
        "horn_2var_count": len(horn_2var),
        "k2_unsat_checks": k2_unsat_checks,
    }


# ---------------------------------------------------------------------------
# Suite 4: Negative Controls / Mutations
# ---------------------------------------------------------------------------


def run_suite4_mutations() -> dict[str, str]:
    m = 2
    nv, gamma_clauses = build_gamma_m(m)
    y_mask = ((1 << nv) - 1) ^ 3

    # Mutation A: Drop (not x1 or not z) from Gamma_2 in Theorem 2 (Dalal/Satoh with x1 & z)
    mut_a_clauses = [cl for cl in gamma_clauses if cl != ((1 << 0) | (1 << 1), -1)]
    assert len(mut_a_clauses) == len(gamma_clauses) - 1
    mut_a_models = cnf_models(mut_a_clauses, nv)
    phi_ds_models = cnf_models([(0, 0), (0, 1)], nv)
    # Now Gamma_mut & (x1 & z) IS satisfiable, so Dalal/Satoh reduces to conjunction (already Horn, linear!)
    assert mut_a_models & phi_ds_models
    upd_mut_a = update_dalal(mut_a_models, phi_ds_models)
    assert upd_mut_a == (mut_a_models & phi_ds_models)
    assert is_horn_model_set(upd_mut_a)
    # Confirm alpha_{u_0, u_1} with x1=z=1 is now rejected by short clause (z & u_0 -> t_0) already in mut_a
    # and the (1,1)-slice is strictly smaller than M_0 (it equals H_1 & w, NOT cl_and(H_1 U w))!
    slice_mut_a = {a & y_mask for a in upd_mut_a if (a & 3) == 3}
    # Check (1,1, u_0=1, t_0=0, w=1) is NOT in slice_mut_a (whereas it IS in M_0 via mu(w))
    probe = (1 << 2) | (1 << 3)  # w=1, u_0=1, t_0=0
    assert probe not in slice_mut_a

    # Mutation B: In Theorem 3 (m=2), swap phi_BFW to (x1 & z & not x3) or (not x1 & not z & x3).
    # Under Borgida/Winslett subset-minimality, (0,0,0,y) has incomparable diffs {x3} and {x1,z},
    # so (0,0,0,y) leaks into (1,1,0,y), swamping the (1,1,0)-slice to ALL of {0,1}^{Y_2}!
    nv_p, gp_clauses = build_gamma_prime_m(m)
    idx_x3 = nv_p - 1
    gp_models = cnf_models(gp_clauses, nv_p)
    x0_mask = (1 << 0) | (1 << 1) | (1 << idx_x3)
    bad_phi_x0 = {(1 << 0) | (1 << 1), 1 << idx_x3}
    bad_phi_models = {a for a in range(1 << nv_p) if (a & x0_mask) in bad_phi_x0}
    assert not (gp_models & bad_phi_models)
    upd_mut_b = update_borgida(gp_models, bad_phi_models)
    slice_110 = {a & y_mask for a in upd_mut_b if (a & x0_mask) == ((1 << 0) | (1 << 1))}
    # Swamped to full {0,1}^{Y_2} (size 2^(3m+1) = 128)!
    assert len(slice_110) == (1 << (3 * m + 1))

    return {
        "mutation_a_drop_mutex": "CAUGHT_COLLAPSES_TO_HORN_CONJUNCTION",
        "mutation_b_wrong_x3_polarity": "CAUGHT_SWAMPED_SLICE_128",
    }


def main() -> None:
    imports, violations = run_ast_self_audit()
    print(f"SUITE0_AST_SELF_AUDIT_OK imports={imports} violations={violations}")

    s1 = run_suite1_theorems_1_to_4()
    print(
        f"SUITE1_EXACT_SEMANTIC_OK thm1={s1['thm1_winslett_clauses_checked']} "
        f"thm2={s1['thm2_dalal_satoh_clauses_checked']} "
        f"thm3={s1['thm3_bfw_clauses_checked']} "
        f"thm4={s1['thm4_or_clauses_checked']}"
    )

    s2 = run_suite2_high_m_witnesses()
    print(
        f"SUITE2_HIGH_M_WITNESSES_OK max_m={s2['max_m']} "
        f"gamma8_clauses={s2['gamma8_clauses']} "
        f"gamma8_lower_bound={s2['gamma8_lower_bound']} "
        f"witnesses={s2['witnesses_verified']}"
    )

    s3 = run_suite3_sharpness()
    print(
        f"SUITE3_SHARPNESS_OK cnfs={s3['cnfs_tested']} "
        f"k1_checks={s3['k1_checks']} "
        f"horn_2var={s3['horn_2var_count']} "
        f"k2_unsat_checks={s3['k2_unsat_checks']}"
    )

    s4 = run_suite4_mutations()
    print(
        f"SUITE4_MUTATIONS_OK mut_a={s4['mutation_a_drop_mutex']} "
        f"mut_b={s4['mutation_b_wrong_x3_polarity']}"
    )
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
