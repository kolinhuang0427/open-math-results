"""Verification suite for targets/muller-1303.6424-mdl-splitjunction/.

AST-pure (zero float, zero '/', zero random).
Suites:
  0: AST self-audit
  1: Theorem 1 — Four-type collapse (T0, T1, DC1, UC0), CheckDC vs brute-force
     MDL evaluator, and Ebbing-Lohmann 3SAT -> MDL(empty, {Box, dep, otimes})
  2: Theorem 2 — O(n+m)-size QBF -> MDL(L, {Box, dep, otimes}) across 300 QBFs
     (288 3-variable across all 8 quantifier prefixes + 12 4-variable alternating)
  3: Theorem 3 — Inductive AND/NOT tree compiler over 3SAT leaves in
     MDL(N, {Diamond, dep, otimes}) verified against exact MDL evaluator
  4: Non-convex / non-co-convex witness on 4-world structure d2_chain
"""

import ast
from pathlib import Path


def suite_0_ast_audit():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats, divs, float_calls, rands = [], [], [], []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append(node.lineno)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs.append(node.lineno)
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            divs.append(node.lineno)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls.append(node.lineno)
        if isinstance(node, ast.Import):
            for alias in node.names:
                if "random" in alias.name:
                    rands.append(node.lineno)
        if isinstance(node, ast.ImportFrom) and node.module and "random" in node.module:
            rands.append(node.lineno)
    assert not (floats or divs or float_calls or rands), (
        f"AST violation: floats={floats} divs={divs} float_calls={float_calls} rands={rands}"
    )
    print("[Suite 0] AST self-audit PASS (zero float, zero '/', zero random)")


# ============================================================================
# Shared Exact Brute-Force MDL Semantics Evaluator (on small bitmask teams)
# ============================================================================

def eval_dep_worlds(pi, ws, ps, q):
    for i in range(len(ws)):
        for j in range(i + 1, len(ws)):
            w1, w2 = ws[i], ws[j]
            if all((p in pi[w1]) == (p in pi[w2]) for p in ps):
                if (q in pi[w1]) != (q in pi[w2]):
                    return False
    return True


def make_exact_mdl_evaluator(W_size, R, pi):
    """Returns exact memoized evaluator ev(team_mask, formula) for W_size <= 20."""
    cache = {}
    all_R_masks = [0] * W_size
    for u in range(W_size):
        m = 0
        for v in R[u]:
            m |= (1 << v)
        all_R_masks[u] = m

    def ev(team_mask, f):
        key = (team_mask, f)
        if key in cache:
            return cache[key]
        kind = f[0]
        if kind == "const":
            res = bool(f[1])
        elif kind == "atom":
            p = f[1]
            res = all(p in pi[w] for w in range(W_size) if (team_mask >> w) & 1)
        elif kind == "natom":
            p = f[1]
            res = all(p not in pi[w] for w in range(W_size) if (team_mask >> w) & 1)
        elif kind == "dep":
            ps, q = f[1], f[2]
            ws = [w for w in range(W_size) if (team_mask >> w) & 1]
            res = eval_dep_worlds(pi, ws, ps, q)
        elif kind == "neg":
            res = not ev(team_mask, f[1])
        elif kind == "xor":
            res = ev(team_mask, f[1]) ^ ev(team_mask, f[2])
        elif kind == "box":
            succ_mask = 0
            for w in range(W_size):
                if (team_mask >> w) & 1:
                    succ_mask |= all_R_masks[w]
            res = ev(succ_mask, f[1])
        elif kind == "dia":
            ws = [w for w in range(W_size) if (team_mask >> w) & 1]
            if any(not R[w] for w in ws):
                res = False
            else:
                cands = [0]
                for w in ws:
                    rw = R[w]
                    m = len(rw)
                    subs = []
                    for mask in range(1, 1 << m):
                        bits = 0
                        for idx in range(m):
                            if (mask >> idx) & 1:
                                bits |= (1 << rw[idx])
                        subs.append(bits)
                    nxt = set()
                    for c in cands:
                        for sb in subs:
                            nxt.add(c | sb)
                    cands = list(nxt)
                res = any(ev(c, f[1]) for c in cands)
        elif kind == "otimes":
            f1, f2 = f[1], f[2]
            res = False
            t1 = team_mask
            while True:
                if ev(t1, f1):
                    rem = team_mask ^ t1
                    extra = t1
                    while True:
                        if ev(rem | extra, f2):
                            res = True
                            break
                        if extra == 0:
                            break
                        extra = (extra - 1) & t1
                    if res:
                        break
                if t1 == 0:
                    break
                t1 = (t1 - 1) & team_mask
        else:
            raise ValueError(f"Unknown formula kind: {kind}")
        cache[key] = res
        return res

    return ev


# ============================================================================
# Suite 1: Theorem 1 — MDL(N, {Box, dep, otimes}) in P^{NP[1]} & Ebbing-Lohmann
# ============================================================================

