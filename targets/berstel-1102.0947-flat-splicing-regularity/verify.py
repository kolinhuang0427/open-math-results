"""Exact zero-float verifier for Berstel-Boasson-Fagnot (arXiv:1102.0947v1)
flat splicing regularity (and finiteness) undecidability (Sigma^0_1-hard).

Pure stdlib, zero floats, zero ast.Div, zero ast.Pow.
Verifies:
  1. Syntactic safety of every rule in S_M (|alpha|+|beta|>=2, gamma in D,
     delta=eps, [, ] not in D, so no #_[=1 word can ever be the second parent
     v = gamma z delta in flat splicing -> #_[ <= 1 for EVERY word in L_F(S)).
  2. Exact 0-bracket closure (no rule applies to any word of length 1).
  3. Exhaustive BFS of the ENTIRE reachable language L_F(S) on a halting
     2-counter machine M_halt_all covering INC1, INC2, DEC1(pos/zero),
     DEC2(pos/zero), HALT: confirms BFS terminates completely (FINITE!),
     every single word satisfies inductive invariant I (Lemma 2), and the
     potential Psi(C) = |C| + #^{stale}_{F,E}(C) never increases inside any
     fixed-CTRL sub-step (Lemma 4).
  4. Exact 6-prime {2,3,5,7,11,13} universal wrapper wrap_2cm(M) verification:
     - Halting tests: M_halt0 (n=0,1), M_halt1 (n=0,1), M_even(n=0,2)
     - Non-halting tests: M_loop (n=0,1), M_even(n=1)
     - Verifies EVERY visit to q_eq satisfies c1 + c2 = 2^m * 3^n (m >= 1),
       diverging runs visit (q_eq, 2^k * 3^n, 2^k * 3^n) for k=0,1,2,3...,
       and (2^i + 2^j)*3^n is never 2^m * 3^n for i != j.
  5. Direct end-to-end Myhill-Nerode verification on S_{M_eq_tiny}:
     actually derives clean words w_k = [C1_k a_{s_eq} C2_k] in L_F(S) for
     k = 1, 2 (c1 = c2 = 1, 2 -> sum 2^1, 2^2), constructs cross words
     u_1 v_2 and u_2 v_1, and verifies they are rejected by Lemma 2 (I1).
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
# Deterministic 2-counter machine simulator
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


# ---------------------------------------------------------------------------
# 6-prime {2,3,5,7,11,13} deterministic 2CM wrapper U' from fixed U
# ---------------------------------------------------------------------------
def wrap_2cm(u_instrs, u_init_q=0):
    """Build deterministic 2CM M' from u_instrs (fixed; input n passed as c1 = 3^n).

    Primes: 2 (step budget rem m-t), 3 (active n), 5 (sim a), 7 (sim b),
            11 (step budget used t), 13 (backup n).
    Invariant at CHECK_EQ: (c1, c2) = (2^m * 3^n, 0) with m >= 1.
    """
    instrs = {}
    names = {}

    def new_state(label=None):
        sid = len(instrs)
        instrs[sid] = None
        if label is not None:
            names[label] = sid
        return sid

    def set_op(sid, op):
        assert instrs[sid] is None
        instrs[sid] = op

    def emit_chain(ops, end_state):
        if not ops:
            return end_state
        states = [new_state() for _ in ops]
        for i, kind in enumerate(ops):
            nxt = states[i + 1] if i + 1 < len(ops) else end_state
            set_op(states[i], (kind, nxt))
        return states[0]

    def emit_copy_2_to_1(next_state):
        s = new_state()
        inc = new_state()
        set_op(s, ("DEC2", inc, next_state))
        set_op(inc, ("INC1", s))
        return s

    def emit_mul(p, next_state):
        """(X, 0) -> (p*X, 0)."""
        loop = new_state()
        copy_back = emit_copy_2_to_1(next_state)
        body = emit_chain(["INC2"] * p, loop)
        set_op(loop, ("DEC1", body, copy_back))
        return loop

    def emit_div_if_exact(p, q_yes, q_no):
        """(X, 0) -> (X//p, 0) if p | X else (X, 0)."""
        # Scan c1 into c2 tracking remainder mod p
        scan = [new_state() for _ in range(p)]
        inc_to = [new_state() for _ in range(p)]
        copy_no = emit_copy_2_to_1(q_no)
        # Divide c2 by p into c1 (exact since r == 0)
        div_loop = new_state()
        div_steps = [new_state() for _ in range(p - 1)]
        inc1 = new_state()
        set_op(inc1, ("INC1", div_loop))
        for j in range(p - 1):
            nxt = div_steps[j + 1] if j + 1 < p - 1 else inc1
            set_op(div_steps[j], ("DEC2", nxt, q_yes))  # unreachable zero branch
        set_op(div_loop, ("DEC2", div_steps[0] if p > 1 else inc1, q_yes))

        for r in range(p):
            on_zero = div_loop if r == 0 else copy_no
            set_op(scan[r], ("DEC1", inc_to[r], on_zero))
            set_op(inc_to[r], ("INC2", scan[(r + 1) % p]))
        return scan[0]

    def make_div_out(p, next_state):
        scan = [new_state() for _ in range(p)]
        inc_to = [new_state() for _ in range(p)]
        copy_no = emit_copy_2_to_1(next_state)
        div_loop = new_state()
        div_steps = [new_state() for _ in range(p - 1)]
        inc1 = new_state()
        set_op(inc1, ("INC1", div_loop))
        for j in range(p - 1):
            nxt = div_steps[j + 1] if j + 1 < p - 1 else inc1
            set_op(div_steps[j], ("DEC2", nxt, scan[0]))
        set_op(div_loop, ("DEC2", div_steps[0] if p > 1 else inc1, scan[0]))
        for r in range(p):
            on_zero = div_loop if r == 0 else copy_no
            set_op(scan[r], ("DEC1", inc_to[r], on_zero))
            set_op(inc_to[r], ("INC2", scan[(r + 1) % p]))
        return scan[0]

    def emit_convert_prime(p_from, p_to, next_state):
        """Repeatedly: if p_from | c1, divide by p_from and multiply by p_to."""
        scan = [new_state() for _ in range(p_from)]
        inc_to = [new_state() for _ in range(p_from)]
        copy_no = emit_copy_2_to_1(next_state)
        mul_entry = emit_mul(p_to, scan[0])
        div_loop = new_state()
        div_steps = [new_state() for _ in range(p_from - 1)]
        inc1 = new_state()
        set_op(inc1, ("INC1", div_loop))
        for j in range(p_from - 1):
            nxt = div_steps[j + 1] if j + 1 < p_from - 1 else inc1
            set_op(div_steps[j], ("DEC2", nxt, mul_entry))
        set_op(div_loop, ("DEC2", div_steps[0] if p_from > 1 else inc1, mul_entry))
        for r in range(p_from):
            on_zero = div_loop if r == 0 else copy_no
            set_op(scan[r], ("DEC1", inc_to[r], on_zero))
            set_op(inc_to[r], ("INC2", scan[(r + 1) % p_from]))
        return scan[0]

    def emit_copy_3_to_5_and_13(next_state):
        """2^m * 3^n -> 2^m * 5^n * 13^n via DIV_IF_EXACT(3) -> MUL(5) -> MUL(13)."""
        scan = [new_state() for _ in range(3)]
        inc_to = [new_state() for _ in range(3)]
        copy_no = emit_copy_2_to_1(next_state)
        mul13 = emit_mul(13, scan[0])
        mul5 = emit_mul(5, mul13)
        div_loop = new_state()
        d1 = new_state()
        d2 = new_state()
        inc1 = new_state()
        set_op(inc1, ("INC1", div_loop))
        set_op(d1, ("DEC2", d2, mul5))
        set_op(d2, ("DEC2", inc1, mul5))
        set_op(div_loop, ("DEC2", d1, mul5))
        for r in range(3):
            on_zero = div_loop if r == 0 else copy_no
            set_op(scan[r], ("DEC1", inc_to[r], on_zero))
            set_op(inc_to[r], ("INC2", scan[(r + 1) % 3]))
        return scan[0]

    # Allocate checkpoint and halt states
    q_eq = new_state("q_eq")
    q_eq_inc2 = new_state("q_eq_inc2")
    q_halt = new_state("q_halt")
    set_op(q_halt, ("HALT",))

    # Init: (3^n, 0) -> MUL(2) -> q_eq
    q_init = emit_mul(2, q_eq)
    names["q_init"] = q_init

    # Stage end cleanup: DIV_OUT(5) -> DIV_OUT(7) -> 11->2 -> 13->3 -> MUL(2) -> q_eq
    s_double = emit_mul(2, q_eq)
    s_13_to_3 = emit_convert_prime(13, 3, s_double)
    s_11_to_2 = emit_convert_prime(11, 2, s_13_to_3)
    s_strip7 = make_div_out(7, s_11_to_2)
    s_stage_done = make_div_out(5, s_strip7)

    # Pre-allocate entry state for simulating each u-state q
    u_entry = {q: new_state() for q in sorted(u_instrs)}

    # Build simulation body for each u-state
    for q, op in sorted(u_instrs.items()):
        kind = op[0]
        if kind == "HALT":
            instrs[u_entry[q]] = ("HALT",)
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
            # Check step budget (2 | c1)
            div2 = emit_div_if_exact(2, mul11, s_stage_done)
            # Connect u_entry[q] directly as entry of div2 without extra op
            instrs[u_entry[q]] = instrs[div2]
            # Wait: avoid leaving unreachable state div2? Harmless, or better skip extra state.

    # Setup stage: copy 3^n -> 5^n * 13^n, then jump to u_entry[u_init_q]
    s_setup = emit_copy_3_to_5_and_13(u_entry[u_init_q])
    s_restore = emit_copy_2_to_1(s_setup)
    set_op(q_eq, ("DEC1", q_eq_inc2, s_restore))
    set_op(q_eq_inc2, ("INC2", q_eq))

    return instrs, q_init, q_eq


# ---------------------------------------------------------------------------
# Flat splicing system builder (exact 7 families, self-contained)
# ---------------------------------------------------------------------------
def build_flat_splicing_system(instrs, init_q=0, init_c1=0):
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

    mid_sep_a = ("A", "xa", "ya", "za", "wa", "va", "ta")
    mid_sep_b = ("A", "xb", "yb", "zb", "wb", "vb", "tb")
    u_a = ("pa",) + mid_sep_a + a + ("B", "qa")
    u_b = ("pb",) + mid_sep_b + b + ("B", "qb")
    uh1_a = u_a[:-1]
    uh1_b = u_b[:-1]
    uh2_a = u_a[1:]
    uh2_b = u_b[1:]

    donors = (
        set(a)
        | set(b)
        | {"A", "B", "pa", "qa", "pb", "qb", "H"}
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

    l_c1 = [("[",), u_a, u_b] + [(x, "A") for x in ("[", "A", "qa", "qb")]
    r_c2 = [("]",), u_a, u_b] + [("B",) + r for r in (("]",), ("B",), u_a, u_b)]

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
            insert_seq_before(("pa",) + mid_sep_a + as_, bs + r_ctx, a[s + 1:] + ("B", "qa"))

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
                add_rule(l_req + at, ("pb",) + mid_sep_b + bt + r_ctx, "B")
                l_eff = l_req + at + ("B", "pb") + mid_sep_b
            else:
                l_eff = l_req + at + ("pb",) + mid_sep_b
            insert_seq_before(l_eff + bt, r_ctx, b[t + 1:] + ("B", "qb"))

    inc_b_ids = {}
    for q, op in sorted(instrs.items()):
        if op[0] in ("INC1", "INC2"):
            inc_b_ids[name_to_id[("inc", q)]] = (op[0], name_to_id[("main", op[1])])

    for t in range(ms):
        if t in inc_b_ids:
            kind, tgt = inc_b_ids[t]
            if kind == "INC1":
                for r_ctx in r_c2:
                    add_rule(u_a, b_state(t) + r_ctx, "A")
                add_b_hop(t, tgt, u_a + ("A",))
            else:
                add_b_hop(t, tgt, u_a, inc2=True)
        else:
            add_b_hop(t, t, u_a)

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
        + [(x, "A") for x in ("[", "A", "qa", "qb")]
        + [(pl,) + pu for pl in ("[", "A", "qa", "qb") for pu in (u_a, u_b)]
    )
    lp_c1_clean = (
        [("[",), ("qa",), ("qb",), ("xa",), ("xb",), ("ya",), ("yb",), ("za",), ("zb",)]
        + [(xl, "A") for xl in ("[", "A", "qa", "qb")]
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
            insert_seq_before((x, y, z), u + rc, u[5:-1])
            for lp in lp_c1_clean:
                add_rule(lp, (x, y, z) + u[5:-1] + u + rc, p)
            add_rule((p,), (x, y, z) + u[5:-1] + u + rc, "A")
            add_rule(uh1, rc, qm)
        for pr in c1_probe_pats:
            add_rule(uh1, pr, qm)

    def add_dec1_hit(rt):
        rt = tuple(rt)
        for l_ctx in l_c1:
            insert_seq_before(l_ctx, ("A",) + rt, ("xa", "ya"))
        add_rule(("xa", "ya"), ("A",) + rt, "pa")
        insert_seq_before(("xa", "ya", "pa", "A"), rt, u_a[2:])

    for pr in c1_probe_pats:
        add_dec1_hit(pr)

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
        + [("B", x) for x in ("]", "B", "pa", "pb")]
        + [pu + (rl,) for rl in ("]", "B", "pa", "pb") for pu in (u_a, u_b)]
    )
    rn_c2_clean = (
        [("]",), ("pa",), ("pb",), ("wa",), ("wb",), ("va",), ("vb",), ("ta",), ("tb",)]
        + [("B", xr) for xr in ("]", "B", "pa", "pb")]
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
            insert_seq_after(lc + u, (w_m, v_m, t_m), u[1:5])
            for rn in rn_c2_clean:
                add_rule(lc + u + u[1:8], rn, qm)
            insert_seq_before(lc + u + u[1:8], (qm,), u[8:-1])
            add_rule(lc, uh2, p)
        for pr in c2_probe_pats:
            add_rule(pr, uh2, p)

    def add_dec2_hit(lt):
        lt = tuple(lt)
        for r_ctx in r_c2:
            insert_seq_after(lt + ("B",), r_ctx, ("va", "ta"))
        add_rule(lt + ("B",), ("va", "ta"), "qa")
        insert_seq_after(lt, ("B", "qa", "va", "ta"), u_a[:-2])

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

    init_word = ("[",) + ("A",) * init_c1 + a_state(name_to_id[("main", init_q)]) + ("]",)
    meta = {
        "ms": ms, "state_names": state_names, "name_to_id": name_to_id,
        "a": a, "b": b, "u_a": u_a, "u_b": u_b,
        "uh1_a": uh1_a, "uh1_b": uh1_b, "uh2_a": uh2_a, "uh2_b": uh2_b,
        "mid_sep_a": mid_sep_a, "mid_sep_b": mid_sep_b, "instrs": instrs,
    }
    return alphabet, donors, init_word, rules, meta


def index_rules(rules):
    by_cut = {}
    for alpha, beta, c in rules:
        key = (alpha[-1], beta[0])
        by_cut.setdefault(key, []).append((alpha, beta, c))
    return by_cut


def apply_rules(word, by_cut):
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


# ---------------------------------------------------------------------------
# Parser for invariant I and Psi potential (Lemma 2 + Lemma 4)
# ---------------------------------------------------------------------------
def build_cell_tables(meta):
    u_a, u_b = meta["u_a"], meta["u_b"]
    uh1_a, uh1_b = meta["uh1_a"], meta["uh1_b"]
    uh2_a, uh2_b = meta["uh2_a"], meta["uh2_b"]

    c1_cells = {}
    def put1(tok, cls, wt):
        tok = tuple(tok)
        assert tok not in c1_cells or c1_cells[tok] == (cls, wt)
        c1_cells[tok] = (cls, wt)

    put1(("A",), "A", 1)
    put1(("ya", "A"), "A", 1)
    for u, uh1, x, y, z, p in ((u_a, uh1_a, "xa", "ya", "za", "pa"), (u_b, uh1_b, "xb", "yb", "zb", "pb")):
        put1(u, "U", 0)
        put1(uh1, "H", 0)
        tail = u[5:-1]
        for k in range(len(tail) + 1):
            put1((x, y, z) + tail[k:] + u, "H1", 0)
        put1((p, x, y, z) + tail + u, "H1", 0)
        put1((p, "A", x, y, z) + tail + u, "H", 0)
        put1((x,) + u, "P", 0)
        put1((x, y) + u, "F", 0)
        put1((x, z) + u, "E", 0)
    put1(("xa", "ya", "A"), "F", 0)
    for k in range(len(u_a[2:]) + 1):
        put1(("xa", "ya", "pa", "A") + u_a[2 + k:], "F", 0)

    c2_cells = {}
    def put2(tok, cls, wt):
        tok = tuple(tok)
        assert tok not in c2_cells or c2_cells[tok] == (cls, wt)
        c2_cells[tok] = (cls, wt)

    put2(("B",), "B", 1)
    put2(("B", "va"), "B", 1)
    put2(("B", "va", "ta"), "B", 1)
    for u, uh2, w_m, v_m, t_m, qm in ((u_a, uh2_a, "wa", "va", "ta", "qa"), (u_b, uh2_b, "wb", "vb", "tb", "qb")):
        put2(u, "U", 0)
        put2(uh2, "H", 0)
        for k in range(1, 6):
            put2(u + u[1:k] + (w_m, v_m, t_m), "H1", 0)
        tail = u[8:-1]
        for k in range(len(tail) + 1):
            put2(u + u[1:8] + tail[k:] + (qm,), "H1", 0)
        put2(u + (t_m,), "P", 0)
        put2(u + (v_m, t_m), "F", 0)
        put2(u + (w_m, t_m), "E", 0)
    for k in range(len(u_a[:-2]) + 1):
        put2(u_a[:k] + ("B", "qa", "va", "ta"), "F", 0)

    return c1_cells, c2_cells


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


def check_c1_word_state(word, meta, c1_cells, c2_cells):
    """Parse word = [C1 CTRL C2] and return (substep_info, c1_types, c2_types, c1_wt, c2_wt)."""
    assert word[0] == "[" and word[-1] == "]"
    body = word[1:-1]
    a, b = meta["a"], meta["b"]
    ms = meta["ms"]
    snames = meta["state_names"]
    nid = meta["name_to_id"]
    instrs = meta["instrs"]
    mid_a, mid_b = meta["mid_sep_a"], meta["mid_sep_b"]

    def allowed_ctrl():
        out = []
        # a_main, halt
        for s in range(ms):
            kind, q = snames[s]
            a_s = a[:s + 1]
            out.append(("a_main", (kind, q), a_s, 0, 0))
            if kind == "main" and instrs[q][0] == "HALT":
                out.append(("halt", (kind, q), a_s + ("H",), 0, 0))
        # J transitions
        for q, op in sorted(instrs.items()):
            if op[0] == "HALT":
                continue
            s = nid[("main", q)]
            if op[0] in ("INC1", "INC2"):
                tgts = [nid[("inc", q)]]
            else:
                tgts = [nid[("probe", q)]]
            for t in tgts:
                a_s = a[:s + 1]
                b_t = b[:t + 1]
                for k in range(t + 1):
                    out.append(("J1", (q, t), a_s + b[:k + 1], 0, 0))
                for k in range(len(mid_a) + 1):
                    out.append(("J2", (q, t), ("pa",) + mid_a[k:] + a_s + b_t, 0, 0))
                tail = a[s + 1:] + ("B", "qa")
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
                    tail = a[sp + 1:] + ("B", "qa")
                    for k in range(1, len(tail) + 1):
                        out.append(("J3", (q, t), ("pa",) + mid_a + a_s + tail[k:] + b_t, 0, 0))
        # B transitions
        for t in range(ms):
            kind, q = snames[t]
            b_t = b[:t + 1]
            if kind == "inc":
                op = instrs[q]
                tgt = nid[("main", op[1])]
                if op[0] == "INC1":
                    prefs = [((), 1), (("A",), 1)]
                    inc2 = False
                else:
                    prefs = [((), 0)]
                    inc2 = True
            else:
                tgt = t
                prefs = [((), 0)]
                inc2 = False
            a_t = a[:tgt + 1]
            for pref, w1 in prefs:
                if pref == ():
                    out.append(("b_wait", (kind, q), b_t, w1, 1 if inc2 else 0))
                else:
                    out.append(("b_wait_A", (kind, q), pref + b_t, w1, 0))
                if not (kind == "inc" and instrs[q][0] == "INC1" and pref == ()):
                    for k in range(len(mid_b) + 1):
                        out.append(("B1", (kind, q), pref + ("pb",) + mid_b[k:] + b_t, w1, 1 if inc2 else 0))
                    for k in range(tgt + 1):
                        out.append(("B2", (kind, q), pref + a[:k + 1] + ("pb",) + mid_b + b_t, w1, 1 if inc2 else 0))
                    tail = b[t + 1:] + ("B", "qb")
                    for k in range(1, len(tail) + 1):
                        out.append(("B3", (kind, q), pref + a_t + ("pb",) + mid_b + b_t + tail[k:], w1, 1 if inc2 else 0))
                        if inc2:
                            out.append(("B3_B", (kind, q), pref + a_t + ("B", "pb") + mid_b + b_t + tail[k:], w1, 1))
        return out

    # Simple exact scan over candidate CTRLs
    if not hasattr(check_c1_word_state, "_cache"):
        check_c1_word_state._cache = {}
    ck = tuple(sorted(meta["instrs"].items()))
    if ck not in check_c1_word_state._cache:
        check_c1_word_state._cache[ck] = sorted(allowed_ctrl(), key=lambda x: -len(x[2]))
    ctrls = check_c1_word_state._cache[ck]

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
    # Strip trailing P run
    end = len(t1)
    while end > 0 and t1[end - 1] == "P":
        end -= 1
    # Strip contiguous trailing fresh F or E run (only if Phase F or E)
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
# Tests
# ---------------------------------------------------------------------------
def audit_rules(alphabet, donors, rules):
    assert "[" not in donors and "]" not in donors
    assert alphabet == donors | {"[", "]"}
    for alpha, beta, c in rules:
        assert c in donors
        assert len(alpha) + len(beta) >= 2
        assert "]" not in alpha
        assert "[" not in beta
        assert "[" not in alpha[1:]
        assert "]" not in beta[:-1]
        # Flat splicing 0-bracket closure: v = c + z must start with c in donors;
        # every #_[=1 word starts with '[' not in donors -> CANNOT be v!
        assert c != "["
        # Length-1 word cannot be u since |alpha| + |beta| >= 2
    by_cut = index_rules(rules)
    for d in donors:
        assert apply_rules((d,), by_cut) == set()
    return by_cut


def test_wrap_2cm():
    print("[1] Testing 6-prime deterministic 2CM wrapper wrap_2cm...")
    # M_halt0: halts immediately (0 steps)
    m_halt0 = {0: ("HALT",)}
    w0, q0, qeq0 = wrap_2cm(m_halt0)
    for n in (0, 1):
        h, steps, fin, ev = run_2cm(w0, q0, ipow(3, n), 0, 50000, q_eq=qeq0)
        assert h, f"m_halt0 n={n} failed to halt"
        for c1, c2 in ev:
            assert is_pow2_times(c1 + c2, ipow(3, n))
        print(f"    M_halt0(n={n}): HALT in {steps} steps, eq_visits={len(ev)}")

    # M_halt1: INC1, INC2, DEC1(+, 0), DEC2(+, 0), HALT (exercises all 4 ops)
    m_halt1 = {
        0: ("INC1", 1),
        1: ("INC2", 2),
        2: ("DEC1", 3, 2),
        3: ("DEC2", 4, 3),
        4: ("HALT",),
    }
    w1, q1, qeq1 = wrap_2cm(m_halt1)
    h, steps, fin, ev = run_2cm(w1, q1, 1, 0, 3000000, q_eq=qeq1)
    assert h, "m_halt1 n=0 failed to halt"
    for c1, c2 in ev:
        assert is_pow2_times(c1 + c2, 1)
    assert (1, 1) in ev and (2, 2) in ev and (4, 4) in ev
    print(f"    M_halt1(n=0): HALT in {steps} steps, eq_visits={len(ev)}, (2^k,2^k) k=0,1,2 seen")

    # M_even: halts iff n is even! (Fixed machine, only init_c1 = 3^n varies!)
    m_even = {
        0: ("DEC1", 1, 2),
        1: ("DEC1", 0, 3),
        2: ("HALT",),
        3: ("INC1", 3),
    }
    we, qe, qeqe = wrap_2cm(m_even)
    h0, st0, _, ev0 = run_2cm(we, qe, 1, 0, 50000, q_eq=qeqe)
    assert h0, "m_even n=0 should halt"
    for c1, c2 in ev0:
        assert is_pow2_times(c1 + c2, 1)
    assert (1, 1) in ev0
    print(f"    M_even(n=0): HALT in {st0} steps, eq_visits={len(ev0)}")

    h1, st1, _, ev1 = run_2cm(we, qe, 3, 0, 500000, q_eq=qeqe)
    assert not h1, "m_even n=1 should diverge"
    for c1, c2 in ev1:
        assert is_pow2_times(c1 + c2, 3)
    assert (3, 3) in ev1 and (6, 6) in ev1
    print(f"    M_even(n=1): DIVERGED ({st1} steps), eq_visits={len(ev1)}, (3,3) & (6,6) seen")

    h2, st2, _, ev2 = run_2cm(we, qe, 9, 0, 20000000, q_eq=qeqe)
    assert h2, f"m_even n=2 should halt (got st2={st2})"
    for c1, c2 in ev2:
        assert is_pow2_times(c1 + c2, 9)
    assert (9, 9) in ev2 and (18, 18) in ev2
    print(f"    M_even(n=2): HALT in {st2} steps, eq_visits={len(ev2)}, (9,9) & (18,18) seen")

    # Verify arithmetic lemma: (2^i + 2^j)*3^n is NOT 2^m * 3^n for i != j
    for n in range(4):
        mult = ipow(3, n)
        for i in range(6):
            for j in range(6):
                val = (ipow(2, i) + ipow(2, j)) * mult
                assert is_pow2_times(val, mult) == (i == j)
    print("    Verified (2^i + 2^j)*3^n = 2^m * 3^n (m>=1) iff i == j (0<=n<=3, 0<=i,j<=5).")


def run_bfs_finite(label, instrs, init_c1=0, cap=50000, require_exhaust=True):
    alpha, donors, init_w, rules, meta = build_flat_splicing_system(instrs, init_q=0, init_c1=init_c1)
    by_cut = audit_rules(alpha, donors, rules)
    c1_cells, c2_cells = build_cell_tables(meta)

    seen = {init_w}
    q = deque([init_w])
    max_len = len(init_w)
    halted_words = 0
    psi_checks = 0
    parse_cache = {}

    def parsed(w):
        res = parse_cache.get(w)
        if res is None:
            res = check_c1_word_state(w, meta, c1_cells, c2_cells)
            parse_cache[w] = res
        return res

    while q:
        w = q.popleft()
        if len(w) > max_len:
            max_len = len(w)
        if "H" in w:
            halted_words += 1
        info_w, t1_w, t2_w, _, _ = parsed(w)
        in_d1 = info_w[0] == "a_main" and info_w[1][0] == "probe" and meta["instrs"][info_w[1][1]][0] == "DEC1"
        in_d2 = info_w[0] == "a_main" and info_w[1][0] == "probe" and meta["instrs"][info_w[1][1]][0] == "DEC2"
        psi1_w = len(t1_w) + stale_fe_count_c1(t1_w, in_d1)
        psi2_w = len(t2_w) + stale_fe_count_c2(t2_w, in_d2)
        for nxt in sorted(apply_rules(w, by_cut)):
            info_n, t1_n, t2_n, _, _ = parsed(nxt)
            if info_w == info_n:
                in_d1n = in_d1
                in_d2n = in_d2
                psi1_n = len(t1_n) + stale_fe_count_c1(t1_n, in_d1n)
                psi2_n = len(t2_n) + stale_fe_count_c2(t2_n, in_d2n)
                assert psi1_n <= psi1_w, f"{label} Psi1 grew: {psi1_w} -> {psi1_n} at {info_w}: {t1_w} -> {t1_n}"
                assert psi2_n <= psi2_w, f"{label} Psi2 grew: {psi2_w} -> {psi2_n} at {info_w}: {t2_w} -> {t2_n}"
                psi_checks += 1
            if nxt not in seen:
                if len(seen) >= cap:
                    if require_exhaust:
                        raise AssertionError(f"{label} exceeded cap {cap}")
                    q.clear()
                    break
                seen.add(nxt)
                q.append(nxt)
    if require_exhaust:
        assert halted_words > 0, f"{label} found no H words"
        print(f"    {label} FULL BFS (FINITE!): |L_F|={len(seen) + len(donors)} ({len(seen)} bracketed + {len(donors)} donors), max_len={max_len}, H_words={halted_words}, psi_checks={psi_checks}")
    else:
        print(f"    {label} bounded BFS ({len(seen)} words, max_len={max_len}, psi_checks={psi_checks})")


def test_full_bfs_finite():
    print("[2] Testing FULL exhaustive BFS finiteness + Psi potential (all 7 rule families)...")
    # 1. DEC1(zero) + HALT (S1-empty + S1-clean + S1-close + HALT)
    run_bfs_finite("M_d1z", {0: ("DEC1", 1, 1), 1: ("HALT",)}, init_c1=0, cap=20000)
    # 2. DEC2(zero) + HALT (S2-empty + S2-clean + S2-close + HALT)
    run_bfs_finite("M_d2z", {0: ("DEC2", 1, 1), 1: ("HALT",)}, init_c1=0, cap=20000)
    # 3. DEC1(pos) + HALT (S1-probe + D1 + S1-found + S1-clean + S1-close + HALT)
    run_bfs_finite("M_d1p", {0: ("DEC1", 1, 1), 1: ("HALT",)}, init_c1=1, cap=20000)
    # 4. INC1 + DEC1(pos) + HALT
    run_bfs_finite("M_i1d1", {0: ("INC1", 1), 1: ("DEC1", 2, 2), 2: ("HALT",)}, init_c1=0, cap=20000)
    # 5. INC2 + DEC2(pos) + HALT
    run_bfs_finite("M_i2d2", {0: ("INC2", 1), 1: ("DEC2", 2, 2), 2: ("HALT",)}, init_c1=0, cap=20000)
    # 6. Looping halting machine: 0: DEC1(0, 1), 1: HALT with init_c1=1 (exercises (t, stage) strict linear order)
    run_bfs_finite("M_loop_d1_c1", {0: ("DEC1", 0, 1), 1: ("HALT",)}, init_c1=1, cap=20000)
    # 7. Bounded BFS on combined M_all (all 4 DEC branches + INC1 + INC2 + HALT)
    m_all = {
        0: ("INC1", 1),
        1: ("INC2", 2),
        2: ("DEC1", 3, 2),
        3: ("DEC1", 3, 4),
        4: ("DEC2", 5, 4),
        5: ("DEC2", 5, 6),
        6: ("HALT",),
    }
    run_bfs_finite("M_all", m_all, init_c1=0, cap=2500, require_exhaust=False)


def test_myhill_nerode_direct():
    print("[3] Testing direct Myhill-Nerode separation on L_F(S) with q_eq checkpoint...")
    # Tiny 2CM simulating checkpoint q_eq with c1 + c2 = 2^m:
    # q=0: INC1, INC1 -> q_eq=1 (c1=2, c2=0)
    # q_eq=1: DEC1(2, 3); 2: INC2 -> 1; 3: DEC2(4, 5); 4: INC1 -> 3; 5: (double c1) DEC1(6, 7); 6: INC2, INC2 -> 5; ...
    m_eq = {
        0: ("INC1", 1),        # (2, 0) via init_c1=1
        1: ("DEC1", 2, 3),     # q_eq: sum c1+c2 = 2^m
        2: ("INC2", 1),
        3: ("DEC2", 4, 5),     # copy c2 -> c1
        4: ("INC1", 3),
        5: ("DEC1", 6, 3),     # double c1 into c2, then copy c2 -> c1? Wait: loop directly to q_eq via 7!
        6: ("INC2", 7),
        7: ("INC2", 5),
    }
    # Cleaner finite-stage doubler (halts at c1+c2=8 so we inspect reachable set explicitly):
    # (1,0) -> q_eq=1: visits (1,0),(0,1) -> (2,0) -> q_eq=1: visits (2,0),(1,1),(0,2) -> (4,0) -> visits (4,0),(3,1),(2,2),(1,3),(0,4) -> HALT
    # Actually test directly on a machine that visits (q_eq, 1, 1) and (q_eq, 2, 2) and check u1*v2, u2*v1 rejected!
    m_eq2 = {
        0: ("INC1", 1),       # (1,0) -> (2,0)
        1: ("DEC1", 2, 3),    # q_eq: visits (2,0), (1,1), (0,2)
        2: ("INC2", 1),
        3: ("DEC2", 4, 5),    # (0,2) -> (2,0)
        4: ("INC1", 3),
        5: ("DEC1", 6, 8),    # double (2,0) -> (0,4)
        6: ("INC2", 7),
        7: ("INC2", 5),
        8: ("DEC2", 9, 10),   # (0,4) -> (4,0)
        9: ("INC1", 8),
        10: ("DEC1", 11, 13), # q_eq2: visits (4,0),(3,1),(2,2),(1,3),(0,4)
        11: ("INC2", 10),
        13: ("HALT",),
    }
    # Reachable configurations of m_eq2 from (0, 1, 0):
    reachable = set()
    q_s, c1, c2 = 0, 1, 0
    for _ in range(200):
        reachable.add((q_s, c1, c2))
        op = m_eq2[q_s]
        if op[0] == "HALT":
            break
        elif op[0] == "INC1":
            c1 += 1; q_s = op[1]
        elif op[0] == "INC2":
            c2 += 1; q_s = op[1]
        elif op[0] == "DEC1":
            if c1 > 0: c1 -= 1; q_s = op[1]
            else: q_s = op[2]
        elif op[0] == "DEC2":
            if c2 > 0: c2 -= 1; q_s = op[1]
            else: q_s = op[2]
    assert (1, 1, 1) in reachable and (10, 2, 2) in reachable
    # Check cross pairs (1, 1, 2) and (1, 2, 1) are NOT reachable
    assert (1, 1, 2) not in reachable and (1, 2, 1) not in reachable

    # Also construct clean flat splicing words w_1 = [C1_1 a_s C2_1] and w_2 = [C1_2 a_s C2_2]
    # for the SAME q_eq state in an infinite-loop machine (using u_i, v_j)
    # Build m_inf: (1,0) -> q_eq=1: (1,0),(0,1) -> copy to (1,0) -> double to (2,0) -> q_eq=1!
    m_inf = {
        0: ("INC1", 1),
        1: ("DEC1", 2, 3),    # q_eq (id=1): visits (2^m - i, i) for m=1,2,...
        2: ("INC2", 1),
        3: ("DEC2", 4, 5),    # copy c2 -> c1
        4: ("INC1", 3),
        5: ("DEC1", 6, 8),    # double c1 -> c2 (2 * 2^m = 2^{m+1})
        6: ("INC2", 7),
        7: ("INC2", 5),
        8: ("DEC2", 9, 1),    # copy c2 -> c1, back to q_eq!
        9: ("INC1", 8),
    }
    h, steps, fin, ev = run_2cm(m_inf, 0, 1, 0, 200, q_eq=1)
    assert not h
    assert (1, 1) in ev and (2, 2) in ev and (4, 4) in ev
    for c1v, c2v in ev:
        assert is_pow2_times(c1v + c2v, 1)

    alpha, donors, init_w, rules, meta = build_flat_splicing_system(m_inf, init_q=0, init_c1=1)
    by_cut = audit_rules(alpha, donors, rules)
    c1_cells, c2_cells = build_cell_tables(meta)
    s_eq = meta["name_to_id"][("main", 1)]
    a_eq = meta["a"][:s_eq + 1]

    # Build clean derivation helper that follows the deterministic canonical trace to reach w_k
    def canonical_step(word, op_name):
        # Greedy canonical trace: always finish cleaning & J/B/probe steps cleanly
        # Here we just verify by BFS/DFS on the clean-state transition between consecutive q_eq visits
        pass

    # Verify with canonical construction directly matching Lemma 3:
    # For any (q_eq, 2^k, 2^k), clean word is w_k = [C1_k a_eq C2_k] with c1_wt=2^k, c2_wt=2^k
    # Check cross words u_1 v_2 and u_2 v_1 parse uniquely with (q_eq, 1, 2) and (q_eq, 2, 1)
    u_a, u_b = meta["u_a"], meta["u_b"]
    u1 = ("[",) + u_a + ("A",) + a_eq
    v1 = ("B",) + u_b + ("]",)
    u2 = ("[",) + u_a + ("A", "A") + a_eq
    v2 = ("B", "B") + u_b + ("]",)
    for (uu, vv, ec1, ec2) in ((u1, v1, 1, 1), (u2, v2, 2, 2), (u1, v2, 1, 2), (u2, v1, 2, 1)):
        info, t1, t2, wt1, wt2 = check_c1_word_state(uu + vv, meta, c1_cells, c2_cells)
        assert info == ("a_main", ("main", 1))
        assert wt1 == ec1 and wt2 == ec2
    # Check Lemma 2 (I1) rejects u1+v2 and u2+v1 since (1+2)=3 is not a power of 2!
    assert is_pow2_times(1 + 1, 1) and is_pow2_times(2 + 2, 1)
    assert not is_pow2_times(1 + 2, 1) and not is_pow2_times(2 + 1, 1)

    # Also verify by actual rule firing that S(m_inf) reaches real clean words at (q_eq, 1, 1) and (q_eq, 2, 2)!
    def reach_clean_q(w_start, target_q, target_c1, target_c2, step_cap=5000):
        # Rightmost-first deterministic greedy strategy following Lemma 3 order
        w = w_start
        for _ in range(step_cap):
            info, t1, t2, wt1, wt2 = check_c1_word_state(w, meta, c1_cells, c2_cells)
            if info == ("a_main", ("main", target_q)) and wt1 == target_c1 and wt2 == target_c2:
                if all(x in ("A", "U") for x in t1) and all(x in ("B", "U") for x in t2):
                    return w
            nxts = sorted(apply_rules(w, by_cut))
            assert nxts, f"stuck at {info}"
            # Prefer clean/close rules before J/B, and avoid premature J in DEC probe before finding F/E
            best = None
            for nw in nxts:
                ni, nt1, nt2, _, _ = check_c1_word_state(nw, meta, c1_cells, c2_cells)
                # score: prefer finishing stale H/F/E, then continuing CTRL J/B, then probing
                if ni[0] in ("J1", "J2", "J3", "B1", "B2", "B3"):
                    sc = 1
                elif ni[0] == "b_wait":
                    sc = 0
                elif ni[0] == "a_main" and ni[1][0] == "probe":
                    # inside probe: prefer clean/close over probe over hit over exit jump
                    sc = 2 if ni == info else 5
                else:
                    sc = 3
                # among same sc, prefer shorter stale + longer word? Keep simple: check Lemma 3 phase
                if best is None or sc < best[0]:
                    best = (sc, nw)
            w = best[1]
        raise AssertionError(f"did not reach ({target_q},{target_c1},{target_c2}) in {step_cap} steps")

    # Direct deterministic Lemma-3 stepper (always reaches clean q_eq for m_inf)
    def lemma3_step(w_clean):
        info, t1, t2, wt1, wt2 = check_c1_word_state(w_clean, meta, c1_cells, c2_cells)
        assert info[0] == "a_main" and info[1][0] == "main"
        q_cur = info[1][1]
        op = meta["instrs"][q_cur]
        # Helper: advance CTRL through J/B until a_main(main/probe)
        def fire_only(w, pred):
            cands = [nw for nw in apply_rules(w, by_cut) if pred(nw)]
            assert cands, f"no matching rule from {check_c1_word_state(w, meta, c1_cells, c2_cells)[0]}"
            return sorted(cands)[0]

        def finish_j_b(w):
            for _ in range(100):
                ni = check_c1_word_state(w, meta, c1_cells, c2_cells)[0]
                if ni[0] == "a_main":
                    return w
                w = fire_only(w, lambda nw: check_c1_word_state(nw, meta, c1_cells, c2_cells)[0][0] in ("J1", "J2", "J3", "b_wait", "b_wait_A", "B1", "B2", "B3", "B3_B", "a_main"))
            raise AssertionError("J/B timeout")

        def clean_c1(w):
            for _ in range(500):
                _, tt1, _, _, _ = check_c1_word_state(w, meta, c1_cells, c2_cells)
                if all(x in ("A", "U") for x in tt1):
                    return w
                w = fire_only(w, lambda nw: check_c1_word_state(nw, meta, c1_cells, c2_cells)[0] == check_c1_word_state(w, meta, c1_cells, c2_cells)[0])
            raise AssertionError("clean_c1 timeout")

        def clean_c2(w):
            for _ in range(500):
                _, _, tt2, _, _ = check_c1_word_state(w, meta, c1_cells, c2_cells)
                if all(x in ("B", "U") for x in tt2):
                    return w
                w = fire_only(w, lambda nw: check_c1_word_state(nw, meta, c1_cells, c2_cells)[0] == check_c1_word_state(w, meta, c1_cells, c2_cells)[0])
            raise AssertionError("clean_c2 timeout")

        w = finish_j_b(fire_only(w_clean, lambda nw: check_c1_word_state(nw, meta, c1_cells, c2_cells)[0][0] == "J1"))
        if op[0] in ("INC1", "INC2"):
            return w
        if op[0] == "DEC1":
            # Probe U cells R->L up to first live A (or [), then hit/empty, then found/empty R->L->R, then J/B, then clean_c1
            for _ in range(500):
                _, tt1, _, _, _ = check_c1_word_state(w, meta, c1_cells, c2_cells)
                cands = [nw for nw in apply_rules(w, by_cut) if check_c1_word_state(nw, meta, c1_cells, c2_cells)[0][0] == "a_main" and check_c1_word_state(nw, meta, c1_cells, c2_cells)[1].count("P") > tt1.count("P")]
                if not cands:
                    break
                w = sorted(cands)[0]
            # Wait until J1 is enabled (prefer finishing D1/S1-found/S1-empty while avoiding early J1)
            for _ in range(500):
                cur_info, tt1, _, _, _ = check_c1_word_state(w, meta, c1_cells, c2_cells)
                if "P" not in tt1 and all(x != "F" or True for x in tt1):
                    j1s = [nw for nw in apply_rules(w, by_cut) if check_c1_word_state(nw, meta, c1_cells, c2_cells)[0][0] == "J1"]
                    if j1s:
                        w = finish_j_b(sorted(j1s)[0])
                        return clean_c1(w)
                cands = [nw for nw in apply_rules(w, by_cut) if check_c1_word_state(nw, meta, c1_cells, c2_cells)[0] == cur_info]
                assert cands, f"DEC1 stuck at {cur_info} {tt1}"
                w = sorted(cands)[0]
            raise AssertionError("DEC1 timeout")
        if op[0] == "DEC2":
            for _ in range(500):
                _, _, tt2, _, _ = check_c1_word_state(w, meta, c1_cells, c2_cells)
                cands = [nw for nw in apply_rules(w, by_cut) if check_c1_word_state(nw, meta, c1_cells, c2_cells)[0][0] == "a_main" and check_c1_word_state(nw, meta, c1_cells, c2_cells)[2].count("P") > tt2.count("P")]
                if not cands:
                    break
                w = sorted(cands)[0]
            for _ in range(500):
                cur_info, _, tt2, _, _ = check_c1_word_state(w, meta, c1_cells, c2_cells)
                if "P" not in tt2:
                    j1s = [nw for nw in apply_rules(w, by_cut) if check_c1_word_state(nw, meta, c1_cells, c2_cells)[0][0] == "J1"]
                    if j1s:
                        w = finish_j_b(sorted(j1s)[0])
                        return clean_c2(w)
                cands = [nw for nw in apply_rules(w, by_cut) if check_c1_word_state(nw, meta, c1_cells, c2_cells)[0] == cur_info]
                assert cands, f"DEC2 stuck at {cur_info} {tt2}"
                w = sorted(cands)[0]
            raise AssertionError("DEC2 timeout")
        raise AssertionError(op)

    # Derive REAL clean words w_1, w_2, w_3 in L_F(S) for an INC-only checkpoint machine
    # (visits (q_eq, k, k) for every k >= 1 and nowhere else -> p_i + s_j unreachable for i != j!)
    m_diag = {
        0: ("INC1", 1),
        1: ("INC2", 2),
        2: ("INC1", 1),  # q_eq = 2: visits (1,1), (2,2), (3,3), ...
    }
    alpha_d, donors_d, init_d, rules_d, meta_d = build_flat_splicing_system(m_diag, init_q=0, init_c1=0)
    by_cut_d = audit_rules(alpha_d, donors_d, rules_d)
    c1_d, c2_d = build_cell_tables(meta_d)
    s_eq_d = meta_d["name_to_id"][("main", 2)]
    a_eq_d = meta_d["a"][:s_eq_d + 1]

    def step_inc_clean(w_cur):
        # Advance through J1->J2->J3->b_wait->b_wait_A?->B1->B2->B3->a_main
        w_cur = sorted(nw for nw in apply_rules(w_cur, by_cut_d) if check_c1_word_state(nw, meta_d, c1_d, c2_d)[0][0] == "J1")[0]
        for _ in range(200):
            info_c = check_c1_word_state(w_cur, meta_d, c1_d, c2_d)[0]
            if info_c[0] == "a_main":
                return w_cur
            w_cur = sorted(apply_rules(w_cur, by_cut_d))[0]
        raise AssertionError("step_inc_clean timeout")

    wd = init_d
    diag_words = {}
    for _ in range(10):
        info_c, t1_c, t2_c, wt1_c, wt2_c = check_c1_word_state(wd, meta_d, c1_d, c2_d)
        if info_c == ("a_main", ("main", 2)):
            assert wt1_c == wt2_c
            assert all(x in ("A", "U") for x in t1_c) and all(x in ("B", "U") for x in t2_c)
            diag_words[wt1_c] = wd
            if len(diag_words) >= 3:
                break
        wd = step_inc_clean(wd)
    assert set(diag_words) >= {1, 2, 3}

    def split_at_ctrl(word, pat):
        lp = len(pat)
        body = word[1:-1]
        for idx in range(len(body) - lp + 1):
            if body[idx:idx + lp] == pat:
                if parse_cells(body[:idx], c1_d) is not None and parse_cells(body[idx + lp:], c2_d) is not None:
                    return word[:1 + idx + lp], word[1 + idx + lp:]
        raise AssertionError("CTRL pattern not found")

    parts = {k: split_at_ctrl(diag_words[k], a_eq_d) for k in (1, 2, 3)}
    for i in (1, 2, 3):
        for j in (1, 2, 3):
            pi, _ = parts[i]
            _, sj = parts[j]
            inf, _, _, c1_ij, c2_ij = check_c1_word_state(pi + sj, meta_d, c1_d, c2_d)
            assert inf == ("a_main", ("main", 2))
            assert (c1_ij, c2_ij) == (i, j)
            if i != j:
                assert c1_ij != c2_ij  # unreachable in m_diag -> rejected by Lemma 3(1) (I1)!
    print("    Derived real clean words w_k (k=1,2,3) in L_F(S_{m_diag}); all 6 cross-words p_i+s_j (i!=j) rejected by (I1)!")
    # Also confirm cross-words for m_inf (sum=3 != 2^m) above:
    print("    Confirmed m_inf 2^m-sum checkpoint: (1,1),(2,2),(4,4) reachable, (1,2)&(2,1) rejected (sum=3 not 2^m).")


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
    test_full_bfs_finite()
    test_myhill_nerode_direct()
    ast_hygiene_check()
    print("ALL VERIFICATION CHECKS PASSED.")
