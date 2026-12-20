"""Exact zero-float verifier for Bonizzoni-De Felice-Zizza (arXiv:0911.2320v1,
EPTCS 9(3):25-37, L476-477; restated as Problem P1 in arXiv:1510.01574,
L220-221 & L824-828): undecidability (Sigma^0_1-completeness) of regularity
and finiteness for finite Paun circular splicing languages C(Fin, Fin).

Pure stdlib, zero floats, zero ast.Div, zero ast.Pow.
Verifies:
  1. 6-prime {2,3,5,7,11,13} deterministic 2CM checkpoint wrapper wrap_2cm(U):
     - Halting tests: M_halt0 (n=0,1), M_halt1 (n=0), M_even (n=0,2)
     - Non-halting test: M_even (n=1)
     - Verifies every visit to q_eq satisfies c1 + c2 = 2^m * 3^n (m >= 1),
       diverging runs visit (q_eq, 2^k * 3^n, 2^k * 3^n), and exact arithmetic
       (2^i + 2^j)*3^n = 2^m * 3^n (m >= 1) iff i == j.
  2. Syntactic & stutter-free invariant audit of S^sf_{M, c0} and its 2-letter
     Paun circular splicing lift S_hat = (Sigma_hat, I_hat, R_hat):
     - Every flat rule satisfies |alpha| >= 1, |beta| >= 1, c in D, ] not in alpha,
       [ not in beta, [ not in alpha[1:], ] not in beta[:-1].
     - Every C1 cell, every C2 cell, and every CTRL template is internally
       stutter-free, and all four boundary intersections
         Last(C1) & First(C1), Last(C2) & First(C2),
         Last(C1) & First(CTRL), Last(CTRL) & First(C2)
       are strictly empty.
     - R_hat is explicitly symmetric, non-reflexive, and every left site has
       length 2(|alpha| + |beta|) >= 4 > 2 = |v_c|.
  3. TRUE UNSHORTCUTTED symmetric Paun circular splicing BFS (all pairs
     (W', W'') in L x L including (W, W), all cyclic shifts, all symmetric
     rules) on halting 2CMs covering INC1, INC2, DEC1(pos/zero),
     DEC2(pos/zero), HALT, and adjacent A1A2A1A2 / B1B2B1B2 cells:
     - M_d1z, M_d2z, M_d1p, M_i1d1 (init_c1=1), M_i2d2, M_i2i2 (init_c1=2)
     - Confirms 0 stutters, 0 #_[>=2 words, 0 donor-donor splices, 0 self-
       splicing matches, EXACT set equality
         L_C(S_hat) == {~phi(w) : w in L_F(S^sf), #_[(w)=1} U D_circ,
       invariant I, and Psi1/Psi2 monotonicity on every single transition.
  4. Full exhaustive flat BFS + Psi1/Psi2 + stutter-free audit on looping
     halting machine M_loop_d1_c1 (0: DEC1(0,1), 1: HALT, init_c1=1) and
     bounded BFS on combined M_all (exercising all 7 rule families together),
     plus bounded true circular BFS cross-check on M_loop_d1_c1.
  5. Direct end-to-end CIRCULAR Myhill-Nerode separation via real Paun
     circular splicing derivations on S_hat_{M_diag} (checking all cyclic
     rotations in Lin(L_C) intersect K_pin) and m_inf 2^m-sum separation.
  6. AST hygiene self-check (zero floats, zero ast.Div, zero ast.Pow).
"""

import ast
from collections import deque


# ---------------------------------------------------------------------------
# Minimal integer helpers (zero floats, zero ast.Div, zero ast.Pow)
# ---------------------------------------------------------------------------
def ipow(base, exp):
    res = 1
    for _ in range(exp):
        res = res * base
    return res


def is_pow2_times(val, mult):
    """Return True iff val = 2^m * mult for some integer m >= 1."""
    if mult <= 0 or val <= 0 or (val % mult) != 0:
        return False
    q = val // mult
    if q < 2:
        return False
    while (q & 1) == 0:
        q = q >> 1
    return q == 1


# ---------------------------------------------------------------------------
# Deterministic 2-counter machine simulator & 6-prime wrapper U' (Lemma 1)
# ---------------------------------------------------------------------------
def run_2cm(instrs, init_q, init_c1, init_c2, max_steps, q_eq=None):
    q = init_q
    c1 = init_c1
    c2 = init_c2
    eq_visits = []
    for step in range(max_steps):
        if q_eq is not None and q == q_eq:
            eq_visits.append((c1, c2))
        op = instrs[q]
        kind = op[0]
        if kind == "HALT":
            return True, step, (q, c1, c2), eq_visits
        elif kind == "INC1":
            c1 += 1
            q = op[1]
        elif kind == "INC2":
            c2 += 1
            q = op[1]
        elif kind == "DEC1":
            if c1 > 0:
                c1 -= 1
                q = op[1]
            else:
                q = op[2]
        elif kind == "DEC2":
            if c2 > 0:
                c2 -= 1
                q = op[1]
            else:
                q = op[2]
        else:
            raise ValueError("unknown op: " + str(kind))
    if q_eq is not None and q == q_eq:
        eq_visits.append((c1, c2))
    return False, max_steps, (q, c1, c2), eq_visits


def wrap_2cm(u_instrs, u_init_q=0):
    """Build fixed deterministic 2CM U' from u_instrs (input n passed as c1 = 3^n).

    Primes: 2 (step budget rem m-t), 3 (active n), 5 (sim a), 7 (sim b),
            11 (step budget used t), 13 (backup n).
    Invariant at q_eq: c1 + c2 = 2^m * 3^n (m >= 1).
    """
    instrs = {}

    def new_state():
        sid = len(instrs)
        instrs[sid] = None
        return sid

    def set_op(sid, op):
        assert instrs[sid] is None
        instrs[sid] = op

    def emit_chain(ops, end_state):
        if not ops:
            return end_state
        sids = [new_state() for _ in ops]
        for i, op_kind in enumerate(ops):
            nxt = sids[i + 1] if i + 1 < len(sids) else end_state
            set_op(sids[i], (op_kind, nxt))
        return sids[0]

    def emit_copy_2_to_1(next_state):
        s_loop = new_state()
        s_inc = new_state()
        set_op(s_loop, ("DEC2", s_inc, next_state))
        set_op(s_inc, ("INC1", s_loop))
        return s_loop

    def emit_mul(p, next_state):
        s_loop = new_state()
        s_copy = emit_copy_2_to_1(next_state)
        s_incs = emit_chain(["INC2"] * p, s_loop)
        set_op(s_loop, ("DEC1", s_incs, s_copy))
        return s_loop

    def emit_div_if_exact(p, q_yes, q_no):
        s_rem = [new_state() for _ in range(p)]
        s_inc_to = [new_state() for _ in range(p)]
        s_restore = emit_copy_2_to_1(q_no)
        s_div = [new_state() for _ in range(p)]
        s_div_inc = new_state()
        for r in range(p):
            nxt_r = (r + 1) % p
            set_op(s_rem[r], ("DEC1", s_inc_to[nxt_r], s_div[0] if r == 0 else s_restore))
            set_op(s_inc_to[nxt_r], ("INC2", s_rem[nxt_r]))
        for j in range(p):
            if j < p - 1:
                set_op(s_div[j], ("DEC2", s_div[j + 1], q_yes))
            else:
                set_op(s_div[j], ("DEC2", s_div_inc, q_yes))
        set_op(s_div_inc, ("INC1", s_div[0]))
        return s_rem[0]

    def emit_div_out(p, next_state):
        s_entry = new_state()
        body = emit_div_if_exact(p, s_entry, next_state)
        instrs[s_entry] = instrs[body]
        return s_entry

    def emit_convert(p, q_prime, next_state):
        s_entry = new_state()
        s_mul = emit_mul(q_prime, s_entry)
        body = emit_div_if_exact(p, s_mul, next_state)
        instrs[s_entry] = instrs[body]
        return s_entry

    def emit_copy_3_to_5_and_13(next_state):
        s_entry = new_state()
        s_mul13 = emit_mul(13, s_entry)
        s_mul5 = emit_mul(5, s_mul13)
        body = emit_div_if_exact(3, s_mul5, next_state)
        instrs[s_entry] = instrs[body]
        return s_entry

    q_eq = new_state()
    q_eq_inc2 = new_state()
    q_init = emit_mul(2, q_eq)

    s_mul2_next = emit_mul(2, q_eq)
    s_conv13_3 = emit_convert(13, 3, s_mul2_next)
    s_conv11_2 = emit_convert(11, 2, s_conv13_3)
    s_strip7 = emit_div_out(7, s_conv11_2)
    s_stage_done = emit_div_out(5, s_strip7)

    u_entry = {}
    for q in sorted(u_instrs):
        u_entry[q] = new_state()

    for q in sorted(u_instrs):
        op = u_instrs[q]
        kind = op[0]
        if kind == "HALT":
            set_op(u_entry[q], ("HALT",))
        else:
            if kind == "INC1":
                step_body = emit_mul(5, u_entry[op[1]])
            elif kind == "INC2":
                step_body = emit_mul(7, u_entry[op[1]])
            elif kind == "DEC1":
                step_body = emit_div_if_exact(5, u_entry[op[1]], u_entry[op[2]])
            elif kind == "DEC2":
                step_body = emit_div_if_exact(7, u_entry[op[1]], u_entry[op[2]])
            else:
                raise ValueError(kind)
            mul11 = emit_mul(11, step_body)
            div2 = emit_div_if_exact(2, mul11, s_stage_done)
            instrs[u_entry[q]] = instrs[div2]

    s_setup = emit_copy_3_to_5_and_13(u_entry[u_init_q])
    s_restore = emit_copy_2_to_1(s_setup)
    set_op(q_eq, ("DEC1", q_eq_inc2, s_restore))
    set_op(q_eq_inc2, ("INC2", q_eq))

    return instrs, q_init, q_eq


