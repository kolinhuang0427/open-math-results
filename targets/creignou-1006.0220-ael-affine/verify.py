#!/usr/bin/env python3
"""
Exact zero-float, zero-division, zero-random verifier for:
  targets/creignou-1006.0220-ael-affine/PROOF.md

Verifies:
  Suite 0: AST self-audit (zero floats, zero ast.Div '/', zero random).
  Suite 1: Step 1 single-occurrence xor3_B^(t) construction across all five affine
           clones {L2, L0, L1, L3, L}.
  Suite 2: Exact equivalence between brute-force Niemela full-set / stable-expansion
           semantics (Def 2.1, Def 2.2) and our logspace + FEAS_2 combined-system
           Parity-L decision procedure for EXP*(B) and EXP(B) across 200 nested
           theories over {xor2, xnor2, xor3, xor3_neg, 0, 1}.
  Suite 3: Direct Parity-L combined-system verification of MEMB(B) and MEMC(B)
           (no lem:always-constants needed) across 120 nested theories + adversarial
           edge cases (empty Sigma, inconsistent [0], nested cycles, free vars).
  Suite 4: Constant-free FEAS_2 -> EXP*, EXP, MEMB, co-MEMC reductions across
           all 5 clones {L2, L0, L1, L3, L} on both feasible and infeasible F2 systems.
"""

from __future__ import annotations

import ast
from pathlib import Path


# ---------------------------------------------------------------------------
# Suite 0: AST Self-Audit
# ---------------------------------------------------------------------------

def audit_ast(path: Path) -> None:
    src = path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(path))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Forbidden float constant: {node.value!r}")
        if isinstance(node, ast.Div):
            raise AssertionError("Forbidden '/' (ast.Div) operator")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "random":
                    raise AssertionError("Forbidden import 'random'")
        if isinstance(node, ast.ImportFrom) and node.module == "random":
            raise AssertionError("Forbidden import from 'random'")


# ---------------------------------------------------------------------------
# Autoepistemic AST & Linear Normal Form for Gates in L
# ---------------------------------------------------------------------------

GATES = {
    "xor2": (0, (0, 1), lambda xs: xs[0] ^ xs[1]),
    "xnor2": (1, (0, 1), lambda xs: 1 ^ xs[0] ^ xs[1]),
    "xor3": (0, (0, 1, 2), lambda xs: xs[0] ^ xs[1] ^ xs[2]),
    "xor3_neg": (1, (0, 1, 2), lambda xs: 1 ^ xs[0] ^ xs[1] ^ xs[2]),
    "xor4_dummy5": (0, (0, 1, 2, 3), lambda xs: xs[0] ^ xs[1] ^ xs[2] ^ xs[3]),
    "xnor4": (1, (0, 1, 2, 3), lambda xs: 1 ^ xs[0] ^ xs[1] ^ xs[2] ^ xs[3]),
    "id1": (0, (0,), lambda xs: xs[0]),
    "not1": (1, (0,), lambda xs: 1 ^ xs[0]),
}


def collect_vars(f) -> set[str]:
    tag = f[0]
    if tag == "var":
        return {f[1]}
    if tag == "const":
        return set()
    if tag == "L":
        return collect_vars(f[1])
    if tag == "gate":
        out = set()
        for a in f[2]:
            out |= collect_vars(a)
        return out
    raise ValueError(tag)


def collect_L_subformulas(formulas: list) -> list:
    seen = set()
    res = []

    def dfs(f):
        tag = f[0]
        if tag in ("var", "const"):
            return
        if tag == "gate":
            for a in f[2]:
                dfs(a)
        elif tag == "L":
            dfs(f[1])
            if f not in seen:
                seen.add(f)
                res.append(f)
        else:
            raise ValueError(tag)

    for f in formulas:
        dfs(f)
    return res


def eval_quasi_atomic(f, x_assign: dict[str, int], L_assign: dict) -> int:
    tag = f[0]
    if tag == "var":
        return x_assign[f[1]]
    if tag == "const":
        return f[1]
    if tag == "L":
        return L_assign[f]
    if tag == "gate":
        vals = [eval_quasi_atomic(a, x_assign, L_assign) for a in f[2]]
        return GATES[f[1]][2](vals)
    raise ValueError(tag)


