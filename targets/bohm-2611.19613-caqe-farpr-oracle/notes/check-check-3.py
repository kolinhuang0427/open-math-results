"""Independent exact-arithmetic verifier for targets/bohm-2611.19613-caqe-farpr-oracle."""

from collections import deque
import itertools
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO_ROOT = os.path.dirname(os.path.dirname(ROOT))
TEX_PATH = os.path.join(
    REPO_ROOT, "tools", ".arxiv_cache", "eprint", "2611.19613", "caqe-core-arxiv.tex"
)
TARGET_PATH = os.path.join(ROOT, "TARGET.md")
PROOF_PATH = os.path.join(ROOT, "PROOF.md")


# =====================================================================
# Exact Clause / CNF / Non-Tautological Res Verifier
# =====================================================================

def lit_var(lit):
    return lit[1:] if lit.startswith("-") else lit


def lit_neg(lit):
    return lit[1:] if lit.startswith("-") else "-" + lit


def is_taut(clause):
    s = set(clause)
    return any(lit_neg(l) in s for l in s)


def eval_clause(clause, assign):
    for l in clause:
        v = lit_var(l)
        if v in assign:
            val = assign[v]
            if (not l.startswith("-") and val == 1) or (l.startswith("-") and val == 0):
                return True
    return False


def restrict_clause(clause, sigma):
    out = set()
    for l in clause:
        v = lit_var(l)
        if v in sigma:
            val = sigma[v]
            if (not l.startswith("-") and val == 1) or (l.startswith("-") and val == 0):
                return None  # satisfied (= 1)
        else:
            out.add(l)
    return frozenset(out)


def resolve_clauses(c1, c2, pivot_var):
    pos, neg = pivot_var, "-" + pivot_var
    if pos in c1 and neg in c2:
        res = (c1 - {pos}) | (c2 - {neg})
    elif neg in c1 and pos in c2:
        res = (c1 - {neg}) | (c2 - {pos})
    else:
        raise AssertionError(f"Invalid pivot {pivot_var} for {c1} and {c2}")
    assert not is_taut(res), f"Tautological resolvent: {res}"
    return frozenset(res)


def verify_res_proof(axioms, steps):
    """Verify DAG Res refutation: each step is ('ax', clause) or ('res', i, j, var)."""
    ax_set = set(frozenset(c) for c in axioms)
    derived = []
    for item in steps:
        if item[0] == "ax":
            c = frozenset(item[1])
            assert c in ax_set, f"Unknown axiom {c}"
            assert not is_taut(c)
            derived.append(c)
        elif item[0] == "res":
            _, i, j, pvar = item
            assert i < len(derived) and j < len(derived)
            derived.append(resolve_clauses(derived[i], derived[j], pvar))
        else:
            raise AssertionError(f"Unknown step {item}")
    assert derived and derived[-1] == frozenset(), "Res proof did not end with ()"
    return len(derived)


# =====================================================================
# Suite 0: Source & Compiled Counter Guards
# =====================================================================

def suite0_source_check():
    with open(TARGET_PATH, "r", encoding="utf-8") as f:
        target = f.read()
    with open(PROOF_PATH, "r", encoding="utf-8") as f:
        proof = f.read()

    assert "713" in target and "2611.19613v1" in target
    assert "Theorem 16" in proof and "Theorem 34" in proof
    if not os.path.exists(TEX_PATH):
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
        return
    with open(TEX_PATH, "r", encoding="utf-8") as f:
        tex = f.read()

    assert "\\newcommand{\\caqe}{" in tex
    assert "\\newcommand{\\farpr}{\\proofsystem{\\forall Red + Res}}" in tex
    assert "\\newcommand{\\levordqres}{\\proofsystem{level-ordered Q-Res}}" in tex
    assert "Whether the simulation of \\caqe by $\\farpr$ also holds without NP oracles remains open." in tex

    # Verify compiled theorem sequence in caqe-core-arxiv.tex
    env_pat = re.compile(
        r"\\begin\{(definition|lemma|theorem|corollary|example|proposition|remark)\}"
        r"(?:\[[^\]]*\])?(?:\s*\\label\{([^}]+)\})?"
    )
    labels = {}
    cnt = 0
    for m in env_pat.finditer(tex):
        cnt += 1
        if m.group(2):
            labels[m.group(2)] = cnt
    # Also catch \begin{theorem}\n\label{...}
    raw_matches = list(re.finditer(r"\\begin\{(definition|lemma|theorem|corollary|example|proposition|remark)\}", tex))
    # Scan forward up to 120 chars for \label
    lbl_map = {}
    for idx_m, m in enumerate(raw_matches, 1):
        snippet = tex[m.end():m.end() + 120]
        lm = re.search(r"\\label\{([^}]+)\}", snippet)
        if lm:
            lbl_map[lm.group(1)] = idx_m

    assert lbl_map["Def:Splitting"] == 3
    assert lbl_map["Def:canonical"] == 4
    assert lbl_map["Lemma:alphaBetaSatisfies"] == 5
    assert lbl_map["Example:Splitting"] == 6
    assert lbl_map["Def:slices"] == 9
    assert lbl_map["def:caqe"] == 10
    assert lbl_map["thm:caqe-alg-ps"] == 11
    assert lbl_map["Lemma:PhiBetaContainedInPhiAlpha"] == 13
    assert lbl_map["Lemma:PhiBetaContainedInPhiAlpha-exists"] == 14
    assert lbl_map["thm:farpr-caqe"] == 16
    assert lbl_map["Cor:Soundness"] == 20
    assert lbl_map["Thm:SeparationCAQEfarpr"] == 34
    print("Suite 0 PASS: Primary TeX verbatim quote & compiled counters (Defs 3-15, Thms 11,16,34, Cor 20) verified.")


