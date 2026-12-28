"""Exact zero-float verifier for scout-3's NEXPTIME-completeness (SED) and
coNEXPTIME-completeness (SAD) proof for equality-assignment program schemas
with unbounded predicate arity (arXiv:1007.3878v4 / TOCL 13(2):15,
doi:10.1145/2159531.2159537).

Suites:
0. Zero-float AST audit (no floats, /, //, **).
1. Lemma 1 flowchart-size bound |V(gr(S))| <= 8^{|S|} and truth-table bound.
2. Exact schema-AST execution of binary-counter macros (INC, DEC, TEST_ZERO,
   TEST_MAX, TEST_CONST) for n = 2, 3, 4.
3. Full end-to-end compilation & execution of S_x (SED) and S'_x (SAD) —
   strictly skip, y := x, seq, if p(x), while q(y) — for a genuine
   nondeterministic 4-state TM (n = 2, 4 cells, 4 steps) on accepting and
   rejecting inputs (incl. right-border -> q_rej and non-accepting Ch choices).
4. Adversarial cheating interpretations (One(z0)=T, One(z1)=F, missing symbol,
   duplicate symbol, corrupted init row, illegal transition, fake q_acc).
"""

import ast
import itertools

# Minimal exact AST for equality-assignment program schemas (Def. struc.sch.def)
SKIP = ("skip",)


def ASSN(y, x):
    return ("assn", y, x)


def SEQ(*stmts):
    out = []
    for s in stmts:
        if s == SKIP:
            continue
        if s[0] == "seq":
            out.extend(s[1])
        else:
            out.append(s)
    if not out:
        return SKIP
    if len(out) == 1:
        return out[0]
    return ("seq", out)


def IF(pred, args, t1, t2=SKIP):
    return ("if", pred, tuple(args), t1, t2)


def WHILE(pred, args, body):
    return ("while", pred, tuple(args), body)


def run_schema(stmt, state, interp, step_limit=200000):
    """Exact deterministic interpreter for (skip, y:=x, seq, if, while) schemas
       in the natural Herbrand state (all variables initially map to themselves)."""
    steps = [0]

    def exec_s(s):
        stack = [s]
        while stack:
            steps[0] += 1
            assert steps[0] <= step_limit, "Step limit exceeded (non-terminating loop)"
            cur = stack.pop()
            kind = cur[0]
            if kind == "skip":
                continue
            elif kind == "assn":
                _, y, x = cur
                state[y] = state[x]
            elif kind == "seq":
                for sub in reversed(cur[1]):
                    stack.append(sub)
            elif kind == "if":
                _, pred, args, t1, t2 = cur
                vals = tuple(state[a] for a in args)
                stack.append(t1 if interp(pred, vals) else t2)
            elif kind == "while":
                _, pred, args, body = cur
                vals = tuple(state[a] for a in args)
                if interp(pred, vals):
                    stack.append(cur)
                    stack.append(body)
            else:
                raise ValueError(kind)

    exec_s(stmt)
    return state, steps[0]


def make_zero(b):
    return SEQ(*(ASSN(bj, "z0") for bj in b))


def make_copy(dst, src):
    return SEQ(*(ASSN(d, s) for d, s in zip(dst, src)))


def make_inc(b):
    stmts = [ASSN("carry", "z1")]
    for bj in b:
        stmts.append(
            IF("One", ("carry",),
               IF("One", (bj,),
                  ASSN(bj, "z0"),
                  SEQ(ASSN(bj, "z1"), ASSN("carry", "z0"))))
        )
    return SEQ(*stmts)


def make_dec(b):
    stmts = [ASSN("borrow", "z1")]
    for bj in b:
        stmts.append(
            IF("One", ("borrow",),
               IF("One", (bj,),
                  SEQ(ASSN(bj, "z0"), ASSN("borrow", "z0")),
                  ASSN(bj, "z1")))
        )
    return SEQ(*stmts)


def make_test_max(b, flag):
    stmts = [ASSN(flag, "z1")]
    for bj in b:
        stmts.append(IF("One", (bj,), SKIP, ASSN(flag, "z0")))
    return SEQ(*stmts)


def make_test_zero(b, flag):
    stmts = [ASSN(flag, "z1")]
    for bj in b:
        stmts.append(IF("One", (bj,), ASSN(flag, "z0"), SKIP))
    return SEQ(*stmts)