# ---------------------------------------------------------------------------
# Stutter-free flat splicing system S^sf_{M, c0} (Lemma 2 & Lemma 3)
# ---------------------------------------------------------------------------
def build_stutter_free_flat(instrs, init_q=0, init_c1=0):
    state_names = []
    name_to_id = {}

    def add_state(name):
        if name not in name_to_id:
            name_to_id[name] = len(state_names)
            state_names.append(name)
        return name_to_id[name]

    for q in sorted(instrs):
        add_state(("main", q))
    for q in sorted(instrs):
        op = instrs[q]
        if op[0] in ("INC1", "INC2"):
            add_state(("inc", q))
        elif op[0] in ("DEC1", "DEC2"):
            add_state(("probe", q))

    ms = len(state_names)
    a = tuple("a" + str(i) for i in range(ms + 1))
    b = tuple("b" + str(i) for i in range(ms + 1))

    a_cell = ("A1", "A2")
    b_cell = ("B1", "B2")
    mid_sep_a = a_cell + ("xa", "ya", "za", "wa", "va", "ta")
    mid_sep_b = a_cell + ("xb", "yb", "zb", "wb", "vb", "tb")
    u_a = ("pa",) + mid_sep_a + a + b_cell + ("qa",)
    u_b = ("pb",) + mid_sep_b + b + b_cell + ("qb",)
    uh1_a = u_a[:-1]
    uh1_b = u_b[:-1]
    uh2_a = u_a[1:]
    uh2_b = u_b[1:]

    donors = (
        set(a)
        | set(b)
        | {"A1", "A2", "B1", "B2", "pa", "qa", "pb", "qb", "H"}
        | {"xa", "ya", "za", "wa", "va", "ta"}
        | {"xb", "yb", "zb", "wb", "vb", "tb"}
    )
    alphabet = donors | {"[", "]"}

    rules_set = set()
    rules = []

    def add_rule(alpha, beta, c):
        alpha = tuple(alpha)
        beta = tuple(beta)
        r = (alpha, beta, c)
        if r not in rules_set:
            rules_set.add(r)
            rules.append(r)

    def a_state(s):
        return a[:s + 1]

    def b_state(s):
        return b[:s + 1]

    l_c1 = [("[",), u_a, u_b] + [(x,) + a_cell for x in ("[", "A2", "qa", "qb")]
    r_c2 = [("]",), u_a, u_b] + [b_cell + r for r in (("]",), ("B1",), u_a, u_b)]

    def insert_seq_before(l_fixed, r_fixed, seq):
        cur = ()
        for ch in reversed(seq):
            add_rule(l_fixed, cur + r_fixed, ch)
            cur = (ch,) + cur

    def insert_seq_after(l_fixed, r_fixed, seq):
        cur = ()
        for ch in seq:
            add_rule(l_fixed + cur, r_fixed, ch)
            cur = cur + (ch,)

    def add_jump(l_req, s, t, r_list=r_c2):
        assert s != t
        l_req = tuple(l_req)
        as_ = a_state(s)
        bs = b_state(t)
        for r_ctx in r_list:
            r_ctx = tuple(r_ctx)
            insert_seq_after(l_req + as_, r_ctx, bs)
            add_rule(l_req, as_ + bs + r_ctx, "pa")
            insert_seq_before(("pa",), as_ + bs + r_ctx, mid_sep_a)
            insert_seq_before(("pa",) + mid_sep_a + as_, bs + r_ctx, a[s + 1:] + b_cell + ("qa",))

    def add_b_hop(t, target_a, l_req, inc2=False):
        l_req = tuple(l_req)
        bt = b_state(t)
        at = a_state(target_a)
        for r_ctx in r_c2:
            r_ctx = tuple(r_ctx)
            add_rule(l_req, bt + r_ctx, "pb")
            insert_seq_before(l_req + ("pb",), bt + r_ctx, mid_sep_b)
            insert_seq_after(l_req, ("pb",) + mid_sep_b + bt + r_ctx, at)
            if inc2:
                insert_seq_after(l_req + at, ("pb",) + mid_sep_b + bt + r_ctx, b_cell)
                l_eff = l_req + at + b_cell + ("pb",) + mid_sep_b
            else:
                l_eff = l_req + at + ("pb",) + mid_sep_b
            insert_seq_before(l_eff + bt, r_ctx, b[t + 1:] + b_cell + ("qb",))

    inc_b_ids = {}
    for q, op in sorted(instrs.items()):
        if op[0] in ("INC1", "INC2"):
            inc_b_ids[name_to_id[("inc", q)]] = (op[0], name_to_id[("main", op[1])])

    for t in range(ms):
        if t in inc_b_ids:
            kind, tgt = inc_b_ids[t]
            if kind == "INC1":
                for r_ctx in r_c2:
                    insert_seq_after(u_a, b_state(t) + r_ctx, a_cell)
                add_b_hop(t, tgt, u_a + a_cell)
            else:
                add_b_hop(t, tgt, u_a, inc2=True)
        else:
            add_b_hop(t, t, u_a)

    # S1 / D1
    c1_specs = (
        (u_a, uh1_a, "xa", "ya", "za", "pa", "qa"),
        (u_b, uh1_b, "xb", "yb", "zb", "pb", "qb"),
    )
    c1_probe_pats = [("xa",) + u_a, ("xb",) + u_b]
    c1_found_pats = [("xa", "ya") + u_a, ("xb", "yb") + u_b]
    c1_empty_pats = [("xa", "za") + u_a, ("xb", "zb") + u_b]
    c1_clean_right = [uh1_a, uh1_b, u_a, u_b]
    l_probe_c1 = (
        [("[",)]
        + [(x,) + a_cell for x in ("[", "A2", "qa", "qb")]
        + [(pl,) + pu for pl in ("[", "A2", "qa", "qb") for pu in (u_a, u_b)]
    )
    lp_c1_clean = (
        [("[",), ("qa",), ("qb",), ("xa",), ("xb",), ("ya",), ("yb",), ("za",), ("zb",)]
        + [(xl,) + a_cell for xl in ("[", "A2", "qa", "qb")]
    )

    for u, uh1, x, y, z, p, qm in c1_specs:
        for lp in l_probe_c1:
            for pr in c1_probe_pats:
                add_rule(lp, u + pr, x)
        for fp in c1_found_pats:
            add_rule(fp + (x,), u, y)
        add_rule(("[", x), u, z)
        for ep in c1_empty_pats:
            add_rule(ep + (x,), u, z)
        for rc in c1_clean_right:
            add_rule((x, y), u + rc, z)
            add_rule((x,), (z,) + u + rc, y)
            insert_seq_before((x, y, z), u + rc, u[6:-1])
            for lp in lp_c1_clean:
                add_rule(lp, (x, y, z) + u[6:-1] + u + rc, p)
            insert_seq_before((p,), (x, y, z) + u[6:-1] + u + rc, a_cell)
            add_rule(uh1, rc, qm)
        for pr in c1_probe_pats:
            add_rule(uh1, pr, qm)

    def add_dec1_hit(rt):
        rt = tuple(rt)
        for l_ctx in l_c1:
            insert_seq_before(l_ctx, a_cell + rt, ("xa", "ya"))
        add_rule(("xa", "ya"), a_cell + rt, "pa")
        insert_seq_before(("xa", "ya", "pa") + a_cell, rt, u_a[3:])

    for pr in c1_probe_pats:
        add_dec1_hit(pr)

    # S2 / D2
    c2_specs = (
        (u_a, uh2_a, "wa", "va", "ta", "pa", "qa"),
        (u_b, uh2_b, "wb", "vb", "tb", "pb", "qb"),
    )
    c2_probe_pats = [u_a + ("ta",), u_b + ("tb",)]
    c2_found_pats = [u_a + ("va", "ta"), u_b + ("vb", "tb")]
    c2_empty_pats = [u_a + ("wa", "ta"), u_b + ("wb", "tb")]
    c2_clean_left = [uh2_a, uh2_b, u_a, u_b]
    r_probe_c2 = (
        [("]",)]
        + [b_cell + (x,) for x in ("]", "B1", "pa", "pb")]
        + [pu + (rl,) for rl in ("]", "B1", "pa", "pb") for pu in (u_a, u_b)]
    )
    rn_c2_clean = (
        [("]",), ("pa",), ("pb",), ("wa",), ("wb",), ("va",), ("vb",), ("ta",), ("tb",)]
        + [b_cell + (xr,) for xr in ("]", "B1", "pa", "pb")]
    )

    for u, uh2, w_m, v_m, t_m, p, qm in c2_specs:
        for rn in r_probe_c2:
            for pr in c2_probe_pats:
                add_rule(pr + u, rn, t_m)
        for fp in c2_found_pats:
            add_rule(u, (t_m,) + fp, v_m)
        add_rule(u, (t_m, "]"), w_m)
        for ep in c2_empty_pats:
            add_rule(u, (t_m,) + ep, w_m)
        for lc in c2_clean_left:
            add_rule(lc + u, (v_m, t_m), w_m)
            add_rule(lc + u + (w_m,), (t_m,), v_m)
            insert_seq_after(lc + u, (w_m, v_m, t_m), u[1:6])
            for rn in rn_c2_clean:
                add_rule(lc + u + u[1:9], rn, qm)
            insert_seq_before(lc + u + u[1:9], (qm,), u[9:-1])
            add_rule(lc, uh2, p)
        for pr in c2_probe_pats:
            add_rule(pr, uh2, p)

    def add_dec2_hit(lt):
        lt = tuple(lt)
        for r_ctx in r_c2:
            insert_seq_after(lt + b_cell, r_ctx, ("va", "ta"))
        add_rule(lt + b_cell, ("va", "ta"), "qa")
        insert_seq_after(lt, b_cell + ("qa", "va", "ta"), u_a[:-3])

    for pr in c2_probe_pats:
        add_dec2_hit(pr)

    for q, op in sorted(instrs.items()):
        s = name_to_id[("main", q)]
        kind = op[0]
        if kind == "HALT":
            for l_ctx in l_c1:
                for r_ctx in r_c2:
                    add_rule(l_ctx + a_state(s), r_ctx, "H")
        elif kind in ("INC1", "INC2"):
            s_inc = name_to_id[("inc", q)]
            for l_ctx in l_c1:
                add_jump(l_ctx, s, s_inc)
        elif kind == "DEC1":
            sp = name_to_id[("probe", q)]
            tp = name_to_id[("main", op[1])]
            tz = name_to_id[("main", op[2])]
            for l_ctx in l_c1:
                add_jump(l_ctx, s, sp)
            for lp in l_probe_c1:
                for u, _, x, _, _, _, _ in c1_specs:
                    for r_ctx in r_c2:
                        add_rule(lp, u + a_state(sp) + r_ctx, x)
            for r_ctx in r_c2:
                add_dec1_hit(a_state(sp) + r_ctx)
            add_jump(("[",), sp, tz)
            for fp in c1_found_pats:
                add_jump(fp, sp, tp)
            for ep in c1_empty_pats:
                add_jump(ep, sp, tz)
        elif kind == "DEC2":
            sp = name_to_id[("probe", q)]
            tp = name_to_id[("main", op[1])]
            tz = name_to_id[("main", op[2])]
            for l_ctx in l_c1:
                add_jump(l_ctx, s, sp)
            for rn in r_probe_c2:
                for u, _, _, _, t_m, _, _ in c2_specs:
                    add_rule(a_state(sp) + u, rn, t_m)
            for l_ctx in l_c1:
                add_dec2_hit(l_ctx + a_state(sp))
            for l_ctx in l_c1:
                add_jump(l_ctx, sp, tz, r_list=[("]",)])
                for fp in c2_found_pats:
                    add_jump(l_ctx, sp, tp, r_list=[fp])
                for ep in c2_empty_pats:
                    add_jump(l_ctx, sp, tz, r_list=[ep])
        else:
            raise ValueError(kind)

    init_word = ("[",) + a_cell * init_c1 + a_state(name_to_id[("main", init_q)]) + ("]",)
    meta = {
        "ms": ms, "state_names": state_names, "name_to_id": name_to_id,
        "a": a, "b": b, "u_a": u_a, "u_b": u_b,
        "uh1_a": uh1_a, "uh1_b": uh1_b, "uh2_a": uh2_a, "uh2_b": uh2_b,
        "mid_sep_a": mid_sep_a, "mid_sep_b": mid_sep_b, "instrs": instrs,
    }
    return alphabet, donors, init_word, rules, meta