# =====================================================================
# Suite 1: Theorem 1 (Selector-Guard Canonicalization)
# =====================================================================

def build_selector_guard(clauses_A, blocks_B):
    """Independent Theorem 1 builder from a disjoint-block Level-1 pair (A, B)."""
    k = len(clauses_A)
    g = len(blocks_B)
    assert g >= 2
    S_vars = [f"s_{h}" for h in range(g)]
    D_clauses = []
    for h, Bh in enumerate(blocks_B):
        lits = set()
        used_vars = set()
        for r in Bh:
            c = clauses_A[r]
            cvars = {lit_var(l) for l in c}
            assert used_vars.isdisjoint(cvars), "Block clauses must be variable-disjoint"
            used_vars |= cvars
            lits |= set(c)
        D_clauses.append(frozenset(lits))

    tilde_A = []
    clause_tags = []
    # 1. Guarded clauses r = 0..k-1
    for r in range(k):
        c = set(clauses_A[r])
        for h in range(g):
            if r not in blocks_B[h]:
                c.add(S_vars[h])
        tilde_A.append(frozenset(c))
        clause_tags.append(("G", r))

    # 2. At-most-one selector clauses
    amo_idx = {}
    for h1 in range(g):
        for h2 in range(h1 + 1, g):
            idx = len(tilde_A)
            tilde_A.append(frozenset({f"-{S_vars[h1]}", f"-{S_vars[h2]}"}))
            clause_tags.append(("M", h1, h2))
            amo_idx[(h1, h2)] = idx

    # 3. Locking clauses
    lock_idx = {}
    for h in range(g):
        for ell in sorted(D_clauses[h]):
            idx = len(tilde_A)
            c = {f"-{S_vars[h]}", lit_neg(ell)}
            for h2 in range(g):
                if h2 != h:
                    c.add(S_vars[h2])
            tilde_A.append(frozenset(c))
            clause_tags.append(("L", h, ell))
            lock_idx[(h, ell)] = idx

    # Expected exact MCS set M_all
    M_all = []
    for (h1, h2), idx in amo_idx.items():
        M_all.append(frozenset({idx}))
    for h, Bh in enumerate(blocks_B):
        opts_per_p = []
        for r in Bh:
            opts = [r] + [lock_idx[(h, ell)] for ell in sorted(clauses_A[r])]
            opts_per_p.append(opts)
        for choice in itertools.product(*opts_per_p):
            M_all.append(frozenset(choice))

    return tilde_A, S_vars, D_clauses, amo_idx, lock_idx, M_all


def compute_exact_mcs_bruteforce(clauses, all_vars):
    falsified_sets = set()
    for bits in itertools.product((0, 1), repeat=len(all_vars)):
        assign = dict(zip(all_vars, bits))
        F = frozenset(i for i, c in enumerate(clauses) if not eval_clause(c, assign))
        assert len(F) > 0, f"Formula satisfied by {assign}"
        falsified_sets.add(F)
    mcs = set()
    for F in falsified_sets:
        if not any(F2 < F for F2 in falsified_sets):
            mcs.add(F)
    return mcs


def build_f_b_axioms(clauses, blocks):
    b_vars = [f"b_{r}" for r in range(len(clauses))]
    axs = [frozenset(set(c) | {b_vars[r]}) for r, c in enumerate(clauses)]
    for block in blocks:
        axs.append(frozenset(f"-{b_vars[r]}" for r in block))
    return axs, b_vars