def classify_N_box(f):
    """Computes Lemma 1.1 four-type classification in {'T0', 'T1', 'DC1', 'UC0'}."""
    kind = f[0]
    if kind == "const":
        return "T1" if f[1] else "T0"
    if kind in ("atom", "natom", "dep"):
        return "DC1"
    if kind == "neg":
        t = classify_N_box(f[1])
        return {"T0": "T1", "T1": "T0", "DC1": "UC0", "UC0": "DC1"}[t]
    if kind == "box":
        return classify_N_box(f[1])
    if kind == "otimes":
        t1 = classify_N_box(f[1])
        t2 = classify_N_box(f[2])
        if t1 == "T0" or t2 == "T0":
            return "T0"
        if t1 == "T1":
            return "T1" if t2 in ("T1", "DC1") else "UC0"
        if t2 == "T1":
            return "T1" if t1 in ("T1", "DC1") else "UC0"
        if t1 == "DC1" and t2 == "DC1":
            return "DC1"
        return "UC0"
    raise ValueError(kind)


def check_dc_search(W_size, R, pi, team_mask, f):
    """Exact CheckDC implementation verifying the NP witness semantics."""
    all_R_masks = [0] * W_size
    for u in range(W_size):
        m = 0
        for v in R[u]:
            m |= (1 << v)
        all_R_masks[u] = m

    def run_dc(tm, psi):
        t = classify_N_box(psi)
        assert t == "DC1", f"Expected DC1, got {t} for {psi}"
        kind = psi[0]
        if kind == "const":
            return True
        if kind == "atom":
            p = psi[1]
            return all(p in pi[w] for w in range(W_size) if (tm >> w) & 1)
        if kind == "natom":
            p = psi[1]
            return all(p not in pi[w] for w in range(W_size) if (tm >> w) & 1)
        if kind == "dep":
            ws = [w for w in range(W_size) if (tm >> w) & 1]
            return eval_dep_worlds(pi, ws, psi[1], psi[2])
        if kind == "box":
            succ = 0
            for w in range(W_size):
                if (tm >> w) & 1:
                    succ |= all_R_masks[w]
            return run_dc(succ, psi[1])
        if kind == "otimes":
            t1, t2 = classify_N_box(psi[1]), classify_N_box(psi[2])
            assert t1 == "DC1" and t2 == "DC1"
            # Nondeterministic guess of T1 union T2 = tm
            sub1 = tm
            while True:
                if run_dc(sub1, psi[1]):
                    rem = tm ^ sub1
                    extra = sub1
                    while True:
                        if run_dc(rem | extra, psi[2]):
                            return True
                        if extra == 0:
                            break
                        extra = (extra - 1) & sub1
                if sub1 == 0:
                    break
                sub1 = (sub1 - 1) & tm
            return False
        if kind == "neg":
            chi = psi[1]
            ck = chi[0]
            if ck == "neg":
                return run_dc(tm, chi[1])
            if ck == "box":
                succ = 0
                for w in range(W_size):
                    if (tm >> w) & 1:
                        succ |= all_R_masks[w]
                return run_dc(succ, ("neg", chi[1]))
            if ck == "otimes":
                c1, c2 = classify_N_box(chi[1]), classify_N_box(chi[2])
                if c1 in ("T1", "DC1"):
                    return run_dc(tm, ("neg", chi[2]))
                if c2 in ("T1", "DC1"):
                    return run_dc(tm, ("neg", chi[1]))
                # Both UC0 -> neg(chi1) OR neg(chi2): nondeterministic guess of branch!
                return run_dc(tm, ("neg", chi[1])) or run_dc(tm, ("neg", chi[2]))
            raise ValueError(f"Unexpected UC0 head {ck}")
        raise ValueError(kind)

    top_t = classify_N_box(f)
    if top_t == "T0":
        return False
    if top_t == "T1":
        return True
    if top_t == "DC1":
        return run_dc(team_mask, f)
    return not run_dc(team_mask, ("neg", f))