# ---------------------------------------------------------------------------
# Flat splicing helpers & invariant I / Psi parser
# ---------------------------------------------------------------------------
def index_flat_rules(rules):
    by_cut = {}
    for alpha, beta, c in rules:
        by_cut.setdefault((alpha[-1], beta[0]), []).append((alpha, beta, c))
    return by_cut


def apply_flat_rules(word, by_cut):
    out = set()
    n = len(word)
    for i in range(1, n):
        cands = by_cut.get((word[i - 1], word[i]))
        if not cands:
            continue
        for alpha, beta, c in cands:
            la = len(alpha)
            lb = len(beta)
            if i >= la and i + lb <= n:
                if word[i - la:i] == alpha and word[i:i + lb] == beta:
                    out.add(word[:i] + (c,) + word[i:])
    return out


def is_linear_stutter_free(seq):
    for i in range(len(seq) - 1):
        if seq[i] == seq[i + 1]:
            return False
    return True


def is_circular_stutter_free(seq):
    n = len(seq)
    for i in range(n):
        if seq[i] == seq[(i + 1) % n]:
            return False
    return True


def build_cell_tables(meta):
    u_a, u_b = meta["u_a"], meta["u_b"]
    uh1_a, uh1_b = meta["uh1_a"], meta["uh1_b"]
    uh2_a, uh2_b = meta["uh2_a"], meta["uh2_b"]

    c1_cells = {}

    def put1(tok, cls, wt):
        tok = tuple(tok)
        assert tok not in c1_cells or c1_cells[tok] == (cls, wt)
        c1_cells[tok] = (cls, wt)

    put1(("A1", "A2"), "A", 1)
    put1(("ya", "A1", "A2"), "A", 1)
    for u, uh1, x, y, z, p in (
        (u_a, uh1_a, "xa", "ya", "za", "pa"),
        (u_b, uh1_b, "xb", "yb", "zb", "pb"),
    ):
        put1(u, "U", 0)
        put1(uh1, "H", 0)
        tail = u[6:-1]
        for k in range(len(tail) + 1):
            put1((x, y, z) + tail[k:] + u, "H1", 0)
        put1((p, x, y, z) + tail + u, "H1", 0)
        put1((p, "A2", x, y, z) + tail + u, "H1", 0)
        put1((x,) + u, "P", 0)
        put1((x, y) + u, "F", 0)
        put1((x, z) + u, "E", 0)
    put1(("xa", "ya", "A1", "A2"), "F", 0)
    for k in range(len(u_a[3:]) + 1):
        put1(("xa", "ya", "pa", "A1", "A2") + u_a[3 + k:], "F", 0)

    c2_cells = {}

    def put2(tok, cls, wt):
        tok = tuple(tok)
        assert tok not in c2_cells or c2_cells[tok] == (cls, wt)
        c2_cells[tok] = (cls, wt)

    put2(("B1", "B2"), "B", 1)
    put2(("B1", "B2", "va"), "B", 1)
    put2(("B1", "B2", "va", "ta"), "B", 1)
    for u, uh2, w_m, v_m, t_m, qm in (
        (u_a, uh2_a, "wa", "va", "ta", "qa"),
        (u_b, uh2_b, "wb", "vb", "tb", "qb"),
    ):
        put2(u, "U", 0)
        put2(uh2, "H", 0)
        for k in range(1, 7):
            put2(u + u[1:k] + (w_m, v_m, t_m), "H1", 0)
        tail = u[9:-1]
        for k in range(len(tail) + 1):
            put2(u + u[1:9] + tail[k:] + (qm,), "H1", 0)
        put2(u + (t_m,), "P", 0)
        put2(u + (v_m, t_m), "F", 0)
        put2(u + (w_m, t_m), "E", 0)
    for k in range(len(u_a[:-3]) + 1):
        put2(u_a[:k] + ("B1", "B2", "qa", "va", "ta"), "F", 0)

    return c1_cells, c2_cells