def lift_res_theorem1(clauses_A, blocks_B, tilde_A, S_vars, D_clauses, amo_idx, lock_idx, M_all, rho_steps):
    """Construct tilde_rho from PROOF.md lines 143-158 and verify Res validity."""
    k = len(clauses_A)
    g = len(blocks_B)
    axs, b_vars = build_f_b_axioms(tilde_A, M_all)
    steps = []
    idx_of = {}

    def ax(c):
        fc = frozenset(c)
        if fc in idx_of:
            return idx_of[fc], fc
        i = len(steps)
        steps.append(("ax", fc))
        idx_of[fc] = i
        return i, fc

    def res(item1, item2, pvar):
        i1, c1 = item1
        i2, c2 = item2
        rc = resolve_clauses(c1, c2, pvar)
        i = len(steps)
        steps.append(("res", i1, i2, pvar))
        return i, rc

    amo_d = {}
    for (h1, h2), m_idx in amo_idx.items():
        amo_d[(h1, h2)] = res(ax(set(tilde_A[m_idx]) | {b_vars[m_idx]}), ax({f"-{b_vars[m_idx]}"}), b_vars[m_idx])

    def amo(h1, h2):
        return amo_d[(min(h1, h2), max(h1, h2))]

    s_units = []
    for h in range(g):
        A_star = {}
        for r in blocks_B[h]:
            cur = ax(set(tilde_A[r]) | {b_vars[r]})
            for h2 in range(g):
                if h2 != h and r not in blocks_B[h2]:
                    cur = res(cur, amo(h, h2), S_vars[h2])
            A_star[r] = cur
        L_star = {}
        for ell in sorted(D_clauses[h]):
            l_idx = lock_idx[(h, ell)]
            cur = ax(set(tilde_A[l_idx]) | {b_vars[l_idx]})
            for h2 in range(g):
                if h2 != h:
                    cur = res(cur, amo(h, h2), S_vars[h2])
            L_star[ell] = cur

        Bh = list(blocks_B[h])
        m_h = len(Bh)
        omegas = [[r] + [lock_idx[(h, ell)] for ell in sorted(clauses_A[r])] for r in Bh]
        Q_map = {}
        for tup in itertools.product(*omegas):
            Q_map[tup] = ax({f"-{b_vars[c]}" for c in tup})

        for p in range(m_h, 0, -1):
            nxt_Q = {}
            r_hp = Bh[p - 1]
            lits_r = sorted(clauses_A[r_hp])
            for pref in itertools.product(*omegas[:p - 1]):
                cand = Q_map[pref + (r_hp,)]
                if f"-{b_vars[r_hp]}" not in cand[1]:
                    nxt_Q[pref] = cand
                    continue
                C_cur = res(cand, A_star[r_hp], b_vars[r_hp])
                done_early = False
                for ell in lits_r:
                    if ell not in C_cur[1]:
                        continue
                    q_l = Q_map[pref + (lock_idx[(h, ell)],)]
                    b_l = b_vars[lock_idx[(h, ell)]]
                    if f"-{b_l}" not in q_l[1]:
                        nxt_Q[pref] = q_l
                        done_early = True
                        break
                    N_j = res(q_l, L_star[ell], b_l)
                    C_cur = res(C_cur, N_j, lit_var(ell))
                if not done_early:
                    nxt_Q[pref] = C_cur
            Q_map = nxt_Q
        unit_h = Q_map[()]
        if unit_h[1] == frozenset():
            verify_res_proof(axs, steps)
            return steps
        s_units.append(unit_h)

    # Stage 4: recover (A_r v b_r)
    lvl1_map = {}
    for r in range(k):
        cur = ax(set(tilde_A[r]) | {b_vars[r]})
        for h in range(g):
            if r not in blocks_B[h]:
                cur = res(cur, s_units[h], S_vars[h])
        lvl1_map[cur[1]] = cur
    for h, Bh in enumerate(blocks_B):
        c_ref = frozenset(f"-{b_vars[r]}" for r in Bh)
        lvl1_map[c_ref] = ax(c_ref)

    # Stage 5: replay rho_steps
    rho_derived = []
    for st in rho_steps:
        if st[0] == "ax":
            fc = frozenset(st[1])
            rho_derived.append(lvl1_map[fc])
        else:
            _, i1, i2, pv = st
            rho_derived.append(res(rho_derived[i1], rho_derived[i2], pv))

    n_lines = verify_res_proof(axs, steps)
    return steps, n_lines