def brute_force_expansions(Sigma: list, all_vars: list[str] | None = None):
    vs = sorted(set(v for f in Sigma for v in collect_vars(f))) if all_vars is None else list(all_vars)
    Ls = collect_L_subformulas(Sigma)
    full_sets = []
    for l_mask in range(1 << len(Ls)):
        L_assign = {Ls[k]: (l_mask >> k) & 1 for k in range(len(Ls))}
        models = []
        for x_mask in range(1 << len(vs)):
            x_assign = {vs[i]: (x_mask >> i) & 1 for i in range(len(vs))}
            if all(eval_quasi_atomic(f, x_assign, L_assign) == 1 for f in Sigma):
                models.append(x_assign)
        is_full = True
        for Lphi in Ls:
            phi = Lphi[1]
            entailed = all(eval_quasi_atomic(phi, xa, L_assign) == 1 for xa in models)
            if entailed != (L_assign[Lphi] == 1):
                is_full = False
                break
        if is_full:
            full_sets.append((L_assign, len(models) == 0, models))
    return Ls, full_sets


def brute_models_L(Sigma: list, L_assign: dict, is_inconsistent: bool, models: list, phi) -> bool:
    if is_inconsistent:
        return True
    local_L = dict(L_assign)

    def ensure_sub_Ls(node):
        tag = node[0]
        if tag in ("var", "const"):
            return
        if tag == "gate":
            for a in node[2]:
                ensure_sub_Ls(a)
        elif tag == "L":
            if node not in local_L:
                val = brute_models_L(Sigma, L_assign, is_inconsistent, models, node[1])
                local_L[node] = 1 if val else 0

    ensure_sub_Ls(phi)
    return all(eval_quasi_atomic(phi, xa, local_L) == 1 for xa in models)


# ---------------------------------------------------------------------------
# Logspace Linearization & Parity-L (FEAS_2) Exact Decision Procedures
# ---------------------------------------------------------------------------

def linearize_tree(f, y_name_map: dict):
    x_coeffs: dict[str, int] = {}
    y_coeffs: dict[str, int] = {}
    const_acc = 0

    def walk(node):
        nonlocal const_acc
        tag = node[0]
        if tag == "const":
            const_acc ^= node[1]
        elif tag == "var":
            x_coeffs[node[1]] = x_coeffs.get(node[1], 0) ^ 1
        elif tag == "L":
            lname = y_name_map[node]
            y_coeffs[lname] = y_coeffs.get(lname, 0) ^ 1
        elif tag == "gate":
            c0, S, _ = GATES[node[1]]
            const_acc ^= c0
            for idx, ch in enumerate(node[2]):
                if idx in S:
                    walk(ch)
        else:
            raise ValueError(tag)

    walk(f)
    return (
        {k: v for k, v in x_coeffs.items() if v == 1},
        {k: v for k, v in y_coeffs.items() if v == 1},
        const_acc,
    )


def feas_gf2(rows: list[list[int]], rhs: list[int]) -> bool:
    if not rows:
        return True
    ncols = len(rows[0])
    if ncols == 0:
        return all(b == 0 for b in rhs)
    aug = [row[:] + [b] for row, b in zip(rows, rhs)]
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, len(aug)):
            if aug[i][c] == 1:
                piv = i
                break
        if piv is None:
            continue
        aug[r], aug[piv] = aug[piv], aug[r]
        for i in range(len(aug)):
            if i != r and aug[i][c] == 1:
                aug[i] = [a ^ b for a, b in zip(aug[i], aug[r])]
        r += 1
    for i in range(r, len(aug)):
        if aug[i][ncols] == 1:
            return False
    return True