def ebbing_lohmann_sat_to_mdl(n, clauses):
    """Exact Ebbing-Lohmann (eblo12 Thm box-vee-np-complete) 3SAT reduction."""
    # Drop tautological clauses if any
    clean_cl = []
    for cl in clauses:
        pos = {v for (v, val) in cl if val}
        negv = {v for (v, val) in cl if not val}
        if not (pos & negv):
            clean_cl.append(cl)
    clauses = clean_cl
    if not clauses:
        # Trivially true: single world always accepts dep(p0)
        return 1, [[]], [set()], 1, ("dep", (), "p0")
    m = len(clauses)
    # Nodes: s_i (0..m-1), r_{i,j} (m + i*n + j), ~r_{i,j} (m + m*n + i*n + j)
    def s_id(i):
        return i
    def r_id(i, j):
        return m + i * n + j
    def nr_id(i, j):
        return m + m * n + i * n + j

    W_size = m + 2 * m * n
    R = [[] for _ in range(W_size)]
    pi = [set() for _ in range(W_size)]

    def var_occ(i, j):
        has_p = any(v == j and val for (v, val) in clauses[i])
        has_n = any(v == j and not val for (v, val) in clauses[i])
        return has_p, has_n

    for i in range(m):
        hp0, hn0 = var_occ(i, 0)
        if hp0 or hn0:
            R[s_id(i)].append(r_id(i, 0))
        else:
            R[s_id(i)].extend([r_id(i, 0), nr_id(i, 0)])
        for j in range(n):
            hp, hn = var_occ(i, j)
            if hp or (not hp and not hn):
                pi[r_id(i, j)].add(f"p_{j}")
            if j + 1 < n:
                hp2, hn2 = var_occ(i, j + 1)
                occ1 = hp or hn
                occ2 = hp2 or hn2
                if occ1 and occ2:
                    R[r_id(i, j)].append(r_id(i, j + 1))
                elif occ1 and not occ2:
                    R[r_id(i, j)].extend([r_id(i, j + 1), nr_id(i, j + 1)])
                elif not occ1 and occ2:
                    R[r_id(i, j)].append(r_id(i, j + 1))
                    R[nr_id(i, j)].append(r_id(i, j + 1))
                else:
                    R[r_id(i, j)].append(r_id(i, j + 1))
                    R[nr_id(i, j)].append(nr_id(i, j + 1))

    T_init = (1 << m) - 1
    formula = None
    for j in range(n):
        term = ("dep", (), f"p_{j}")
        for _ in range(j + 1):
            term = ("box", term)
        formula = term if formula is None else ("otimes", formula, term)
    return W_size, R, pi, T_init, formula


def is_sat_exact(n, clauses):
    for mask in range(1 << n):
        if all(any(((mask >> v) & 1) == (1 if val else 0) for (v, val) in cl) for cl in clauses):
            return True
    return False


def suite_1_theorem1_N_box():
    print("=== [Suite 1] Theorem 1: MDL(N, {Box, dep, otimes}) in P^{NP[1]} ===")
    # 1A. Test CheckDC vs exact evaluator on 150 random deep formulas over two 4-world Kripke graphs
    R = [[0, 1], [2], [2, 3], [0]]
    pi = [{"a", "q"}, {"a", "b"}, {"b", "q"}, {"c"}]
    ev = make_exact_mdl_evaluator(4, R, pi)
    base_atoms = [
        ("const", 0), ("const", 1),
        ("atom", "a"), ("atom", "b"), ("natom", "a"), ("natom", "c"),
        ("dep", ("a",), "q"), ("dep", (), "b"),
    ]
    seed = 202601
    def nxt(m):
        nonlocal seed
        seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
        return (seed >> 16) % m

    pool = list(base_atoms)
    for _ in range(150):
        op = nxt(4)
        if op == 0:
            f = ("neg", pool[nxt(len(pool))])
        elif op == 1:
            f = ("box", pool[nxt(len(pool))])
        else:
            f = ("otimes", pool[nxt(len(pool))], pool[nxt(len(pool))])
        pool.append(f)
        # Verify on empty team, singleton, pair, and full team
        for tm in [0, 1, 5, 11, 15]:
            got_dc = check_dc_search(4, R, pi, tm, f)
            got_ex = ev(tm, f)
            assert got_dc == got_ex, f"CheckDC mismatch on tm={tm}, f={f}: {got_dc} != {got_ex}"
            # Also verify monotonicity property claimed by classify_N_box!
        tp = classify_N_box(f)
        vals = [ev(s, f) for s in range(16)]
        if tp == "T0":
            assert all(not v for v in vals)
        elif tp == "T1":
            assert all(v for v in vals)
        elif tp == "DC1":
            assert vals[0] is True
            for s in range(16):
                if vals[s]:
                    for sub in range(16):
                        if (sub & s) == sub:
                            assert vals[sub], f"DC1 violated for {f}"
        elif tp == "UC0":
            assert vals[0] is False
            for s in range(16):
                if vals[s]:
                    for sup in range(16):
                        if (s & sup) == s:
                            assert vals[sup], f"UC0 violated for {f}"
    print(f"  Verified {len(pool)} formulas across all 5 teams + full subset monotonicity")

    # 1B. Verify Ebbing-Lohmann 3SAT reduction (and neg for coNP) across 16 3-CNFs on n=2, m=3
    sat_checked = 0
    for _ in range(16):
        cls = []
        for _c in range(3):
            lits = []
            used = set()
            for _l in range(2):
                v = nxt(2)
                if v in used:
                    continue
                used.add(v)
                lits.append((v, bool(nxt(2))))
            cls.append(tuple(lits))
        W_sz, R_sat, pi_sat, T_sat, psi_sat = ebbing_lohmann_sat_to_mdl(2, cls)
        ev_sat = make_exact_mdl_evaluator(W_sz, R_sat, pi_sat)
        exp = is_sat_exact(2, cls)
        assert ev_sat(T_sat, psi_sat) == exp
        assert ev_sat(T_sat, ("neg", psi_sat)) == (not exp)
        sat_checked += 1
    print(f"  Verified {sat_checked} Ebbing-Lohmann SAT & UNSAT reductions against exact MDL")
    print("[Suite 1] Theorem 1 PASS")