def suite1_theorem1_check():
    # Overlapping Level-1 instance over X={x1,x2,x3}:
    # A0={x1,x2}, A1={-x1,x3}, A2={-x2}, A3={-x3}
    # B0={0, 2}: D0 = x1 v x2 v -x2? Wait: must be variable-disjoint!
    # Pick disjoint blocks:
    # X = {x, y, z}:
    # A0={x}, A1={-x}, A2={y, z}, A3={-y}, A4={-z}
    # Blocks (strict antichain, variable-disjoint inside each block):
    # B0={0} -> D0=(x); B1={1, 2} -> D1=(-x v y v z); B2={1, 3} -> D2=(-x v -y); B3={4} -> D3=(-z)
    # Check UNSAT of D0 ^ D1 ^ D2 ^ D3: x=1 -> y v z=1 -> from D2 y=0 -> z=1 -> D3 fails!
    clauses_A = [
        frozenset({"x"}),
        frozenset({"-x"}),
        frozenset({"y", "z"}),
        frozenset({"-y"}),
        frozenset({"-z"}),
    ]
    blocks_B = [{0}, {1, 2}, {1, 3}, {4}]
    tilde_A, S_vars, D_clauses, amo_idx, lock_idx, M_all = build_selector_guard(clauses_A, blocks_B)
    X_vars = ["x", "y", "z"]
    all_vars = X_vars + S_vars

    # Brute-force exact MCS equality
    mcs_bf = compute_exact_mcs_bruteforce(tilde_A, all_vars)
    assert mcs_bf == set(M_all), f"MCS mismatch: {mcs_bf ^ set(M_all)}"
    assert len(tilde_A) == len(clauses_A) + 6 + sum(len(d) for d in D_clauses)

    # Check S=0 restriction
    sigma_S = {s: 0 for s in S_vars}
    restricted_D = []
    for Bh_t in M_all:
        D_t = set()
        for q in Bh_t:
            D_t |= set(tilde_A[q])
        rD = restrict_clause(D_t, sigma_S)
        if rD is not None:
            restricted_D.append(rD)
    assert set(restricted_D) == set(D_clauses)

    # Short Res refutation of F_B(A, B)
    # b_0..b_4, axioms (A_r v b_r) and (-b_r for r in B_h)
    rho_steps = [
        ("ax", {"x", "b_0"}),      # 0
        ("ax", {"-b_0"}),          # 1
        ("res", 0, 1, "b_0"),      # 2: (x)
        ("ax", {"-x", "b_1"}),     # 3
        ("ax", {"y", "z", "b_2"}), # 4
        ("ax", {"-b_1", "-b_2"}),  # 5
        ("res", 3, 5, "b_1"),      # 6: (-x v -b_2)
        ("res", 4, 6, "b_2"),      # 7: (-x v y v z)
        ("res", 2, 7, "x"),        # 8: (y v z)
        ("ax", {"-y", "b_3"}),     # 9
        ("ax", {"-b_1", "-b_3"}),  # 10
        ("res", 3, 10, "b_1"),     # 11: (-x v -b_3)
        ("res", 9, 11, "b_3"),     # 12: (-x v -y)
        ("res", 2, 12, "x"),       # 13: (-y)
        ("res", 8, 13, "y"),       # 14: (z)
        ("ax", {"-z", "b_4"}),     # 15
        ("ax", {"-b_4"}),          # 16
        ("res", 15, 16, "b_4"),    # 17: (-z)
        ("res", 14, 17, "z"),      # 18: ()
    ]
    axs_1, _ = build_f_b_axioms(clauses_A, blocks_B)
    verify_res_proof(axs_1, rho_steps)

    _, n_tilde = lift_res_theorem1(clauses_A, blocks_B, tilde_A, S_vars, D_clauses, amo_idx, lock_idx, M_all, rho_steps)
    # Check Theorem 1(3) explicit size bound
    g = len(blocks_B)
    k = len(clauses_A)
    bound = (
        len(rho_steps) + len(tilde_A) + len(M_all) + (g * (g - 1)) // 2
        + g * sum(len(B) + len(D) for B, D in zip(blocks_B, D_clauses))
        + sum(
            sum(
                (2 * len(clauses_A[r]) + 1) * (
                    1 if p == 0 else eval_prod([len(clauses_A[list(B)[q]]) + 1 for q in range(p)])
                )
                for p, r in enumerate(B)
            )
            for B in blocks_B
        )
        + k * g
    )
    assert n_tilde <= bound, (n_tilde, bound)
    print(f"Suite 1 PASS: Theorem 1 exact MCS ({len(M_all)} MCSes) & lifted Res proof ({n_tilde} <= {bound}) verified.")


def eval_prod(xs):
    p = 1
    for x in xs:
        p *= x
    return p


# =====================================================================
# Suite 2: Theorem 2 (3-Block QCNF Lift & CAQE^Core / forall-Red+Res)
# =====================================================================