def parity_l_decide_all(Sigma: list, phi=None):
    """
    Exact unified Parity-L solver from Step 2 & Step 3 (PROOF.md):
    Decides (has_incons, has_cons, has_any, memb, memc) via FEAS_2 oracle calls.
    """
    F_list = list(Sigma) + ([phi] if phi is not None else [])
    orig_vars = sorted(set(v for f in F_list for v in collect_vars(f)))
    Ls_sigma = collect_L_subformulas(Sigma)
    Ls_all = collect_L_subformulas(F_list)

    x_names = list(orig_vars)
    y_name_map = {}
    non_atomic_defs = []  # (y_name, sub, from_sigma)
    sigma_L_set = set(Ls_sigma)

    for k, Lphi in enumerate(Ls_all):
        sub = Lphi[1]
        if sub[0] == "var":
            y_name_map[Lphi] = sub[1]
        else:
            yn = f"__y_{k}"
            x_names.append(yn)
            y_name_map[Lphi] = yn
            non_atomic_defs.append((yn, sub, Lphi in sigma_L_set))

    y_phi_name = None
    if phi is not None:
        y_phi_name = "__y_phi"
        x_names.append(y_phi_name)

    x_idx = {nm: i for i, nm in enumerate(x_names)}
    n = len(x_names)
    J_names = sorted(set(y_name_map.values()))
    J_idx = [x_idx[nm] for nm in J_names]
    m_L = len(J_names)

    # Build Sigma-only subsystem for has_incons check
    A_sig_rows: list[list[int]] = []
    B_sig_rows: list[list[int]] = []
    C_sig_vec: list[int] = []
    for f in Sigma:
        xc, yc, c0 = linearize_tree(f, y_name_map)
        A_sig_rows.append([1 if nm in xc else 0 for nm in x_names])
        B_sig_rows.append([1 if nm in yc else 0 for nm in J_names])
        C_sig_vec.append(1 ^ c0)
    for yn, sub, in_sig in non_atomic_defs:
        if not in_sig:
            continue
        xc, yc, c0 = linearize_tree(sub, y_name_map)
        xc[yn] = xc.get(yn, 0) ^ 1
        if xc[yn] == 0:
            del xc[yn]
        A_sig_rows.append([1 if nm in xc else 0 for nm in x_names])
        B_sig_rows.append([1 if nm in yc else 0 for nm in J_names])
        C_sig_vec.append(c0)

    rhs_incons = [(sum(br) % 2) ^ c for br, c in zip(B_sig_rows, C_sig_vec)]
    has_incons = (len(A_sig_rows) > 0) and (not feas_gf2(A_sig_rows, rhs_incons))

    # Build full system A x ^ B y = C (adding phi-only L defs + y_phi def)
    A_rows = list(A_sig_rows)
    B_rows = list(B_sig_rows)
    C_vec = list(C_sig_vec)
    for yn, sub, in_sig in non_atomic_defs:
        if in_sig:
            continue
        xc, yc, c0 = linearize_tree(sub, y_name_map)
        xc[yn] = xc.get(yn, 0) ^ 1
        if xc[yn] == 0:
            del xc[yn]
        A_rows.append([1 if nm in xc else 0 for nm in x_names])
        B_rows.append([1 if nm in yc else 0 for nm in J_names])
        C_vec.append(c0)
    if phi is not None:
        xc, yc, c0 = linearize_tree(phi, y_name_map)
        xc[y_phi_name] = xc.get(y_phi_name, 0) ^ 1
        if xc[y_phi_name] == 0:
            del xc[y_phi_name]
        A_rows.append([1 if nm in xc else 0 for nm in x_names])
        B_rows.append([1 if nm in yc else 0 for nm in J_names])
        C_vec.append(c0)

    num_eqs = len(A_rows)
    AT_rows = [[A_rows[r][c] for r in range(num_eqs)] for c in range(n)]
    S_det = set()
    for j in J_idx:
        ej = [1 if c == j else 0 for c in range(n)]
        if feas_gf2(AT_rows, ej):
            S_det.add(j)

    comb_rows = [ar + br for ar, br in zip(A_rows, B_rows)]
    comb_rhs = list(C_vec)
    for pos, j in enumerate(J_idx):
        row = [0] * (n + m_L)
        if j in S_det:
            row[j] = 1
            row[n + pos] = 1
        else:
            row[n + pos] = 1
        comb_rows.append(row)
        comb_rhs.append(0)

    has_cons = feas_gf2(comb_rows, comb_rhs)
    has_any = has_incons or has_cons

    if phi is None:
        return has_incons, has_cons, has_any

    phi_idx = x_idx[y_phi_name]
    e_phi = [1 if c == phi_idx else 0 for c in range(n)]
    phi_det = feas_gf2(AT_rows, e_phi)

    unit_phi_row = [1 if c == phi_idx else 0 for c in range(n + m_L)]
    memb = has_incons or (phi_det and feas_gf2(comb_rows + [unit_phi_row], comb_rhs + [1]))
    not_memc = (not phi_det and has_cons) or (
        phi_det and feas_gf2(comb_rows + [unit_phi_row], comb_rhs + [0])
    )
    memc = not not_memc
    return has_incons, has_cons, has_any, memb, memc