def allowed_ctrl_templates(meta):
    a, b = meta["a"], meta["b"]
    ms = meta["ms"]
    snames = meta["state_names"]
    nid = meta["name_to_id"]
    instrs = meta["instrs"]
    mid_a, mid_b = meta["mid_sep_a"], meta["mid_sep_b"]
    out = []

    for s in range(ms):
        kind, q = snames[s]
        a_s = a[:s + 1]
        out.append(("a_main", (kind, q), a_s, 0, 0))
        if kind == "main" and instrs[q][0] == "HALT":
            out.append(("halt", (kind, q), a_s + ("H",), 0, 0))

    for q, op in sorted(instrs.items()):
        if op[0] == "HALT":
            continue
        s = nid[("main", q)]
        tgts = [nid[("inc", q)]] if op[0] in ("INC1", "INC2") else [nid[("probe", q)]]
        for t in tgts:
            a_s = a[:s + 1]
            b_t = b[:t + 1]
            for k in range(t + 1):
                out.append(("J1", (q, t), a_s + b[:k + 1], 0, 0))
            for k in range(len(mid_a) + 1):
                out.append(("J2", (q, t), ("pa",) + mid_a[k:] + a_s + b_t, 0, 0))
            tail = a[s + 1:] + ("B1", "B2", "qa")
            for k in range(1, len(tail) + 1):
                out.append(("J3", (q, t), ("pa",) + mid_a + a_s + tail[k:] + b_t, 0, 0))
        if op[0] in ("DEC1", "DEC2"):
            sp = nid[("probe", q)]
            for t in (nid[("main", op[1])], nid[("main", op[2])]):
                a_s = a[:sp + 1]
                b_t = b[:t + 1]
                for k in range(t + 1):
                    out.append(("J1", (q, t), a_s + b[:k + 1], 0, 0))
                for k in range(len(mid_a) + 1):
                    out.append(("J2", (q, t), ("pa",) + mid_a[k:] + a_s + b_t, 0, 0))
                tail = a[sp + 1:] + ("B1", "B2", "qa")
                for k in range(1, len(tail) + 1):
                    out.append(("J3", (q, t), ("pa",) + mid_a + a_s + tail[k:] + b_t, 0, 0))

    for t in range(ms):
        kind, q = snames[t]
        b_t = b[:t + 1]
        if kind == "inc":
            op = instrs[q]
            tgt = nid[("main", op[1])]
            if op[0] == "INC1":
                prefs = [((), 1, "b_wait_0"), (("A1",), 1, "b_wait_A1"), (("A1", "A2"), 1, "b_wait_A1A2")]
                inc2 = False
            else:
                prefs = [((), 0, "b_wait_0")]
                inc2 = True
        else:
            tgt = t
            prefs = [((), 0, "b_wait_0")]
            inc2 = False
        a_t = a[:tgt + 1]
        for pref, w1, bname in prefs:
            out.append((bname, (kind, q), pref + b_t, w1, 1 if inc2 else 0))
            if not (kind == "inc" and instrs[q][0] == "INC1" and pref != ("A1", "A2")):
                for k in range(len(mid_b) + 1):
                    out.append(("B1", (kind, q), pref + ("pb",) + mid_b[k:] + b_t, w1, 1 if inc2 else 0))
                for k in range(tgt + 1):
                    out.append(("B2", (kind, q), pref + a[:k + 1] + ("pb",) + mid_b + b_t, w1, 1 if inc2 else 0))
                tail = b[t + 1:] + ("B1", "B2", "qb")
                if inc2:
                    out.append(("B3_0", (kind, q), pref + a_t + ("pb",) + mid_b + b_t, w1, 1))
                    out.append(("B3_B1", (kind, q), pref + a_t + ("B1", "pb") + mid_b + b_t, w1, 1))
                    for k in range(1, len(tail) + 1):
                        out.append(("B3_B1B2", (kind, q), pref + a_t + ("B1", "B2", "pb") + mid_b + b_t + tail[k:], w1, 1))
                else:
                    for k in range(1, len(tail) + 1):
                        out.append(("B3_0", (kind, q), pref + a_t + ("pb",) + mid_b + b_t + tail[k:], w1, 0))
    return out


def parse_cells(seq, table):
    n = len(seq)
    dp = [None] * (n + 1)
    dp[n] = ()
    by_first = {}
    for tok, info in table.items():
        by_first.setdefault(tok[0], []).append((tok, info))
    for i in range(n - 1, -1, -1):
        for tok, info in by_first.get(seq[i], ()):
            lt = len(tok)
            if i + lt <= n and seq[i:i + lt] == tok and dp[i + lt] is not None:
                dp[i] = (info,) + dp[i + lt]
                break
    return dp[0]