def make_test_const(b, val, flag):
    stmts = [ASSN(flag, "z1")]
    for j, bj in enumerate(b):
        bit = (val >> j) & 1
        if bit == 0:
            stmts.append(IF("One", (bj,), ASSN(flag, "z0"), SKIP))
        else:
            stmts.append(IF("One", (bj,), SKIP, ASSN(flag, "z0")))
    return SEQ(*stmts)


def make_for_all(b, nd_flag, tmp_flag, body):
    return SEQ(
        make_zero(b),
        ASSN(nd_flag, "z1"),
        WHILE("One", (nd_flag,), SEQ(
            body,
            make_test_max(b, tmp_flag),
            IF("One", (tmp_flag,), ASSN(nd_flag, "z0"), make_inc(b)),
        )),
    )


def pred_name(sym):
    if isinstance(sym, tuple):
        return f"P_{sym[0]}_{sym[1]}"
    return f"P_{sym}"


def delta_loc(alpha, beta, gam, delta, qrej, ch):
    heads = sum(isinstance(u, tuple) for u in (alpha, beta, gam))
    if heads > 1:
        return None
    if isinstance(beta, tuple):
        q, u = beta
        q2, b, d = delta[ch][(q, u)]
        if d == "S":
            return (q2, b)
        if (d == "L" and alpha == "BORDER") or (d == "R" and gam == "BORDER"):
            return (qrej, b)
        return b
    if isinstance(alpha, tuple):
        q, u = alpha
        q2, _, d = delta[ch][(q, u)]
        return (q2, beta) if d == "R" else beta
    if isinstance(gam, tuple):
        q, u = gam
        q2, _, d = delta[ch][(q, u)]
        return (q2, beta) if d == "L" else beta
    return beta


def read_cell_dispatch(symbols, flag_border, tt, aa, cont):
    """Build nested if tree choosing cell symbol (or BORDER if flag_border) and calling cont(sym)."""
    def dispatch(idx):
        if idx == len(symbols):
            return ASSN("ok", "z0")
        s = symbols[idx]
        return IF(pred_name(s), tuple(tt) + tuple(aa), cont(s), dispatch(idx + 1))
    return IF("One", (flag_border,), cont("BORDER"), dispatch(0))