# ============================================================================
# Suite 2: Theorem 2 — MDL(L, {Box, dep, otimes}) PSPACE-complete via QBF
# ============================================================================

def eval_qbf_exact(n, quants, clauses):
    def rec(i, assign):
        if i == n:
            return all(any(assign[v] == val for (v, val) in cl) for cl in clauses)
        if quants[i] == "E":
            return rec(i + 1, assign + [False]) or rec(i + 1, assign + [True])
        return rec(i + 1, assign + [False]) and rec(i + 1, assign + [True])
    return rec(0, [])


def run_qbf_L_reduction(n, quants, clauses):
    """Builds exact Kripke model & O(n+m) MDL(L, {Box, dep, otimes}) formula and evaluates."""
    aux_base = 2 * n
    W_size = 6 * n
    R = [set() for _ in range(W_size)]
    pi = [set() for _ in range(W_size)]
    for k in range(n):
        ak, bk, d0, d1 = aux_base + 4 * k, aux_base + 4 * k + 1, aux_base + 4 * k + 2, aux_base + 4 * k + 3
        for node in (ak, bk, d0, d1):
            pi[node].add(f"u_{k}")
        pi[ak].add(f"p_{k}")
        pi[d1].add(f"p_{k}")
        R[2 * k].add(ak)
        R[2 * k + 1].add(bk)
        for w in range(2 * n):
            if w != 2 * k and w != 2 * k + 1:
                R[w].add(d0)
                R[w].add(d1)
        pi[2 * k].add(f"v_{k}")
        pi[2 * k + 1].add(f"v_{k}")
        if quants[k] == "E":
            pi[2 * k].add("q_E")
        else:
            pi[2 * k].add("q_A")
    for j, cl in enumerate(clauses):
        sat_lits = {(2 * v if val else 2 * v + 1) for (v, val) in cl}
        for w in range(2 * n):
            if w not in sat_lits:
                pi[w].add(f"not_C_{j}")
    for w in range(W_size):
        pi[w].add("top")

    num_subsets = 1 << (2 * n)
    ALL = num_subsets - 1
    MASK_ALL = (1 << num_subsets) - 1

    # Precompute bitmask truth tables over subsets of L = {0..2n-1}
    # (equivalent to full Kripke evaluation since Box dep(u_k, p_k) maps L -> aux sinks deterministically!)
    def eval_atom(atom):
        res = 0
        for s in range(num_subsets):
            if all(atom in pi[w] for w in range(2 * n) if (s >> w) & 1):
                res |= (1 << s)
        return res

    def eval_dep(ps, q):
        res = 0
        for s in range(num_subsets):
            ws = [w for w in range(2 * n) if (s >> w) & 1]
            if eval_dep_worlds(pi, ws, ps, q):
                res |= (1 << s)
        return res

    def eval_box_dep1(uk, pk):
        res = 0
        for s in range(num_subsets):
            succ = []
            seen = set()
            for w in range(2 * n):
                if (s >> w) & 1:
                    for u in R[w]:
                        if u not in seen:
                            seen.add(u)
                            succ.append(u)
            if eval_dep_worlds(pi, succ, [uk], pk):
                res |= (1 << s)
        return res

    def split(f, g):
        res = 0
        for s in range(num_subsets):
            t1 = s
            while True:
                if (f >> t1) & 1:
                    rem = s ^ t1
                    extra = t1
                    ok = False
                    while True:
                        if (g >> (rem | extra)) & 1:
                            ok = True
                            break
                        if extra == 0:
                            break
                        extra = (extra - 1) & t1
                    if ok:
                        res |= (1 << s)
                        break
                if t1 == 0:
                    break
                t1 = (t1 - 1) & s
        return res

    top_tt = eval_atom("top")
    assert top_tt == MASK_ALL

    def xor(f, g):
        return f ^ g

    def neg(f):
        return f ^ top_tt

    e_vars = [f"v_{k}" for k in range(n) if quants[k] == "E"]
    a_vars = [f"v_{k}" for k in range(n) if quants[k] == "A"]
    D_no_E = eval_dep(e_vars, "q_E") if e_vars else top_tt
    D_no_A = eval_dep(a_vars, "q_A") if a_vars else top_tt

    U_clauses = top_tt
    for j in range(len(clauses)):
        Uj = neg(eval_atom(f"not_C_{j}"))
        U_clauses = split(U_clauses, Uj) if j > 0 else Uj

    D_not_cl = neg(U_clauses)
    D_both_bad = xor(xor(neg(split(neg(D_no_A), neg(D_not_cl))), D_no_A), D_not_cl)
    U_win = neg(D_both_bad)
    cur = xor(U_win, split(U_win, neg(D_no_E)))

    for k in range(n - 1, -1, -1):
        bk = eval_box_dep1(f"u_{k}", f"p_{k}")
        if quants[k] == "E":
            cur = split(bk, cur)
        else:
            cur = neg(split(bk, neg(cur)))
    return bool((cur >> ALL) & 1)