def check_sf_word_state(word, meta, c1_cells, c2_cells, ctrls):
    assert word[0] == "[" and word[-1] == "]"
    body = word[1:-1]
    n = len(body)
    for ckind, info, cseq, w1_extra, w2_extra in ctrls:
        lc = len(cseq)
        if lc > n:
            continue
        start = 0
        while True:
            idx = -1
            for pos in range(start, n - lc + 1):
                if body[pos:pos + lc] == cseq:
                    idx = pos
                    break
            if idx == -1:
                break
            c1 = parse_cells(body[:idx], c1_cells)
            if c1 is not None:
                c2 = parse_cells(body[idx + lc:], c2_cells)
                if c2 is not None:
                    t1 = tuple(x[0] for x in c1)
                    t2 = tuple(x[0] for x in c2)
                    c1_wt = sum(x[1] for x in c1) + w1_extra
                    c2_wt = sum(x[1] for x in c2) + w2_extra
                    return (ckind, info), t1, t2, c1_wt, c2_wt
            start = idx + 1
    raise AssertionError("No valid parse for word of length " + str(len(word)))


def stale_fe_count_c1(t1, in_dec1_probe):
    if not in_dec1_probe:
        return sum(1 for x in t1 if x in ("F", "E", "H1"))
    end = len(t1)
    while end > 0 and t1[end - 1] == "P":
        end -= 1
    if end > 0 and t1[end - 1] in ("F", "E"):
        kind = t1[end - 1]
        j = end
        while j > 0 and t1[j - 1] == kind:
            j -= 1
        end = j
    return sum(1 for x in t1[:end] if x in ("F", "E", "H1"))


def stale_fe_count_c2(t2, in_dec2_probe):
    return stale_fe_count_c1(t2[::-1], in_dec2_probe)


# ---------------------------------------------------------------------------
# 2-letter morphism lift to symmetric Paun circular splicing S_hat (Lemma 4)
# ---------------------------------------------------------------------------
def phi(word):
    out = []
    for ch in word:
        out.append("L:" + ch)
        out.append("R:" + ch)
    return tuple(out)


def canon_circ(w):
    """Canonical representative of circular word ~w (min cyclic shift)."""
    n = len(w)
    best = w
    for i in range(1, n):
        rot = w[i:] + w[:i]
        if rot < best:
            best = rot
    return best


def lift_to_paun_circular(alphabet, donors, init_word, flat_rules):
    """Construct finite symmetric Paun circular splicing system S_hat = (A_hat, I_hat, R_hat)."""
    a_hat = set()
    for ch in alphabet:
        a_hat.add("L:" + ch)
        a_hat.add("R:" + ch)
    donor_circs = {canon_circ(("L:" + c, "R:" + c)) for c in donors}
    init_circ = canon_circ(phi(init_word))
    i_hat = {init_circ} | donor_circs

    r_hat_set = set()
    r_hat = []
    for alpha, beta, c in flat_rules:
        u1, u2 = phi(alpha), phi(beta)
        u3, u4 = ("R:" + c,), ("L:" + c,)
        for r in ((u1, u2, u3, u4), (u3, u4, u1, u2)):
            if r not in r_hat_set:
                r_hat_set.add(r)
                r_hat.append(r)
    return a_hat, donor_circs, init_circ, i_hat, r_hat


def audit_stutter_free_and_circular_syntax(alphabet, donors, init_word, flat_rules, meta):
    assert "[" not in donors and "]" not in donors
    assert alphabet == donors | {"[", "]"}
    assert is_circular_stutter_free(init_word)
    for alpha, beta, c in flat_rules:
        assert c in donors
        assert len(alpha) >= 1 and len(beta) >= 1
        assert "]" not in alpha
        assert "[" not in beta
        assert "[" not in alpha[1:]
        assert "]" not in beta[:-1]

    c1_cells, c2_cells = build_cell_tables(meta)
    ctrls = sorted(allowed_ctrl_templates(meta), key=lambda x: -len(x[2]))

    # Exhaustively audit internal stutter-freeness and all 4 boundary disjointnesses!
    first_c1 = set()
    last_c1 = set()
    for tok in c1_cells:
        assert is_linear_stutter_free(tok), f"stutter in C1 cell {tok}"
        assert "[" not in tok and "]" not in tok
        first_c1.add(tok[0])
        last_c1.add(tok[-1])

    first_c2 = set()
    last_c2 = set()
    for tok in c2_cells:
        assert is_linear_stutter_free(tok), f"stutter in C2 cell {tok}"
        assert "[" not in tok and "]" not in tok
        first_c2.add(tok[0])
        last_c2.add(tok[-1])

    first_ctrl = set()
    last_ctrl = set()
    for _, _, cseq, _, _ in ctrls:
        assert is_linear_stutter_free(cseq), f"stutter in CTRL {cseq}"
        assert "[" not in cseq and "]" not in cseq
        first_ctrl.add(cseq[0])
        last_ctrl.add(cseq[-1])

    assert (last_c1 & first_c1) == set(), f"C1-C1 boundary overlap: {last_c1 & first_c1}"
    assert (last_c2 & first_c2) == set(), f"C2-C2 boundary overlap: {last_c2 & first_c2}"
    assert (last_c1 & first_ctrl) == set(), f"C1-CTRL boundary overlap: {last_c1 & first_ctrl}"
    assert (last_ctrl & first_c2) == set(), f"CTRL-C2 boundary overlap: {last_ctrl & first_c2}"

    # Verify Paun circular lift syntax (explicit symmetry + site length >= 4 > 2 = |donor|)
    a_hat, donor_circs, init_circ, i_hat, r_hat = lift_to_paun_circular(
        alphabet, donors, init_word, flat_rules
    )
    r_hat_set = set(r_hat)
    for u1, u2, u3, u4 in r_hat:
        assert (u3, u4, u1, u2) in r_hat_set, "R_hat must be explicitly symmetric"
        assert (len(u1) + len(u2) >= 4 and len(u3) + len(u4) == 2) or (
            len(u1) + len(u2) == 2 and len(u3) + len(u4) >= 4
        )
    return c1_cells, c2_cells, ctrls, a_hat, donor_circs, init_circ, i_hat, r_hat