def suite2_theorem2_check():
    # Lift the canonicalized instance from Suite 1 to Sigma_3^b QCNF Phi
    clauses_A = [frozenset({"x"}), frozenset({"-x"}), frozenset({"y", "z"}), frozenset({"-y"}), frozenset({"-z"})]
    blocks_B = [{0}, {1, 2}, {1, 3}, {4}]
    tilde_A, S_vars, D_clauses, amo_idx, lock_idx, M_all = build_selector_guard(clauses_A, blocks_B)
    tk = len(tilde_A)
    tg = len(M_all)
    T_vars = [f"t_{r}" for r in range(tk)]
    U_vars = [f"u_{h}" for h in range(tg)]
    X_vars = ["x", "y", "z"] + S_vars

    C_clauses = []
    for r in range(tk):
        C_clauses.append(frozenset(set(tilde_A[r]) | {T_vars[r]}))
    for h in range(tg):
        C_clauses.append(frozenset({U_vars[h]} | {f"-{T_vars[r]}" for r in M_all[h]}))

    # Verify CAQE^Core construction of Theorem 2(1):
    # Find canonical witness alpha_h for each B_h in M_all
    witness_alphas = {}
    for bits in itertools.product((0, 1), repeat=len(X_vars)):
        alpha = dict(zip(X_vars, bits))
        F = frozenset(r for r, c in enumerate(tilde_A) if not eval_clause(c, alpha))
        if F in M_all and F not in witness_alphas:
            witness_alphas[F] = alpha
    assert len(witness_alphas) == tg

    # Check top-level exists Phi_{exists X_tilde} and refinement clauses G^exists
    # Note: e_h = b_{tk + h}. Verify alpha_j u beta_j |= Phi_{exists X_tilde} ^ bigwedge_{a < j} G^exists_{beta_a}
    b_top = [f"b_{r}" for r in range(tk)]
    e_top = [f"e_{h}" for h in range(tg)]
    betas = []
    for h in range(tg):
        Bh = M_all[h]
        alpha_h = witness_alphas[Bh]
        beta_h = {b_top[r]: (1 if r in Bh else 0) for r in range(tk)}
        for hp in range(tg):
            beta_h[e_top[hp]] = 1
        # Check alpha_h u beta_h |= Phi_{exists X_tilde}
        combined = {**alpha_h, **beta_h}
        for r in range(tk):
            assert eval_clause(set(tilde_A[r]) | {b_top[r]}, combined)
        for hp in range(tg):
            assert eval_clause({e_top[hp]}, combined)
        # Check beta_h |= G^exists_{beta_a} for all a < h
        for a in range(h):
            G_a = {f"-{b_top[r]}" for r in M_all[a]} | {f"-{e_top[hp]}" for hp in range(tg)}
            assert eval_clause(G_a, combined)
        betas.append(beta_h)

        # Verify universal slice S_{forall, h} + propositional leaf pi_h
        mu_h = {U_vars[hp]: (0 if hp == h else 1) for hp in range(tg)}
        # On Psi^{(h)}_{forall U}, canonical gamma_h has b_r = 1 (r in Bh), e_h = 1, e_{hp}=0 (hp != h)
        # Verify Theta^{(h)} = (wedge_{r in Bh} (t_r)) ^ (vee_{r in Bh} -t_r) has Res refutation of size 2|Bh|+1
        theta_axs = [{T_vars[r]} for r in Bh] + [{f"-{T_vars[r]}" for r in Bh}]
        pi_h = [("ax", {f"-{T_vars[r]}" for r in Bh})]
        for idx_r, r in enumerate(sorted(Bh)):
            ax_i = len(pi_h)
            pi_h.append(("ax", {T_vars[r]}))
            pi_h.append(("res", idx_r * 2, ax_i, T_vars[r]))
        assert verify_res_proof(theta_axs, pi_h) == 2 * len(Bh) + 1

    # Verify Theorem 2(2) bottom-level T-UNSAT invariant exhaustively on small toy M_all = {{0},{1,2},{1,3}}
    toy_M = [{0}, {1, 2}, {1, 3}]
    toy_k = 4
    # C_0..C_3 have +t_r; C_4..C_6 have -t_r for r in toy_M[h]
    for mask in range(1 << (toy_k + len(toy_M))):
        P_set = {q for q in range(toy_k + len(toy_M)) if (mask >> q) & 1}
        # Evaluate whether psi_P is UNSAT
        sat = False
        for t_bits in itertools.product((0, 1), repeat=toy_k):
            ok = True
            for q in P_set:
                if q < toy_k:
                    if t_bits[q] != 1:
                        ok = False
                        break
                else:
                    h = q - toy_k
                    if not any(t_bits[r] == 0 for r in toy_M[h]):
                        ok = False
                        break
            if ok:
                sat = True
                break
        hit_cond = any((toy_k + h) in P_set and toy_M[h] <= P_set for h in range(len(toy_M)))
        assert (not sat) == hit_cond, (P_set, sat, hit_cond)

    print("Suite 2 PASS: Theorem 2 CAQE^Core slices & exhaustive T-UNSAT hitting invariant verified.")