# ---------------------------------------------------------------------------
# Suite 1: Step 1 single-occurrence xor3_B^(t) across all 5 affine clones
# ---------------------------------------------------------------------------

def count_var_occ(f, target: str) -> int:
    tag = f[0]
    if tag == "var":
        return 1 if f[1] == target else 0
    if tag == "const":
        return 0
    if tag == "L":
        return count_var_occ(f[1], target)
    if tag == "gate":
        return sum(count_var_occ(a, target) for a in f[2])
    raise ValueError(tag)


def make_xor3_for_clone(clone_name: str, u, v, w, t_anchor):
    if clone_name == "L2":
        return ("gate", "xor3", (u, v, w))
    if clone_name == "L0":
        return ("gate", "xor2", (("gate", "xor2", (u, v)), w))
    if clone_name == "L1":
        # h2(x,y) = 1 ^ x ^ y -> h2(h2(u,v), w) = u ^ v ^ w
        return ("gate", "xnor2", (("gate", "xnor2", (u, v)), w))
    if clone_name == "L3":
        # h3(x,y,z) = 1 ^ x ^ y ^ z -> h3(h3(u,v,w), t, t) = u ^ v ^ w (when t=1)
        return ("gate", "xor3_neg", (("gate", "xor3_neg", (u, v, w)), t_anchor, t_anchor))
    if clone_name == "L":
        return ("gate", "xor2", (("gate", "xor2", (u, v)), w))
    if clone_name == "EVEN4_DUMMY":
        h2 = lambda a, b: ("gate", "xor4_dummy5", (a, b, t_anchor, t_anchor, t_anchor))
        return h2(h2(u, v), w)
    if clone_name == "EVEN4_NEG":
        h2 = lambda a, b: ("gate", "xnor4", (a, b, t_anchor, t_anchor))
        return h2(h2(u, v), w)
    raise ValueError(clone_name)


def run_suite_1() -> None:
    print("Suite 1: Verifying Step 1 single-occurrence xor3_B^(t) across all 5 affine clones + arity-4/5 dummy gates...")
    vx, vy, vz, vt = ("var", "x"), ("var", "y"), ("var", "z"), ("var", "t")
    for name in ("L2", "L0", "L1", "L3", "L", "EVEN4_DUMMY", "EVEN4_NEG"):
        ast_f = make_xor3_for_clone(name, vx, vy, vz, vt)
        assert count_var_occ(ast_f, "x") == 1
        assert count_var_occ(ast_f, "y") == 1
        assert count_var_occ(ast_f, "z") == 1
        for a in (0, 1):
            for b in (0, 1):
                for c in (0, 1):
                    assert eval_quasi_atomic(ast_f, {"x": a, "y": b, "z": c, "t": 1}, {}) == (a ^ b ^ c)
    print("  Suite 1 PASS (all 5 affine clones + even arity-4/dummy-coord gates single-occurrence xor3_B^(t)).")


# ---------------------------------------------------------------------------
# Suite 2 & Suite 3: Brute Force vs Parity-L Oracle Solver
# ---------------------------------------------------------------------------