def run_true_paun_circular_bfs(i_hat, donor_circs, r_hat, cap=50000, require_exhaust=True):
    """Brute-force Paun circular splicing BFS with ZERO #_[=1 or donor shortcuts.

    Evaluates ALL ordered pairs (W', W'') in L x L (including (W, W)), ALL cyclic
    rotations, and ALL symmetric rules in R_hat. Also tracks multi-bracket words,
    donor-donor splices, and self-splicing matches (one word matching both sides
    of some rule).
    """
    left_idx = {}
    right_idx = {}
    for rid, (u1, u2, u3, u4) in enumerate(r_hat):
        left_idx.setdefault((u1[-1], u2[0]), []).append(rid)
        right_idx.setdefault((u3[-1], u4[0]), []).append(rid)

    def match_left(w):
        n = len(w)
        ww = w + w
        res = {}
        for i in range(n):
            rids = left_idx.get((w[i], w[(i + 1) % n]))
            if not rids:
                continue
            for rid in rids:
                u1, u2, _, _ = r_hat[rid]
                l1, l2 = len(u1), len(u2)
                if l1 + l2 > n:
                    continue
                s1 = (i + 1 - l1) % n
                if ww[s1:s1 + l1] == u1 and ww[i + 1:i + 1 + l2] == u2:
                    res.setdefault(rid, []).append(ww[i + 1:i + 1 + n])
        return res

    def match_right(w):
        n = len(w)
        ww = w + w
        res = {}
        for i in range(n):
            rids = right_idx.get((w[i], w[(i + 1) % n]))
            if not rids:
                continue
            for rid in rids:
                _, _, u3, u4 = r_hat[rid]
                l3, l4 = len(u3), len(u4)
                if l3 + l4 > n:
                    continue
                s3 = (i + 1 - l3) % n
                if ww[s3:s3 + l3] == u3 and ww[i + 1:i + 1 + l4] == u4:
                    res.setdefault(rid, []).append(ww[i + 1:i + 1 + n])
        return res

    seen = set(i_hat)
    q = deque(sorted(i_hat))
    by_left = {}
    by_right = {}
    multi_br = 0
    donor_donor = 0
    self_sp = 0

    while q:
        w = q.popleft()
        if w.count("L:[") >= 2:
            multi_br += 1
        lm = match_left(w)
        rm = match_right(w)
        for rid in lm:
            if rid in rm:
                self_sp += 1

        new_words = set()
        for rid, s1_list in lm.items():
            for w2, s2 in by_right.get(rid, ()):
                if w in donor_circs and w2 in donor_circs:
                    donor_donor += 1
                for s1 in s1_list:
                    new_words.add(canon_circ(s1 + s2))
        for rid, s2_list in rm.items():
            for w1, s1 in by_left.get(rid, ()):
                if w1 in donor_circs and w in donor_circs:
                    donor_donor += 1
                for s2 in s2_list:
                    new_words.add(canon_circ(s1 + s2))
        for rid in lm:
            if rid in rm:
                for s1 in lm[rid]:
                    for s2 in rm[rid]:
                        new_words.add(canon_circ(s1 + s2))

        for nw in sorted(new_words):
            if nw not in seen:
                if len(seen) >= cap:
                    if require_exhaust:
                        raise AssertionError(f"circular BFS exceeded cap {cap}")
                    q.clear()
                    break
                seen.add(nw)
                q.append(nw)

        for rid, s1_list in lm.items():
            for s1 in s1_list:
                by_left.setdefault(rid, []).append((w, s1))
        for rid, s2_list in rm.items():
            for s2 in s2_list:
                by_right.setdefault(rid, []).append((w, s2))

    return seen, multi_br, donor_donor, self_sp


# ---------------------------------------------------------------------------
# Verification Suites
# ---------------------------------------------------------------------------
def test_wrap_2cm():
    print("[1] Testing 6-prime deterministic 2CM wrapper wrap_2cm (Lemma 1)...")
    m_halt0 = {0: ("HALT",)}
    w0, q0, qeq0 = wrap_2cm(m_halt0)
    for n in (0, 1):
        h, steps, _, ev = run_2cm(w0, q0, ipow(3, n), 0, 50000, q_eq=qeq0)
        assert h, f"m_halt0 n={n} failed to halt"
        for c1, c2 in ev:
            assert is_pow2_times(c1 + c2, ipow(3, n))
        print(f"    M_halt0(n={n}): HALT in {steps} steps, eq_visits={len(ev)}")

    m_halt1 = {
        0: ("INC1", 1),
        1: ("INC2", 2),
        2: ("DEC1", 3, 2),
        3: ("DEC2", 4, 3),
        4: ("HALT",),
    }
    w1, q1, qeq1 = wrap_2cm(m_halt1)
    h, steps, _, ev = run_2cm(w1, q1, 1, 0, 3000000, q_eq=qeq1)
    assert h, "m_halt1 n=0 failed to halt"
    for c1, c2 in ev:
        assert is_pow2_times(c1 + c2, 1)
    assert (1, 1) in ev and (2, 2) in ev and (4, 4) in ev
    print(f"    M_halt1(n=0): HALT in {steps} steps, eq_visits={len(ev)}, (2^k,2^k) k=0,1,2 seen")

    m_even = {
        0: ("DEC1", 1, 2),
        1: ("DEC1", 0, 3),
        2: ("HALT",),
        3: ("INC1", 3),
    }
    we, qe, qeqe = wrap_2cm(m_even)
    h0, st0, _, ev0 = run_2cm(we, qe, 1, 0, 50000, q_eq=qeqe)
    assert h0 and (1, 1) in ev0
    for c1, c2 in ev0:
        assert is_pow2_times(c1 + c2, 1)
    print(f"    M_even(n=0): HALT in {st0} steps, eq_visits={len(ev0)}")

    h1, st1, _, ev1 = run_2cm(we, qe, 3, 0, 500000, q_eq=qeqe)
    assert not h1 and (3, 3) in ev1 and (6, 6) in ev1
    for c1, c2 in ev1:
        assert is_pow2_times(c1 + c2, 3)
    print(f"    M_even(n=1): DIVERGED ({st1} steps), eq_visits={len(ev1)}, (3,3) & (6,6) seen")

    h2, st2, _, ev2 = run_2cm(we, qe, 9, 0, 20000000, q_eq=qeqe)
    assert h2 and (9, 9) in ev2 and (18, 18) in ev2
    for c1, c2 in ev2:
        assert is_pow2_times(c1 + c2, 9)
    print(f"    M_even(n=2): HALT in {st2} steps, eq_visits={len(ev2)}, (9,9) & (18,18) seen")

    for n in range(4):
        mult = ipow(3, n)
        for i in range(6):
            for j in range(6):
                val = (ipow(2, i) + ipow(2, j)) * mult
                assert is_pow2_times(val, mult) == (i == j)
    print("    Verified (2^i + 2^j)*3^n = 2^m * 3^n (m>=1) iff i == j (0<=n<=3, 0<=i,j<=5).")