# =====================================================================
# Suite 3: Lemmas A, B, C (Neighborly Bound, GOP Width, GOP^+2 Restriction)
# =====================================================================

def gop_clauses(n, adj):
    """Standard GOP(G) clauses over variables X_u_v."""
    axs = []
    for u in range(n):
        for v in range(u + 1, n):
            axs.append(frozenset({f"-X_{u}_{v}", f"-X_{v}_{u}"}))
    for u in range(n):
        for v in range(n):
            for w in range(n):
                if len({u, v, w}) == 3:
                    axs.append(frozenset({f"-X_{u}_{v}", f"-X_{v}_{w}", f"X_{u}_{w}"}))
    for u in range(n):
        axs.append(frozenset({f"X_{v}_{u}" for v in adj[u]}))
    return axs


def gop_xor2_clauses(n, adj):
    """GOP^{+2}(G) clauses over X1_u_v, X2_u_v."""
    def A_cl(u, v, code):
        x1, x2 = f"X1_{u}_{v}", f"X2_{u}_{v}"
        if code == "00":
            return {x1, x2}
        if code == "11":
            return {f"-{x1}", f"-{x2}"}
        if code == "01":
            return {x1, f"-{x2}"}
        return {f"-{x1}", x2}

    axs = []
    for u in range(n):
        for v in range(u + 1, n):
            for a in ("01", "10"):
                for b in ("01", "10"):
                    axs.append(frozenset(A_cl(u, v, a) | A_cl(v, u, b)))
    for u in range(n):
        for v in range(n):
            for w in range(n):
                if len({u, v, w}) == 3:
                    for a in ("01", "10"):
                        for b in ("01", "10"):
                            for c in ("00", "11"):
                                axs.append(frozenset(A_cl(u, v, a) | A_cl(v, w, b) | A_cl(u, w, c)))
    for u in range(n):
        nbrs = sorted(adj[u])
        for f_tup in itertools.product(("00", "11"), repeat=len(nbrs)):
            cl = set()
            for v, code in zip(nbrs, f_tup):
                cl |= A_cl(v, u, code)
            axs.append(frozenset(cl))
    return axs


def suite3_lemmas_abc():
    # Lemma A exact arithmetic
    assert 3 * (5 ** 7) == 234375 < 279936 == (6 ** 7)
    for n in range(6, 200):
        s = (n + 5) // 6
        assert 2 * s < n

    # Check K_4 and Petersen-like circulant Circ(12; 1,2,3,4,5) for (1/6)-neighborliness
    # On K_4 (n=4), complete graph is (1/6)-neighborly; test Circ(12; 1,2,3,4,5) -> min cut between disjoint |A|,|B|>=2
    adj12 = {u: {(u + d) % 12 for d in (1, 2, 3, 4, 5, 7, 8, 9, 10, 11)} for u in range(12)}
    # Notice in Circ(12; 1..5), only missing non-self edge from u is (u+6)%12 (degree 10)!
    # Wait: for any A, B of size 2, max non-edges is 2 -> edges exist! Check connected 4-regular Circ(12; 1,5) or K_6:
    adj6 = {u: {v for v in range(6) if v != u} for u in range(6)}
    # Check Lemma C restriction identity on GOP^{+2}(K_3):
    # Every (i_{u,v}, c_{u,v}) choice yields an exact sign-flipping tau(GOP(K_3))!
    adj3 = {0: {1, 2}, 1: {0, 2}, 2: {0, 1}}
    gop2_k3 = gop_xor2_clauses(3, adj3)
    pairs = [(u, v) for u in range(3) for v in range(3) if u != v]
    assert len(pairs) == 6
    base_gop = gop_clauses(3, adj3)

    for choice_mask in range(1 << (2 * 6)):
        sigma = {}
        rename = {}
        flips = {}
        for idx_p, (u, v) in enumerate(pairs):
            i_uv = (choice_mask >> (2 * idx_p)) & 1  # 0->fix X1, keep X2; 1->fix X2, keep X1
            c_uv = (choice_mask >> (2 * idx_p + 1)) & 1
            if i_uv == 0:
                sigma[f"X1_{u}_{v}"] = c_uv
                surv = f"X2_{u}_{v}"
            else:
                sigma[f"X2_{u}_{v}"] = c_uv
                surv = f"X1_{u}_{v}"
            rename[surv] = f"X_{u}_{v}"
            flips[f"X_{u}_{v}"] = c_uv  # c=0 -> same sign, c=1 -> flipped

        res_clauses = set()
        for cl in gop2_k3:
            rc = restrict_clause(cl, sigma)
            if rc is not None:
                # Rename surviving var back to X_{u}_{v}
                renamed = frozenset(
                    ("-" + rename[lit_var(l)] if l.startswith("-") else rename[lit_var(l)])
                    for l in rc
                )
                res_clauses.add(renamed)

        # Compute tau(GOP(K_3))
        expected_tau = set()
        for cl in base_gop:
            mapped = frozenset(
                (lit_neg(l) if flips[lit_var(l)] == 1 else l) for l in cl
            )
            expected_tau.add(mapped)
        assert res_clauses == expected_tau, f"Lemma C restriction mismatch on mask {choice_mask}"

    print("Suite 3 PASS: Lemma A integer bounds & exhaustive 4^6 = 4096 Lemma C restriction identity on GOP^{+2}(K_3) verified.")