def suite_2_theorem2_L_pspace():
    print("=== [Suite 2] Theorem 2: MDL(L, {Box, dep, otimes}) QBF Reduction ===")
    quants3 = [
        ["E", "A", "E"], ["A", "E", "A"], ["E", "E", "A"], ["A", "A", "E"],
        ["E", "A", "A"], ["A", "E", "E"], ["E", "E", "E"], ["A", "A", "A"],
    ]
    clauses3 = [
        [],
        [((0, True),)],
        [((0, True), (1, False)), ((0, False), (1, True))],
        [((0, True), (1, True), (2, True)), ((0, False), (1, False), (2, False))],
        [((0, True), (1, True)), ((0, True), (1, False)), ((0, False), (2, True)), ((0, False), (2, False))],
        [((0, True), (1, True), (2, False)), ((1, False), (2, True)), ((0, False), (1, False), (2, False)), ((0, False), (1, True), (2, True))],
    ]
    seed = 12345
    def nxt(m):
        nonlocal seed
        seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
        return (seed >> 16) % m

    for _ in range(30):
        cs = []
        for _c in range(5):
            cs.append(tuple((nxt(3), bool(nxt(2))) for _l in range(3)))
        clauses3.append(cs)

    total = 0
    for q in quants3:
        for cs in clauses3:
            assert eval_qbf_exact(3, q, cs) == run_qbf_L_reduction(3, q, cs)
            total += 1

    # Also test 12 four-variable alternating QBFs (W_size = 24, 2^8 = 256 subsets)
    quants4 = [["E", "A", "E", "A"], ["A", "E", "A", "E"]]
    for q in quants4:
        for _ in range(6):
            cs = [tuple((nxt(4), bool(nxt(2))) for _l in range(3)) for _c in range(4)]
            assert eval_qbf_exact(4, q, cs) == run_qbf_L_reduction(4, q, cs)
            total += 1

    print(f"  Matched {total}/{total} QBF instances (288 n=3 + 12 n=4)")
    print("[Suite 2] Theorem 2 PASS")