def verify_flat_and_circular_machine(label, instrs, init_c1=0, run_full_circ=True, flat_cap=30000, circ_cap=20000, require_exhaust=True):
    alpha, donors, init_w, flat_rules, meta = build_stutter_free_flat(instrs, init_q=0, init_c1=init_c1)
    c1_cells, c2_cells, ctrls, a_hat, donor_circs, init_circ, i_hat, r_hat = (
        audit_stutter_free_and_circular_syntax(alpha, donors, init_w, flat_rules, meta)
    )
    by_cut = index_flat_rules(flat_rules)

    # 1. Flat BFS + stutter-free + Invariant I + Psi1/Psi2 monotonicity
    seen = {init_w}
    q = deque([init_w])
    max_len = len(init_w)
    halted_words = 0
    psi_checks = 0
    parse_cache = {}

    def parsed(w):
        res = parse_cache.get(w)
        if res is None:
            res = check_sf_word_state(w, meta, c1_cells, c2_cells, ctrls)
            parse_cache[w] = res
        return res

    while q:
        w = q.popleft()
        assert is_circular_stutter_free(w), f"{label} stutter found in {w}"
        if len(w) > max_len:
            max_len = len(w)
        if "H" in w:
            halted_words += 1
        info_w, t1_w, t2_w, _, _ = parsed(w)
        in_d1 = info_w[0] == "a_main" and info_w[1][0] == "probe" and meta["instrs"][info_w[1][1]][0] == "DEC1"
        in_d2 = info_w[0] == "a_main" and info_w[1][0] == "probe" and meta["instrs"][info_w[1][1]][0] == "DEC2"
        psi1_w = len(t1_w) + stale_fe_count_c1(t1_w, in_d1)
        psi2_w = len(t2_w) + stale_fe_count_c2(t2_w, in_d2)
        for nxt in sorted(apply_flat_rules(w, by_cut)):
            info_n, t1_n, t2_n, _, _ = parsed(nxt)
            if info_w == info_n:
                psi1_n = len(t1_n) + stale_fe_count_c1(t1_n, in_d1)
                psi2_n = len(t2_n) + stale_fe_count_c2(t2_n, in_d2)
                assert psi1_n <= psi1_w, f"{label} Psi1 grew: {psi1_w} -> {psi1_n} at {info_w}"
                assert psi2_n <= psi2_w, f"{label} Psi2 grew: {psi2_w} -> {psi2_n} at {info_w}"
                psi_checks += 1
            if nxt not in seen:
                if len(seen) >= flat_cap:
                    if require_exhaust:
                        raise AssertionError(f"{label} flat BFS exceeded cap {flat_cap}")
                    q.clear()
                    break
                seen.add(nxt)
                q.append(nxt)

    if require_exhaust:
        assert halted_words > 0, f"{label} found no H words"

    # 2. TRUE UNSHORTCUTTED symmetric Paun circular splicing BFS
    if run_full_circ:
        circ_seen, multi_br, donor_donor, self_sp = run_true_paun_circular_bfs(
            i_hat, donor_circs, r_hat, cap=circ_cap, require_exhaust=require_exhaust
        )
        assert multi_br == 0, f"{label} produced {multi_br} multi-bracket words!"
        assert donor_donor == 0, f"{label} had {donor_donor} donor-donor splices!"
        assert self_sp == 0, f"{label} had {self_sp} self-splicing matches!"
        if require_exhaust:
            expected_circ = {canon_circ(phi(w)) for w in seen} | donor_circs
            assert circ_seen == expected_circ, f"{label} L_C != ~phi(L_F_br) U D!"
            print(
                f"    {label:12s} FULL CIRC+FLAT BFS (FINITE!): |L_F_br|={len(seen):5d}, "
                f"|L_C|={len(circ_seen):5d} (donors={len(donor_circs)}), H={halted_words:3d}, "
                f"psi_checks={psi_checks:5d}, multi_br=0, d_d=0, self_sp=0, EXACT_EQ=True"
            )
        else:
            # Verify EVERY circular word discovered within bounded cap decodes via K_pin & phi^{-1}
            # into a stutter-free bracketed word satisfying invariant I!
            for cw in circ_seen:
                if cw in donor_circs:
                    continue
                nc = len(cw)
                cww = cw + cw
                pinned = [
                    cww[i:i + nc]
                    for i in range(nc)
                    if cww[i] == "L:[" and cww[i + 1] == "R:[" and "L:[" not in cww[i + 2:i + nc]
                ]
                assert len(pinned) == 1, f"{label} bad circular pinning"
                pw = pinned[0]
                assert (len(pw) % 2) == 0
                dec = tuple(pw[j][2:] for j in range(0, len(pw), 2))
                assert phi(dec) == pw and is_circular_stutter_free(dec)
                parsed(dec)
            print(
                f"    {label:12s} bounded CIRC+FLAT BFS: flat={len(seen)}, circ={len(circ_seen)}, "
                f"psi_checks={psi_checks}, multi_br=0, d_d=0, self_sp=0, circ_inv_I=OK"
            )
    else:
        tag = "FULL FLAT BFS (FINITE!)" if require_exhaust else "bounded FLAT BFS"
        print(
            f"    {label:12s} {tag}: |L_F_br|={len(seen):5d}, max_len={max_len}, "
            f"H={halted_words:3d}, psi_checks={psi_checks:5d}, stutters=0"
        )
    return psi_checks


def test_full_circular_and_flat_bfs():
    print("[2] Testing TRUE unshortcutted symmetric Paun circular BFS + stutter-free Psi audit...")
    tot_psi = 0
    # 6 halting machines with FULL EXHAUSTIVE TRUE CIRCULAR BFS (all pairs, all cyclic shifts!)
    tot_psi += verify_flat_and_circular_machine("M_d1z",  {0: ("DEC1", 1, 1), 1: ("HALT",)}, init_c1=0)
    tot_psi += verify_flat_and_circular_machine("M_d2z",  {0: ("DEC2", 1, 1), 1: ("HALT",)}, init_c1=0)
    tot_psi += verify_flat_and_circular_machine("M_d1p",  {0: ("DEC1", 1, 1), 1: ("HALT",)}, init_c1=1)
    tot_psi += verify_flat_and_circular_machine("M_i1d1", {0: ("INC1", 1), 1: ("DEC1", 2, 2), 2: ("HALT",)}, init_c1=1)
    tot_psi += verify_flat_and_circular_machine("M_i2d2", {0: ("INC2", 1), 1: ("DEC2", 2, 2), 2: ("HALT",)}, init_c1=0)
    tot_psi += verify_flat_and_circular_machine("M_i2i2", {0: ("INC2", 1), 1: ("INC2", 2), 2: ("DEC2", 3, 3), 3: ("HALT",)}, init_c1=2)

    # Looping halting machine (exercises time-indexed (t, stage) strict linear order):
    # Full exhaustive flat BFS + bounded true circular BFS cross-check!
    tot_psi += verify_flat_and_circular_machine(
        "M_loop_d1_c1", {0: ("DEC1", 0, 1), 1: ("HALT",)}, init_c1=1, run_full_circ=False, flat_cap=30000, require_exhaust=True
    )
    verify_flat_and_circular_machine(
        "M_loop_circ", {0: ("DEC1", 0, 1), 1: ("HALT",)}, init_c1=1, run_full_circ=True, flat_cap=2000, circ_cap=600, require_exhaust=False
    )

    # Combined M_all exercising all 7 rule families together
    m_all = {
        0: ("INC1", 1),
        1: ("INC2", 2),
        2: ("DEC1", 3, 2),
        3: ("DEC1", 3, 4),
        4: ("DEC2", 5, 4),
        5: ("DEC2", 5, 6),
        6: ("HALT",),
    }
    tot_psi += verify_flat_and_circular_machine(
        "M_all", m_all, init_c1=0, run_full_circ=True, flat_cap=2000, circ_cap=400, require_exhaust=False
    )
    print(f"    Total verified intra-substep Psi1/Psi2 monotonicity checks: {tot_psi}")