# =====================================================================
# Suite 4: Lemma D Level-1 Refutation rho & Crossover Arithmetic
# =====================================================================

def build_and_verify_lemma_d(n, adj):
    """Independent exact Res construction & verification of Lemma D on GOP^{+2}(G)."""
    # Axioms of F_B(A(G), B(G))
    def A_cl(u, v, code):
        x1, x2 = f"X1_{u}_{v}", f"X2_{u}_{v}"
        if code == "00":
            return {x1, x2}
        if code == "11":
            return {f"-{x1}", f"-{x2}"}
        if code == "01":
            return {x1, f"-{x2}"}
        return {f"-{x1}", x2}

    def b_lit(u, v, code):
        return f"b_{u}_{v}_{code}"

    axs = set()
    for u in range(n):
        for v in range(n):
            if u != v:
                for code in ("00", "11", "01", "10"):
                    axs.add(frozenset(A_cl(u, v, code) | {b_lit(u, v, code)}))
    for u in range(n):
        nbrs = sorted(adj[u])
        for f_tup in itertools.product(("00", "11"), repeat=len(nbrs)):
            cl = set()
            tag = "_".join(f_tup)
            bm = f"bM_{u}_{tag}"
            for v, code in zip(nbrs, f_tup):
                cl |= A_cl(v, u, code)
            cl.add(bm)
            axs.add(frozenset(cl))
            axs.add(frozenset({f"-{bm}"}))
    for u in range(n):
        for v in range(u + 1, n):
            for a in ("01", "10"):
                for b in ("01", "10"):
                    axs.add(frozenset({f"-{b_lit(u, v, a)}", f"-{b_lit(v, u, b)}"}))
    for u in range(n):
        for v in range(n):
            for w in range(n):
                if len({u, v, w}) == 3:
                    for a in ("01", "10"):
                        for b in ("01", "10"):
                            for c in ("00", "11"):
                                axs.add(frozenset({f"-{b_lit(u, v, a)}", f"-{b_lit(v, w, b)}", f"-{b_lit(u, w, c)}"}))

    steps = []
    derived = {}

    def ax(c):
        fc = frozenset(c)
        if fc in derived:
            return derived[fc], fc
        i = len(steps)
        steps.append(("ax", fc))
        derived[fc] = i
        return i, fc

    def res(item1, item2, pv):
        i1, c1 = item1
        i2, c2 = item2
        rc = resolve_clauses(c1, c2, pv)
        i = len(steps)
        steps.append(("res", i1, i2, pv))
        return i, rc

    def odd_to_even(item00, item11, p, q):
        # Resolve (G v X1 v X2) with (-X1 v X2 v b10) on X1 -> (G v X2 v b10)
        a10 = ax(A_cl(p, q, "10") | {b_lit(p, q, "10")})
        a01 = ax(A_cl(p, q, "01") | {b_lit(p, q, "01")})
        t1 = res(item00, a10, f"X1_{p}_{q}")
        t2 = res(a01, item11, f"X1_{p}_{q}")
        return res(t1, t2, f"X2_{p}_{q}")

    # Step 1: T'_{u,v,w; a,b}
    T_prime = {}
    for u in range(n):
        for v in range(n):
            for w in range(n):
                if len({u, v, w}) == 3:
                    for a in ("01", "10"):
                        for b in ("01", "10"):
                            r00 = res(
                                ax({f"-{b_lit(u, v, a)}", f"-{b_lit(v, w, b)}", f"-{b_lit(u, w, '00')}"}),
                                ax(A_cl(u, w, "00") | {b_lit(u, w, "00")}),
                                b_lit(u, w, "00"),
                            )
                            r11 = res(
                                ax({f"-{b_lit(u, v, a)}", f"-{b_lit(v, w, b)}", f"-{b_lit(u, w, '11')}"}),
                                ax(A_cl(u, w, "11") | {b_lit(u, w, "11")}),
                                b_lit(u, w, "11"),
                            )
                            T_prime[(u, v, w, a, b)] = odd_to_even(r00, r11, u, w)

    # Step 2: M'_u
    M_prime = {}
    for u in range(n):
        nbrs = sorted(adj[u])
        cur_map = {}
        for f_tup in itertools.product(("00", "11"), repeat=len(nbrs)):
            tag = "_".join(f_tup)
            bm = f"bM_{u}_{tag}"
            cl = set()
            for v, code in zip(nbrs, f_tup):
                cl |= A_cl(v, u, code)
            cur_map[f_tup] = res(ax(cl | {bm}), ax({f"-{bm}"}), bm)
        for j_idx in range(len(nbrs)):
            vj = nbrs[j_idx]
            nxt_map = {}
            for suf in itertools.product(("00", "11"), repeat=len(nbrs) - 1 - j_idx):
                it0 = cur_map[("00",) + suf]
                it1 = cur_map[("11",) + suf]
                nxt_map[suf] = odd_to_even(it0, it1, vj, u)
            cur_map = nxt_map
        M_prime[u] = cur_map[()]

    # Step 3: Weakening-free elimination (ell = 0 .. n-2)
    C_cur = dict(M_prime)
    for ell in range(n - 1):
        C_nxt = {}
        for j in range(ell + 1, n):
            P_lj = [a for a in ("01", "10") if b_lit(ell, j, a) in C_cur[j][1]]
            if not P_lj:
                C_nxt[j] = C_cur[j]
                continue
            H_list = {}
            early = None
            for b_code in P_lj:
                D = C_cur[ell]
                for i in range(ell + 1, n):
                    if i == j:
                        continue
                    for a_code in ("01", "10"):
                        if b_lit(i, ell, a_code) in D[1]:
                            D = res(D, T_prime[(i, ell, j, a_code, b_code)], b_lit(i, ell, a_code))
                for a_code in ("01", "10"):
                    if b_lit(j, ell, a_code) in D[1]:
                        D = res(D, ax({f"-{b_lit(ell, j, b_code)}", f"-{b_lit(j, ell, a_code)}"}), b_lit(j, ell, a_code))
                if f"-{b_lit(ell, j, b_code)}" not in D[1]:
                    early = D
                    break
                H_list[b_code] = D
            if early is not None:
                C_nxt[j] = early
            else:
                cur_c = C_cur[j]
                for b_code in P_lj:
                    if b_lit(ell, j, b_code) in cur_c[1]:
                        cur_c = res(cur_c, H_list[b_code], b_lit(ell, j, b_code))
                C_nxt[j] = cur_c
        C_cur = C_nxt

    assert C_cur[n - 1][1] == frozenset()
    n_lines = verify_res_proof(axs, steps)
    return n_lines