def run_suite_2() -> None:
    print("Suite 2: Brute-force Niemela full sets vs Parity-L FEAS_2 solver (200 trials)...")
    seed = 20261201

    def rng() -> int:
        nonlocal seed
        seed = (1103515245 * seed + 12345) & 0x7FFFFFFF
        return seed

    def rand_f(vp: list[str], depth: int, allow_c: bool):
        if depth == 0 or (rng() % 3 == 0):
            r = rng() % (len(vp) + (2 if allow_c else 0))
            return ("var", vp[r]) if r < len(vp) else ("const", r - len(vp))
        op = rng() % 5
        if op == 0:
            return ("L", rand_f(vp, depth - 1, allow_c))
        gname = ("xor2", "xnor2", "xor3", "xor3_neg")[op - 1]
        arity = 2 if gname in ("xor2", "xnor2") else 3
        return ("gate", gname, tuple(rand_f(vp, depth - 1, allow_c) for _ in range(arity)))

    tested = 0
    counts = [0, 0, 0]
    while tested < 200:
        vp = [f"x{i}" for i in range(1 + (rng() % 3))]
        Sigma = [rand_f(vp, 2, rng() % 2 == 0) for _ in range(1 + (rng() % 4))]
        if len(collect_L_subformulas(Sigma)) > 10:
            continue
        tested += 1
        _, fulls = brute_force_expansions(Sigma)
        b_inc = any(inc for _, inc, _ in fulls)
        b_cons = any(not inc for _, inc, _ in fulls)
        b_any = len(fulls) > 0
        got = parity_l_decide_all(Sigma)
        assert got == (b_inc, b_cons, b_any), f"Trial {tested}: {got} vs {(b_inc, b_cons, b_any)}"
        counts[0] += int(b_inc)
        counts[1] += int(b_cons)
        counts[2] += int(not b_any)
    print(f"  Suite 2 PASS (200/200 exact matches; incons={counts[0]}, cons={counts[1]}, unsat={counts[2]}).")


def run_suite_3() -> None:
    print("Suite 3: Brute-force MEMB/MEMC vs Direct Parity-L oracle solver (120 trials + edges)...")
    seed = 9876543

    def rng() -> int:
        nonlocal seed
        seed = (1103515245 * seed + 12345) & 0x7FFFFFFF
        return seed

    def rand_f(vp: list[str], depth: int):
        if depth == 0 or (rng() % 3 == 0):
            r = rng() % (len(vp) + 2)
            return ("var", vp[r]) if r < len(vp) else ("const", r - len(vp))
        op = rng() % 5
        if op == 0:
            return ("L", rand_f(vp, depth - 1))
        gname = ("xor2", "xnor2", "xor3", "xor3_neg")[op - 1]
        arity = 2 if gname in ("xor2", "xnor2") else 3
        return ("gate", gname, tuple(rand_f(vp, depth - 1) for _ in range(arity)))

    checked = 0
    while checked < 120:
        vp = [f"x{i}" for i in range(1 + (rng() % 3))]
        Sigma = [rand_f(vp, 2) for _ in range(1 + (rng() % 3))]
        phi = rand_f(vp, 2)
        if len(collect_L_subformulas(Sigma + [phi])) > 9:
            continue
        checked += 1
        all_v = sorted(set(v for f in Sigma + [phi] for v in collect_vars(f)))
        _, fulls = brute_force_expansions(Sigma, all_vars=all_v)
        b_inc = any(inc for _, inc, _ in fulls)
        b_cons = any(not inc for _, inc, _ in fulls)
        b_any = len(fulls) > 0
        b_memb = any(brute_models_L(Sigma, La, inc, mods, phi) for La, inc, mods in fulls)
        b_memc = all(brute_models_L(Sigma, La, inc, mods, phi) for La, inc, mods in fulls)

        got = parity_l_decide_all(Sigma, phi)
        assert got == (b_inc, b_cons, b_any, b_memb, b_memc), (
            f"Trial {checked}: got={got}, exp={(b_inc, b_cons, b_any, b_memb, b_memc)}"
        )

    # Adversarial corner cases
    edge_cases = [
        ([], ("var", "a")),
        ([("const", 0)], ("var", "a")),
        ([("L", ("var", "a"))], ("var", "a")),
        ([("gate", "xor3", (("L", ("var", "a")), ("var", "a"), ("const", 1)))], ("var", "a")),
        ([("var", "a"), ("gate", "xor2", (("const", 1), ("var", "a")))], ("var", "b")),
        ([("L", ("gate", "xor2", (("L", ("var", "a")), ("var", "a"))))], ("L", ("var", "a"))),
        ([], ("gate", "xor2", (("L", ("var", "a")), ("const", 1)))),
    ]
    for Sig, phi in edge_cases:
        all_v = sorted(set(v for f in Sig + [phi] for v in collect_vars(f)))
        _, fulls = brute_force_expansions(Sig, all_vars=all_v)
        exp = (
            any(inc for _, inc, _ in fulls),
            any(not inc for _, inc, _ in fulls),
            len(fulls) > 0,
            any(brute_models_L(Sig, La, inc, mods, phi) for La, inc, mods in fulls),
            all(brute_models_L(Sig, La, inc, mods, phi) for La, inc, mods in fulls),
        )
        assert parity_l_decide_all(Sig, phi) == exp
    print("  Suite 3 PASS (120/120 MEMB/MEMC exact matches + 7 adversarial edge cases).")