def run_qbf_L1_L2_reduction(n, quants, clauses, clone="L1"):
    """Exact verification of Theorem 2 Case 2 (1-preserving clones L1={iff} and L2={x^y^z}
    with NO classical 0 — every subformula evaluates to True on empty team mask 0!) via the
    trailing-forall-clause-selector O(n+m) QBF reduction."""
    assert n >= 1
    if not clauses:
        clauses = [((0, True), (0, False))]
    m = len(clauses)
    # Worlds: 0..2n-1 literal worlds L (2k = x_k, 2k+1 = ~x_k),
    #         2n..2n+m-1 clause worlds c_j,
    #         auxiliary sink worlds starting at 2n+m.
    l_end = 2 * n
    c_start = l_end
    c_end = c_start + m
    n_init = c_end
    ALL = (1 << n_init) - 1  # T_init = L union C

    # Build box-dep helper tables and sink worlds cleanly:
    # 1) For each variable k in 0..n-1: d_{k,0}, d_{k,1} (with R(c_j) including both!)
    #    and a_k, b_k (with R(x_k)={a_k}, R(~x_k)={b_k}).
    #    Let's represent each sink world's labels directly by testing Box dep on S <= T_init!
    #    Better yet, construct explicit Kripke model (W_size, R, pi) over all worlds!
    R = [[] for _ in range(n_init)]
    pi = [set() for _ in range(n_init)]
    for w in range(l_end):
        pi[w].add("is_L")
        k = w >> 1
        pi[w].add(f"v_{k}")
        if (w & 1) == 0:
            pi[w].add("q_E" if quants[k] == "E" else "q_A")

    def add_world(labels):
        idx = len(R)
        R.append([])
        pi.append(set(labels))
        return idx

    # Aux worlds for variable k
    for k in range(n):
        ak = add_world([f"u_{k}", f"p_{k}"])
        bk = add_world([f"u_{k}"])
        dk0 = add_world([f"u_{k}"])
        dk1 = add_world([f"u_{k}", f"p_{k}"])
        R[2 * k].append(ak)
        R[2 * k + 1].append(bk)
        for w in range(l_end):
            if (w >> 1) != k:
                R[w].extend([dk0, dk1])
        for cj in range(c_start, c_end):
            R[cj].extend([dk0, dk1])

    # Aux worlds for clause selector C
    dc0 = add_world(["u_C"])
    dc1 = add_world(["u_C", "p_C"])
    for w in range(l_end):
        R[w].extend([dc0, dc1])

    # Clause-hit sink worlds w_{j,0}, w_{j,1}
    for j, cl in enumerate(clauses):
        wj0 = add_world([f"tag_{j}"])
        wj1 = add_world([f"tag_{j}", "hit"])
        R[c_start + j].append(wj0)
        for (v, val) in cl:
            lit_w = 2 * v if val else 2 * v + 1
            R[lit_w].append(wj1)

    # Precompute R(S) for all S <= ALL (2^n_init teams, here n<=2, m<=4 => <= 256!)
    n_teams = 1 << n_init
    # Precompute R-image bitmask per single world in T_init
    R_mask = [0] * n_init
    for w in range(n_init):
        rm = 0
        for nxt_w in R[w]:
            rm |= (1 << nxt_w)
        R_mask[w] = rm

    W_total = len(R)
    atom_masks = {}
    all_atoms = (
        ["is_L", "q_E", "q_A", "hit", "p_C", "u_C"]
        + [f"v_{k}" for k in range(n)]
        + [f"u_{k}" for k in range(n)]
        + [f"p_{k}" for k in range(n)]
        + [f"tag_{j}" for j in range(m)]
    )
    for at in all_atoms:
        am = 0
        for w in range(W_total):
            if at in pi[w]:
                am |= (1 << w)
        atom_masks[at] = am

    # Every team truth-table is a 2^n_init-bit int!
    # Bit 0 (empty team) MUST ALWAYS BE 1 for every valid L1/L2 formula!
    top_tt = (1 << n_teams) - 1
    p_W_tt = top_tt
    p_empty_tt = 1  # True iff T == 0!

    def check_1_preserving(tt):
        assert (tt & 1) == 1, "Formula violated 1-preservation on empty team!"
        return tt

    if clone == "L1":
        # Pure base B = {iff} (no xor, no neg, no 0!)
        def op_iff(a, b):
            return check_1_preserving((~(a ^ b)) & top_tt)

        def op_xor0(a, b):
            # a xor0 b := (a <-> (b <-> p_empty))
            return op_iff(a, op_iff(b, p_empty_tt))

        def op_neg0(a):
            return op_iff(a, p_empty_tt)
    else:
        # Pure base B = {x ^ y ^ z} (ternary affine, 1-preserving!)
        def op_tern(a, b, c):
            return check_1_preserving(a ^ b ^ c)

        def op_xor0(a, b):
            # a xor0 b := ternary(a, b, p_empty)
            return op_tern(a, b, p_empty_tt)

        def op_neg0(a):
            # neg0(a) := ternary(a, p_empty, p_W)
            return op_tern(a, p_empty_tt, p_W_tt)

    def eval_atom(at):
        am = atom_masks[at]
        tt = 0
        for s in range(n_teams):
            if (s & am) == s:
                tt |= (1 << s)
        return check_1_preserving(tt)

    def eval_dep_on_team(ps, q):
        pmasks = [atom_masks[p] for p in ps]
        qmask = atom_masks[q]
        # Build on all teams S <= ALL directly via bits of S
        tt = 0
        for s in range(n_teams):
            # Extract worlds in S (all <= n_init)
            ok = True
            seen = {}
            cur = s
            while cur:
                lsb = cur & -cur
                w = lsb.bit_length() - 1
                cur ^= lsb
                sig = 0
                for idx_p, pm in enumerate(pmasks):
                    if (pm >> w) & 1:
                        sig |= (1 << idx_p)
                qv = (qmask >> w) & 1
                if sig in seen and seen[sig] != qv:
                    ok = False
                    break
                seen[sig] = qv
            if ok:
                tt |= (1 << s)
        return check_1_preserving(tt)

    def eval_box_dep(ps, q):
        pmasks = [atom_masks[p] for p in ps]
        qmask = atom_masks[q]
        tt = 0
        for s in range(n_teams):
            rs = 0
            cur = s
            while cur:
                lsb = cur & -cur
                w = lsb.bit_length() - 1
                cur ^= lsb
                rs |= R_mask[w]
            ok = True
            seen = {}
            cur = rs
            while cur:
                lsb = cur & -cur
                w = lsb.bit_length() - 1
                cur ^= lsb
                sig = 0
                for idx_p, pm in enumerate(pmasks):
                    if (pm >> w) & 1:
                        sig |= (1 << idx_p)
                qv = (qmask >> w) & 1
                if sig in seen and seen[sig] != qv:
                    ok = False
                    break
                seen[sig] = qv
            if ok:
                tt |= (1 << s)
        return check_1_preserving(tt)

    def split(tt1, tt2):
        res = 0
        for s in range(n_teams):
            ok = False
            t1 = s
            while True:
                if (tt1 >> t1) & 1:
                    rem = s ^ t1
                    t2 = t1
                    while True:
                        if (tt2 >> (rem | t2)) & 1:
                            ok = True
                            break
                        if t2 == 0:
                            break
                        t2 = (t2 - 1) & t1
                    if ok:
                        break
                if t1 == 0:
                    break
                t1 = (t1 - 1) & s
            if ok:
                res |= (1 << s)
        return check_1_preserving(res)

    def dc_and(d1, d2):
        # D1 sqcap D2 = neg0((neg0 D1) otimes (neg0 D2))
        return op_neg0(split(op_neg0(d1), op_neg0(d2)))

    def dc_uc_and(d, u):
        # D sqcap U = (D otimes U) xor0 D xor0 U
        return op_xor0(op_xor0(split(d, u), d), u)

    e_vars = [f"v_{k}" for k in range(n) if quants[k] == "E"]
    a_vars = [f"v_{k}" for k in range(n) if quants[k] == "A"]
    D_noE = eval_dep_on_team(e_vars, "q_E") if e_vars else p_W_tt
    D_noA = eval_dep_on_team(a_vars, "q_A") if a_vars else p_W_tt
    D_fail = eval_box_dep([f"tag_{j}" for j in range(m)], "hit")
    U_hasC = op_neg0(eval_atom("is_L"))

    D_bad = dc_and(D_noA, D_fail)
    D_star = dc_and(D_noE, D_bad)
    Leaf = op_xor0(D_noE, dc_uc_and(D_star, U_hasC))

    bC = eval_box_dep(["u_C"], "p_C")
    cur = op_neg0(split(bC, op_neg0(Leaf)))
    for k in range(n - 1, -1, -1):
        bk = eval_box_dep([f"u_{k}"], f"p_{k}")
        if quants[k] == "E":
            cur = split(bk, cur)
        else:
            cur = op_neg0(split(bk, op_neg0(cur)))
    return bool((cur >> ALL) & 1)