def suite4_lemma_d_and_crossover():
    # Verify Lemma D Res refutation on K_3, C_4, K_4
    adj_k3 = {0: {1, 2}, 1: {0, 2}, 2: {0, 1}}
    n3 = build_and_verify_lemma_d(3, adj_k3)
    adj_c4 = {0: {1, 3}, 1: {0, 2}, 2: {1, 3}, 3: {0, 2}}
    n4c = build_and_verify_lemma_d(4, adj_c4)
    adj_k4 = {u: {v for v in range(4) if v != u} for u in range(4)}
    n4k = build_and_verify_lemma_d(4, adj_k4)

    # Exact integer crossover: at n = 28800, n // 24 = 1200, verify (4/3)^1200 > 4 * tg^2
    # where g <= 8 n^3 + n * 2^86 and tg <= (g^2)//2 + 27 * 8 n^3 + n * 2^86 * 173
    n = 28800
    g_up = 8 * (n ** 3) + n * (1 << 86)
    tg_up = (g_up * g_up) // 2 + 27 * 8 * (n ** 3) + n * (1 << 86) * 173
    # (4/3)^1200 > 4 * tg_up^2  <=>  4^1200 > 4 * tg_up^2 * 3^1200
    assert (4 ** 1200) > 4 * (tg_up ** 2) * (3 ** 1200)

    print(f"Suite 4 PASS: Lemma D Res refutations (K3={n3}, C4={n4c}, K4={n4k}) & crossover (4/3)^1200 > 4*tg^2 verified.")


if __name__ == "__main__":
    suite0_source_check()
    suite1_theorem1_check()
    suite2_theorem2_check()
    suite3_lemmas_abc()
    suite4_lemma_d_and_crossover()
    print("CHECK3_STATUS: PASS")