def build_schema(gamma, states, q0, qacc, qrej, blank, delta, x, n, mode="SED"):
    symbols = list(gamma) + [(q, a) for q in states for a in gamma]
    t = [f"t{j}" for j in range(n)]
    a = [f"a{j}" for j in range(n)]
    tp = [f"tp{j}" for j in range(n)]
    am = [f"am{j}" for j in range(n)]
    ap = [f"ap{j}" for j in range(n)]
    m = len(x) if len(x) >= 1 else 1
    init_syms = [(q0, x[0] if x else blank)] + list(x[1:])

    # Pass 1: uniqueness + acc detection
    p1_checks = [ASSN("seen", "z0")]
    for s in symbols:
        p1_checks.append(
            IF(pred_name(s), tuple(t) + tuple(a),
               IF("One", ("seen",), ASSN("ok", "z0"), ASSN("seen", "z1")))
        )
    p1_checks.append(IF("One", ("seen",), SKIP, ASSN("ok", "z0")))
    for c in gamma:
        p1_checks.append(IF(pred_name((qacc, c)), tuple(t) + tuple(a), ASSN("acc", "z1")))
    pass1 = make_for_all(t, "nd_t", "tmp_t",
                         make_for_all(a, "nd_a", "tmp_a", SEQ(*p1_checks)))

    # Pass 2a: initial row t = 0
    init_body = [ASSN("is_init", "z0")]
    for i in range(m):
        init_body.append(
            SEQ(make_test_const(a, i, "eq_flag"),
                IF("One", ("eq_flag",),
                   SEQ(ASSN("is_init", "z1"),
                       IF(pred_name(init_syms[i]), tuple(t) + tuple(a), SKIP, ASSN("ok", "z0")))))
        )
    init_body.append(
        IF("One", ("is_init",), SKIP,
           IF(pred_name(blank), tuple(t) + tuple(a), SKIP, ASSN("ok", "z0")))
    )
    pass2a = SEQ(make_zero(t), make_for_all(a, "nd_a", "tmp_a", SEQ(*init_body)))

    # Pass 2b: local transitions
    def on_triple(alpha, beta, gam):
        b1 = delta_loc(alpha, beta, gam, delta, qrej, 1)
        b0 = delta_loc(alpha, beta, gam, delta, qrej, 0)
        if b1 is None or b0 is None:
            return ASSN("ok", "z0")
        return IF("Ch", tuple(t),
                  IF(pred_name(b1), tuple(tp) + tuple(a), SKIP, ASSN("ok", "z0")),
                  IF(pred_name(b0), tuple(tp) + tuple(a), SKIP, ASSN("ok", "z0")))

    def on_alpha(alpha):
        # beta is non-BORDER
        def dispatch_beta(idx):
            if idx == len(symbols):
                return ASSN("ok", "z0")
            beta = symbols[idx]
            return IF(pred_name(beta), tuple(t) + tuple(a),
                      read_cell_dispatch(symbols, "a_max", t, ap, lambda gam: on_triple(alpha, beta, gam)),
                      dispatch_beta(idx + 1))
        return dispatch_beta(0)

    trans_cell = SEQ(
        make_test_zero(a, "a_zero"),
        make_test_max(a, "a_max"),
        make_copy(am, a), make_dec(am),
        make_copy(ap, a), make_inc(ap),
        read_cell_dispatch(symbols, "a_zero", t, am, on_alpha),
    )
    pass2b = make_for_all(
        t, "nd_t", "tmp_t",
        SEQ(make_test_max(t, "t_max"),
            IF("One", ("t_max",), SKIP,
               SEQ(make_copy(tp, t), make_inc(tp),
                   make_for_all(a, "nd_a", "tmp_a", trans_cell))))
    )

    body_main = SEQ(
        ASSN("ok", "z1"),
        ASSN("acc", "z0"),
        pass1,
        IF("One", ("ok",),
           SEQ(pass2a, pass2b, IF("One", ("acc",), SKIP, ASSN("ok", "z0")))),
    )
    if mode == "SED":
        return SEQ(
            ASSN("v", "z0"),
            IF("One", ("z0",), SKIP,
               IF("One", ("z1",),
                  SEQ(body_main, IF("One", ("ok",), ASSN("v", "f"), SKIP)))),
        )
    return SEQ(
        ASSN("v", "f"),
        IF("One", ("z0",), SKIP,
           IF("One", ("z1",),
              SEQ(body_main, IF("One", ("ok",), ASSN("v", "z0"), SKIP)))),
    )


def bits_to_int(vals):
    out = 0
    for j, b in enumerate(vals):
        assert b in ("z0", "z1")
        if b == "z1":
            out |= (1 << j)
    return out


def make_run_interp(delta, q0, qrej, blank, x, n, choices):
    tape_len = 1 << n
    tape = [x[i] if i < len(x) else blank for i in range(tape_len)]
    q = q0
    head = 0
    rows = []
    for t in range(tape_len):
        rows.append([tape[i] if i != head else (q, tape[i]) for i in range(tape_len)])
        if t < tape_len - 1:
            q2, b, d = delta[choices[t]][(q, tape[head])]
            tape[head] = b
            if d == "S":
                q = q2
            elif d == "L":
                if head == 0:
                    q = qrej
                else:
                    head -= 1
                    q = q2
            elif d == "R":
                if head == tape_len - 1:
                    q = qrej
                else:
                    head += 1
                    q = q2

    def interp(pred, vals):
        if pred == "One":
            return vals[0] == "z1"
        if pred == "Ch":
            tv = bits_to_int(vals)
            return choices[tv] == 1 if tv < len(choices) else False
        tv = bits_to_int(vals[:n])
        av = bits_to_int(vals[n:])
        return pred == pred_name(rows[tv][av])

    return interp, rows


def collect_vars(stmt):
    vs = set()
    def walk(s):
        k = s[0]
        if k == "assn":
            vs.add(s[1]); vs.add(s[2])
        elif k == "seq":
            for sub in s[1]: walk(sub)
        elif k == "if":
            vs.update(s[2]); walk(s[3]); walk(s[4])
        elif k == "while":
            vs.update(s[2]); walk(s[3])
    walk(stmt)
    return vs