# ---------------------------------------------------------------------------
# Suite 4: Step 4 Constant-Free FEAS_2 -> EXP*, EXP, MEMB, co-MEMC Reductions
# ---------------------------------------------------------------------------

def build_sigma_M_for_clone(M: list[list[int]], b: list[int], clone_name: str):
    t = ("var", "__t")
    Lf = ("L", ("var", "__f"))
    Sig = [t]
    for row, rhs in zip(M, b):
        lits = [("var", f"x{j}") for j, c in enumerate(row) if c == 1]
        if rhs == 0:
            lits.append(t)
        if len(lits) % 2 == 0:
            lits.append(Lf)
        if len(lits) == 1:
            Sig.append(lits[0])
            continue
        # Combine odd-length list via binary xor3_B^(t) grouping 2 extra terms per step
        cur = lits[0]
        idx = 1
        while idx < len(lits):
            cur = make_xor3_for_clone(clone_name, cur, lits[idx], lits[idx + 1], t)
            idx += 2
        Sig.append(cur)
    return Sig, t, ("var", "__f")


def run_suite_4() -> None:
    print("Suite 4: Verifying Step 4 constant-free FEAS_2 reductions across all 5 clones...")
    systems = [
        ([[1, 1], [1, 1]], [0, 1]),          # infeasible
        ([[1, 1], [1, 0]], [0, 1]),          # feasible
        ([[0, 0]], [1]),                     # empty-row 0 = 1 infeasible!
        ([[0, 0]], [0]),                     # empty-row 0 = 0 feasible!
        ([[1, 0, 1], [0, 1, 1], [1, 1, 0]], [1, 1, 0]),  # feasible
        ([[1, 0, 1], [0, 1, 1], [1, 1, 0]], [1, 1, 1]),  # infeasible
    ]
    for M, b in systems:
        exp_feas = feas_gf2(M, b)
        for cname in ("L2", "L0", "L1", "L3", "L"):
            Sig_M, t_atom, f_atom = build_sigma_M_for_clone(M, b, cname)
            # Check EXP* and EXP via both brute-force and Parity-L solver
            _, fulls = brute_force_expansions(Sig_M, all_vars=sorted(set(v for g in Sig_M for v in collect_vars(g)) | {"__f"}))
            b_inc = any(inc for _, inc, _ in fulls)
            b_cons = any(not inc for _, inc, _ in fulls)
            assert not b_inc, f"Unexpected inconsistent expansion for {cname} on {(M, b)}"
            assert b_cons == exp_feas
            assert parity_l_decide_all(Sig_M) == (False, exp_feas, exp_feas)
            # MEMB(Sig_M, t) == exp_feas, MEMC(Sig_M, f) == (not exp_feas)
            _, _, _, memb_t, _ = parity_l_decide_all(Sig_M, t_atom)
            _, _, _, _, memc_f = parity_l_decide_all(Sig_M, f_atom)
            assert memb_t == exp_feas
            assert memc_f == (not exp_feas)
    print("  Suite 4 PASS (30 constant-free clone reductions verified end-to-end).")


def main() -> int:
    audit_ast(Path(__file__))
    print("Suite 0 PASS (AST clean: zero floats, zero '/', zero random).")
    run_suite_1()
    run_suite_2()
    run_suite_3()
    run_suite_4()
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