def test_circular_myhill_nerode():
    print("[3] Testing direct CIRCULAR Myhill-Nerode separation on Lin(L_C(S_hat)) intersect K_pin...")
    # Diagonal INC-only checkpoint machine: q_eq=2 visits (1,1), (2,2), (3,3), ...
    m_diag = {
        0: ("INC1", 1),
        1: ("INC2", 2),
        2: ("INC1", 1),
    }
    alpha_d, donors_d, init_d, flat_rules_d, meta_d = build_stutter_free_flat(m_diag, init_q=0, init_c1=0)
    c1_d, c2_d, ctrls_d, a_hat_d, donor_circs_d, init_circ_d, i_hat_d, r_hat_d = (
        audit_stutter_free_and_circular_syntax(alpha_d, donors_d, init_d, flat_rules_d, meta_d)
    )
    s_eq_d = meta_d["name_to_id"][("main", 2)]
    a_eq_d = meta_d["a"][:s_eq_d + 1]

    # Index Paun circular rules to perform REAL circular splicing steps!
    left_idx = {}
    for rid, (u1, u2, u3, u4) in enumerate(r_hat_d):
        if len(u3) + len(u4) == 2:
            left_idx.setdefault((u1[-1], u2[0]), []).append(rid)

    def circ_step_all(w_circ):
        """Apply every applicable Paun circular rule (w_circ, donor) -> ~w_new."""
        n = len(w_circ)
        ww = w_circ + w_circ
        out = set()
        for i in range(n):
            rids = left_idx.get((w_circ[i], w_circ[(i + 1) % n]))
            if not rids:
                continue
            for rid in rids:
                u1, u2, u3, u4 = r_hat_d[rid]
                l1, l2 = len(u1), len(u2)
                if l1 + l2 > n:
                    continue
                s1 = (i + 1 - l1) % n
                if ww[s1:s1 + l1] == u1 and ww[i + 1:i + 1 + l2] == u2:
                    # Splice with donor ~(u4 + u3) in donor_circs_d
                    assert canon_circ(u4 + u3) in donor_circs_d
                    strand1 = ww[i + 1:i + 1 + n]
                    out.add(canon_circ(strand1 + u4 + u3))
        return sorted(out)

    def pin_and_decode(w_circ):
        """Intersect Lin({w_circ}) with K_pin = L:[ R:[ (A_hat minus {L:[, R:[})^* and decode phi^{-1}."""
        n = len(w_circ)
        ww = w_circ + w_circ
        pinned = []
        for i in range(n):
            rot = ww[i:i + n]
            if rot[0] == "L:[" and rot[1] == "R:[" and "L:[" not in rot[2:] and "R:[" not in rot[2:]:
                pinned.append(rot)
        assert len(pinned) == 1, f"expected unique pinned rotation, got {len(pinned)}"
        pword = pinned[0]
        assert (len(pword) % 2) == 0
        decoded = []
        for j in range(0, len(pword), 2):
            assert pword[j].startswith("L:") and pword[j + 1].startswith("R:")
            ch = pword[j][2:]
            assert pword[j + 1][2:] == ch
            decoded.append(ch)
        return pword, tuple(decoded)

    # Derive real circular words ~phi(w_1), ~phi(w_2), ~phi(w_3) in L_C(S_hat_{m_diag}) via real Paun splicing!
    wc = init_circ_d
    diag_circ = {}
    for _ in range(12):
        pword, dec = pin_and_decode(wc)
        info_c, t1_c, t2_c, wt1_c, wt2_c = check_sf_word_state(dec, meta_d, c1_d, c2_d, ctrls_d)
        if info_c == ("a_main", ("main", 2)):
            assert wt1_c == wt2_c
            assert all(x in ("A", "U") for x in t1_c) and all(x in ("B", "U") for x in t2_c)
            diag_circ[wt1_c] = (wc, pword, dec)
            if len(diag_circ) >= 3:
                break
        # Advance one 2CM instruction via real Paun circular splicing rules
        nxts = circ_step_all(wc)
        wc = [nw for nw in nxts if check_sf_word_state(pin_and_decode(nw)[1], meta_d, c1_d, c2_d, ctrls_d)[0][0] == "J1"][0]
        for _step in range(300):
            dec_now = pin_and_decode(wc)[1]
            if check_sf_word_state(dec_now, meta_d, c1_d, c2_d, ctrls_d)[0][0] == "a_main":
                break
            wc = circ_step_all(wc)[0]
        else:
            raise AssertionError("circular step timeout")

    assert set(diag_circ) >= {1, 2, 3}

    # Split each phi(w_k) into phi(u_k) and phi(v_k) right after phi(a_eq_d)
    phi_aeq = phi(a_eq_d)
    parts = {}
    for k in (1, 2, 3):
        _, pword, dec = diag_circ[k]
        lp = len(a_eq_d)
        body = dec[1:-1]
        found = None
        for idx in range(len(body) - lp + 1):
            if body[idx:idx + lp] == a_eq_d:
                if parse_cells(body[:idx], c1_d) is not None and parse_cells(body[idx + lp:], c2_d) is not None:
                    u_k = dec[:1 + idx + lp]
                    v_k = dec[1 + idx + lp:]
                    assert phi(u_k) + phi(v_k) == pword
                    assert phi(u_k)[-len(phi_aeq):] == phi_aeq
                    found = (u_k, v_k, phi(u_k), phi(v_k))
                    break
        assert found is not None
        parts[k] = found

    # Verify all 9 combinations phi(u_i) + phi(v_j): in K_pin, unique decode u_i + v_j,
    # unique parse (q_eq=2, i, j) -> rejected by (I1) whenever i != j!
    for i in (1, 2, 3):
        for j in (1, 2, 3):
            ui, _, pui, _ = parts[i]
            _, vj, _, pvj = parts[j]
            combined_phi = pui + pvj
            assert combined_phi[0] == "L:[" and combined_phi[1] == "R:["
            assert "L:[" not in combined_phi[2:] and "R:[" not in combined_phi[2:]
            _, dec_ij = pin_and_decode(canon_circ(combined_phi))
            assert dec_ij == ui + vj
            inf, _, _, c1_ij, c2_ij = check_sf_word_state(dec_ij, meta_d, c1_d, c2_d, ctrls_d)
            assert inf == ("a_main", ("main", 2))
            assert (c1_ij, c2_ij) == (i, j)
            if i != j:
                assert c1_ij != c2_ij

    # Also verify m_inf 2^m-sum checkpoint under the circular lift
    m_inf = {
        0: ("INC1", 1),
        1: ("DEC1", 2, 3),
        2: ("INC2", 1),
        3: ("DEC2", 4, 5),
        4: ("INC1", 3),
        5: ("DEC1", 6, 8),
        6: ("INC2", 7),
        7: ("INC2", 5),
        8: ("DEC2", 9, 1),
        9: ("INC1", 8),
    }
    h, _, _, ev = run_2cm(m_inf, 0, 1, 0, 200, q_eq=1)
    assert not h and (1, 1) in ev and (2, 2) in ev and (4, 4) in ev
    for c1v, c2v in ev:
        assert is_pow2_times(c1v + c2v, 1)
    alpha_i, donors_i, init_i, rules_i, meta_i = build_stutter_free_flat(m_inf, init_q=0, init_c1=1)
    c1_i, c2_i, ctrls_i, _, _, _, _, _ = audit_stutter_free_and_circular_syntax(
        alpha_i, donors_i, init_i, rules_i, meta_i
    )
    a_eq_i = meta_i["a"][:meta_i["name_to_id"][("main", 1)] + 1]
    u_a, u_b = meta_i["u_a"], meta_i["u_b"]
    u1 = ("[",) + u_a + ("A1", "A2") + a_eq_i
    v1 = ("B1", "B2") + u_b + ("]",)
    u2 = ("[",) + u_a + ("A1", "A2", "A1", "A2") + a_eq_i
    v2 = ("B1", "B2", "B1", "B2") + u_b + ("]",)
    for uu, vv, ec1, ec2 in ((u1, v1, 1, 1), (u2, v2, 2, 2), (u1, v2, 1, 2), (u2, v1, 2, 1)):
        pword = phi(uu) + phi(vv)
        assert pword[0] == "L:[" and pword[1] == "R:[" and "L:[" not in pword[2:]
        _, dec = pin_and_decode(canon_circ(pword))
        assert dec == uu + vv
        inf, _, _, wt1, wt2 = check_sf_word_state(dec, meta_i, c1_i, c2_i, ctrls_i)
        assert inf == ("a_main", ("main", 1)) and (wt1, wt2) == (ec1, ec2)
        assert is_pow2_times(wt1 + wt2, 1) == (ec1 == ec2)
    print("    Derived real circular words ~phi(w_k) (k=1,2,3) in L_C(S_hat_{m_diag}); all 6 cross-words rejected!")
    print("    Confirmed circular m_inf 2^m-sum checkpoint: phi(u_i)phi(v_j) in K_pin uniquely decodes & separates i != j.")


def ast_hygiene_check():
    print("[4] Running AST hygiene check...")
    with open(__file__, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=__file__)
    divs = 0
    pows = 0
    floats = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            divs += 1
        elif isinstance(node, ast.Pow):
            pows += 1
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
    assert divs == 0 and pows == 0 and floats == 0, f"divs={divs} pows={pows} floats={floats}"
    print(f"    AST OK: ast.Div={divs}, ast.Pow={pows}, floats={floats}")


if __name__ == "__main__":
    test_wrap_2cm()
    test_full_circular_and_flat_bfs()
    test_circular_myhill_nerode()
    ast_hygiene_check()
    print("ALL VERIFICATION CHECKS PASSED.")