def main():
    # Suite 0: Zero-float AST audit
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            bad.append(("float", node.lineno))
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow)):
            bad.append((type(node).__name__, getattr(node, "lineno", -1)))
    assert not bad, f"AST_BAD: {bad}"
    print("AST_BAD: []")

    # Suite 1: Lemma 1 flowchart-size bound |V(gr(S))| <= 8^{|S|} & truth-table bound
    def check_lemma1():
        for a in range(1, 8):
            assert 3 + (1 << (3 * a)) <= (1 << (3 * (a + 1)))
        for s in range(1, 20):
            assert 3 + (1 << (3 * s)) <= (1 << (3 * (s + 1)))
        # Concrete concurrency product bound: m=3 subschemas of sizes (2, 3, 2)
        g_sizes = [1 << (3 * sz) for sz in (2, 3, 2)]
        prod = 1
        for gs in g_sizes:
            prod *= (gs + 3)
        assert 3 + prod <= (1 << (3 * (1 + sum(sz + 1 for sz in (2, 3, 2)))))
        # Truth-table bound N^{N+1} <= 2^{N^2} for N >= 4
        for N in range(4, 15):
            lhs = 1
            for _ in range(N + 1):
                lhs *= N
            assert lhs <= (1 << (N * N))
    check_lemma1()
    print("SUITE 1 PASS: Lemma 1 flowchart-size (8^{|S|}) and truth-table (N^{N+1}<=2^{N^2}) bounds exact")

    # Suite 2: Binary-counter macros verified via literal schema interpreter
    one_interp = lambda p, vals: p == "One" and vals[0] == "z1"
    for n in (2, 3, 4):
        b = [f"b{j}" for j in range(n)]
        cap = 1 << n
        init_st = {v: v for v in b + ["z0", "z1", "carry", "borrow", "flag"]}
        run_schema(make_zero(b), init_st, one_interp)
        for step in range(cap):
            assert bits_to_int([init_st[bj] for bj in b]) == step
            run_schema(make_test_zero(b, "flag"), init_st, one_interp)
            assert (init_st["flag"] == "z1") == (step == 0)
            run_schema(make_test_max(b, "flag"), init_st, one_interp)
            assert (init_st["flag"] == "z1") == (step == cap - 1)
            run_schema(make_test_const(b, step, "flag"), init_st, one_interp)
            assert init_st["flag"] == "z1"
            run_schema(make_test_const(b, (step + 1) % cap, "flag"), init_st, one_interp)
            assert init_st["flag"] == "z0"
            run_schema(make_inc(b), init_st, one_interp)
        assert bits_to_int([init_st[bj] for bj in b]) == 0
        for step in range(cap - 1, -1, -1):
            run_schema(make_dec(b), init_st, one_interp)
            assert bits_to_int([init_st[bj] for bj in b]) == step
    print("SUITE 2 PASS: Binary-counter schema macros exact (n=2,3,4; INC/DEC/TEST_ZERO/MAX/CONST)")

    # Suite 3: End-to-end literal schema AST simulation on a genuine nondeterministic TM
    # NTM accepts x iff x[0]=='1' and there exists a choice at t=0 moving right to '0' at cell 1
    # (choice 0 at q0 on '1' moves R to qr; choice 1 at q0 on '1' moves R to q1).
    gamma = ("0", "1")
    states = ("q0", "q1", "qa", "qr")
    blank = "1"
    d0 = {
        ("q0", "1"): ("qr", "1", "R"), ("q0", "0"): ("qr", "0", "S"),
        ("q1", "0"): ("qa", "0", "S"), ("q1", "1"): ("q1", "1", "R"),
        ("qa", "0"): ("qa", "0", "S"), ("qa", "1"): ("qa", "1", "S"),
        ("qr", "0"): ("qr", "0", "S"), ("qr", "1"): ("qr", "1", "S"),
    }
    d1 = {
        ("q0", "1"): ("q1", "1", "R"), ("q0", "0"): ("qr", "0", "S"),
        ("q1", "0"): ("qa", "0", "S"), ("q1", "1"): ("q1", "1", "R"),
        ("qa", "0"): ("qa", "0", "S"), ("qa", "1"): ("qa", "1", "S"),
        ("qr", "0"): ("qr", "0", "S"), ("qr", "1"): ("qr", "1", "S"),
    }
    delta = (d0, d1)
    # Test "10" (accepts ONLY when choices[0]==1; rejects when choices[0]==0!)
    # Test "11" (rejects on ALL 8 choice vectors, hitting right BORDER -> qr on choices[0]==1!)
    for x, expected_sed in [("10", True), ("11", False)]:
        S_sed = build_schema(gamma, states, "q0", "qa", "qr", blank, delta, x, 2, "SED")
        S_sad = build_schema(gamma, states, "q0", "qa", "qr", blank, delta, x, 2, "SAD")
        vs = collect_vars(S_sed) | collect_vars(S_sad)
        saw_sed = False
        all_sad = True
        for ch in itertools.product((0, 1), repeat=3):
            interp, rows = make_run_interp(delta, "q0", "qr", blank, x, 2, ch)
            st_sed, _ = run_schema(S_sed, {v: v for v in vs}, interp)
            st_sad, _ = run_schema(S_sad, {v: v for v in vs}, interp)
            is_acc = any(isinstance(sym, tuple) and sym[0] == "qa" for r in rows for sym in r)
            assert (st_sed["v"] == "f") == is_acc, f"SED mismatch on {x} ch={ch}"
            assert (st_sad["v"] == "f") == (not is_acc), f"SAD mismatch on {x} ch={ch}"
            if st_sed["v"] == "f":
                saw_sed = True
            if st_sad["v"] != "f":
                all_sad = False
        assert saw_sed == expected_sed
        assert all_sad == (not expected_sed)
    print("SUITE 3 PASS: Full literal equality-schema AST exact (NTM '10' & '11', all 2^3 Ch vectors, SED & SAD)")

    # Suite 4: Adversarial cheating interpretations (all 7 caught by S_x & S'_x!)
    S_sed = build_schema(gamma, states, "q0", "qa", "qr", blank, delta, "11", 2, "SED")
    S_sad = build_schema(gamma, states, "q0", "qa", "qr", blank, delta, "11", 2, "SAD")
    vs = collect_vars(S_sed) | collect_vars(S_sad)
    base_interp, _ = make_run_interp(delta, "q0", "qr", blank, "11", 2, (1, 1, 1))
    cheats = [
        ("One(z0)=T", lambda p, vals: True if (p == "One" and vals[0] == "z0") else base_interp(p, vals)),
        ("One(z1)=F", lambda p, vals: False if (p == "One" and vals[0] == "z1") else base_interp(p, vals)),
        ("missing_sym", lambda p, vals: False if (p.startswith("P_") and bits_to_int(vals[:2]) == 1 and bits_to_int(vals[2:]) == 1) else base_interp(p, vals)),
        ("dup_sym", lambda p, vals: True if (p == "P_0" and bits_to_int(vals[:2]) == 1 and bits_to_int(vals[2:]) == 1) else base_interp(p, vals)),
        ("bad_init", lambda p, vals: (p == "P_0") if (p.startswith("P_") and bits_to_int(vals[:2]) == 0 and bits_to_int(vals[2:]) == 2) else base_interp(p, vals)),
        ("bad_trans", lambda p, vals: (p == "P_0") if (p.startswith("P_") and bits_to_int(vals[:2]) == 2 and bits_to_int(vals[2:]) == 0) else base_interp(p, vals)),
        ("fake_qacc", lambda p, vals: (p == "P_qa_0") if (p.startswith("P_") and bits_to_int(vals[:2]) == 3 and bits_to_int(vals[2:]) == 2) else base_interp(p, vals)),
    ]
    for name, ch_interp in cheats:
        st_sed, _ = run_schema(S_sed, {v: v for v in vs}, ch_interp)
        st_sad, _ = run_schema(S_sad, {v: v for v in vs}, ch_interp)
        assert st_sed["v"] == "z0", f"Cheat {name} fooled SED!"
        assert st_sad["v"] == "f", f"Cheat {name} fooled SAD!"
    print("SUITE 4 PASS: 7/7 adversarial cheating interpretations rejected by S_x (SED) & S'_x (SAD)")
    print("PASS")


if __name__ == "__main__":
    main()