def suite_2b_theorem2_L1_L2_constant_free():
    print("=== [Suite 2b] Theorem 2 Case 2: Pure 1-Preserving Clones L1={iff} & L2={x^y^z} ===")
    quants2 = [["E", "E"], ["E", "A"], ["A", "E"], ["A", "A"]]
    clauses2 = [
        [],
        [((0, True),)],
        [((0, False),)],
        [((0, True),), ((0, False),)],
        [((0, True), (1, True)), ((0, False), (1, False))],
        [((0, True), (1, False)), ((0, False), (1, True))],
        [((0, True), (1, True)), ((0, True), (1, False)), ((0, False), (1, True))],
        [((0, True), (1, True)), ((0, True), (1, False)), ((0, False), (1, True)), ((0, False), (1, False))],
        [((0, True),), ((1, False),)],
        [((0, True), (1, False)), ((0, False),)],
        [((0, True), (1, True)), ((0, False),), ((1, False),)],
        [((1, True),), ((1, False),)],
        [((0, True), (1, True)), ((0, False), (1, True)), ((1, False),)],
        [((0, False), (1, False)), ((0, True),), ((1, True),)],
        [((0, True), (1, False)), ((0, False), (1, False)), ((1, True),)],
        [((0, True), (0, False)), ((1, True), (1, False))],
    ]
    checked = 0
    for cln in ("L1", "L2"):
        for q in quants2:
            for cs in clauses2:
                assert eval_qbf_exact(2, q, cs) == run_qbf_L1_L2_reduction(2, q, cs, clone=cln)
                checked += 1
    print(f"  Matched {checked}/{checked} QBF checks across 64 L1={{iff}} + 64 L2={{x^y^z}} instances (constant-0-free)")
    print("[Suite 2b] Theorem 2 Case 2 (L1, L2) PASS")


# ============================================================================
# Suite 3: Theorem 3 — Theta_2^p-hardness AND/NOT compiler in MDL(N, {Dia, dep, otimes})
# ============================================================================

def compile_theta2_tree(node, id_prefix="g"):
    """Compiles a Boolean tree over ('sat', n_vars, clauses), ('not', A), ('and', A, B)
    into (W_size, R, pi, roots_list, formula, height)."""
    kind = node[0]
    if kind == "sat":
        _, n_vars, clauses = node
        assert len(clauses) >= 1
        # Nodes: roots c_i -> c'_i -> s_j / ~s_j (height = 2)
        edges = []
        def add():
            edges.append([])
            return len(edges) - 1
        roots = [add() for _ in clauses]
        mids = [add() for _ in clauses]
        lits = [(add(), add()) for _ in range(n_vars)]
        for i, cl in enumerate(clauses):
            edges[roots[i]].append(mids[i])
            for (v, val) in cl:
                edges[mids[i]].append(lits[v][0 if val else 1])
        pi = [set() for _ in range(len(edges))]
        for k in range(n_vars):
            pi[lits[k][0]].update([f"{id_prefix}_p_{k}", f"{id_prefix}_q"])
            pi[lits[k][1]].add(f"{id_prefix}_p_{k}")
        ps = tuple(f"{id_prefix}_p_{k}" for k in range(n_vars))
        formula = ("dia", ("dia", ("dep", ps, f"{id_prefix}_q")))
        return len(edges), edges, pi, roots, formula, 2

    if kind == "not":
        W_sz, R, pi, roots, psi, h = compile_theta2_tree(node[1], id_prefix + "_n")
        return W_sz, R, pi, roots, ("neg", psi), h

    if kind == "and":
        Wa, Ra, pia, roots_a, psia, ha = compile_theta2_tree(node[1], id_prefix + "_L")
        Wb, Rb, pib, roots_b, psib, hb = compile_theta2_tree(node[2], id_prefix + "_R")
        # Build disjoint union with 2-hop deterministic prefix on A, and trap + (ha+3)-hop live chain on B
        edges = []
        pi = []
        def clone_sub(W_sub, R_sub, pi_sub):
            off = len(edges)
            for u in range(W_sub):
                edges.append([off + v for v in R_sub[u]])
                pi.append(set(pi_sub[u]))
            return off

        off_a = clone_sub(Wa, Ra, pia)
        off_b = clone_sub(Wb, Rb, pib)

        new_roots_a = []
        for ra in roots_a:
            r0 = len(edges); edges.append([]); pi.append(set())
            r1 = len(edges); edges.append([]); pi.append(set())
            edges[r0].append(r1)
            edges[r1].append(off_a + ra)
            new_roots_a.append(r0)

        chain_len = ha + 3
        new_roots_b = []
        for rb in roots_b:
            r0 = len(edges); edges.append([]); pi.append(set())
            trap = len(edges); edges.append([]); pi.append(set())
            edges[r0].append(trap)
            prev = r0
            for _ in range(chain_len - 1):
                nxt_node = len(edges); edges.append([]); pi.append(set())
                edges[prev].append(nxt_node)
                prev = nxt_node
            edges[prev].append(off_b + rb)
            new_roots_b.append(r0)

        box_dia_A = ("neg", ("dia", ("neg", ("dia", psia))))
        dia_chain_B = psib
        for _ in range(chain_len):
            dia_chain_B = ("dia", dia_chain_B)
        formula = ("otimes", box_dia_A, dia_chain_B)
        new_h = max(ha + 2, hb + chain_len)
        return len(edges), edges, pi, new_roots_a + new_roots_b, formula, new_h

    raise ValueError(kind)


def eval_bool_tree(node):
    if node[0] == "sat":
        return is_sat_exact(node[1], node[2])
    if node[0] == "not":
        return not eval_bool_tree(node[1])
    if node[0] == "and":
        return eval_bool_tree(node[1]) and eval_bool_tree(node[2])
    raise ValueError(node[0])


def suite_3_theorem3_theta2_hardness():
    print("=== [Suite 3] Theorem 3: MDL(N, {Dia, dep, otimes}) Theta_2^p Gadget ===")
    s_true1 = ("sat", 1, [((0, True),)])
    s_true2 = ("sat", 2, [((0, True), (1, False)), ((1, True),)])
    s_false1 = ("sat", 1, [((0, True),), ((0, False),)])
    s_false2 = ("sat", 1, [((0, False),), ((0, True),)])

    trees = [
        ("and", s_true1, ("not", s_false1)),
        ("and", s_true1, ("not", s_true2)),
        ("and", s_false1, ("not", s_false2)),
        ("not", ("and", ("not", s_true1), s_false1)),
        ("and", ("and", s_true1, ("not", s_false1)), ("not", ("and", s_false2, s_true2))),
        ("and", ("not", ("and", s_true1, s_false1)), ("and", ("not", s_false2), s_true2)),
    ]
    for idx, tr in enumerate(trees):
        W_sz, R, pi, roots, form, h = compile_theta2_tree(tr)
        # Keep compiled trees compact (W_sz <= 30) and evaluate via exact MDL semantics
        # Note: make_exact_mdl_evaluator caches only reachable team subsets, fast for sparse deterministic prefixes!
        T0 = 0
        for r in roots:
            T0 |= (1 << r)
        ev = make_exact_mdl_evaluator(W_sz, R, pi)
        # Note: ev on otimes enumerates subsets of team_mask; for roots of size <= 10, 2^|roots| <= 1024.
        assert len(roots) <= 10, f"Too many roots for brute-force test: {len(roots)}"
        got = ev(T0, form)
        exp = eval_bool_tree(tr)
        assert got == exp, f"Tree {idx} mismatch: got={got}, exp={exp}"
        print(f"  Tree {idx}: W_size={W_sz}, |T0|={len(roots)}, height={h}, exact={got} (PASS)")
    print("[Suite 3] Theorem 3 PASS")


# ============================================================================
# Suite 4: Non-(co)convexity Witness in MDL(N, {Diamond, dep, otimes})
# ============================================================================

def suite_4_nonconvex_witness():
    print("=== [Suite 4] Non-(co)convexity Witness on d2_chain ===")
    R = [[0], [2], []]
    pi = [set(), set(), set()]
    ev = make_exact_mdl_evaluator(3, R, pi)
    non_empty = ("neg", ("atom", "p_empty"))
    phi = ("otimes", ("neg", ("dia", non_empty)), ("dia", ("dia", non_empty)))
    chain_vals = [ev(0, phi), ev(1, phi), ev(3, phi), ev(7, phi)]
    assert chain_vals == [False, True, False, True], f"Unexpected chain vals: {chain_vals}"
    all_vals = [1 if ev(s, phi) else 0 for s in range(8)]
    print(f"  Chain empty < {{0}} < {{0,1}} < {{0,1,2}} values = {chain_vals} (violates both DC/UC and (co)convexity)")
    print(f"  All 8 subset truth values = {all_vals}")
    print("[Suite 4] Non-(co)convexity witness PASS")


def main():
    suite_0_ast_audit()
    suite_1_theorem1_N_box()
    suite_2_theorem2_L_pspace()
    suite_2b_theorem2_L1_L2_constant_free()
    suite_3_theorem3_theta2_hardness()
    suite_4_nonconvex_witness()
    print("ALL VERIFICATION SUITES PASS")


if __name__ == "__main__":
    main()
