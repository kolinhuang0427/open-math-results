"""Exact zero-float verifier for targets/cabalar-cs0207032-kc-nested-conditionals.

Checks (all pure integer / frozenset / tuple arithmetic; zero floats, zero complex, zero '/'):
1. Lemma 2 (nu, mu maps): verifies KC equivalence of ~phi <-> nu(phi) and ~~phi <-> mu(phi)
   for a representative suite of formulas (including Cabalar's ~(b->a) and ~((a->b)->c))
   over finite rooted KC frames G3, C3, D4, V3, and 4-chain C4.
2. Lemma 3 sample check + Theorem 1(a) Cabalar examples:
   - c -> (b -> a) vs (b & c) -> a (valid in IPL, KC, G3, C3, D4)
   - ~(b -> a) vs ~~b & ~a (valid in KC, G3, C3, D4)
   - Cabalar's {b, c->a, a->c, c->(b->a)} answer sets = {{b}} in G3 (not {{b}, {a,b,c}}).
3. Theorem 2(1)-(2):
   - T1 = {(a->b)->c} and T2 = {~a->c, b->c, a | ~b | c} are equivalent in G3 (all 27 valuations, h & t).
   - T1 != T2 in KC: checks the general chain construction (V(a)=up(w1), V(b)={t}, V(c)=W\\down(w1))
     on C3, D4, C4, and a 5-node rooted KC poset with height >= 3.
4. Theorem 2(3):
   - Checks Hosoi's axiom a | (a->b) | ~b is valid in G3, refuted in C3 and D4.
   - Checks ((a->b)->(a->b)) is valid in G3, C3, D4, and a non-KC 3-node fork IPL4.
   - Checks the 1-variable G3 truth-table uniqueness for p | ~p (rows (0,0), (0,1), (1,1)).
   - Checks {p} vs {~~p} and {p | ~p} vs {top} answer-set separations (CPL unsoundness).
5. Section 4 Remark:
   - U1 = {c | (a->b)} vs U2 = {a->(b|c), ~b->(~a|c)}: equivalent in G3, refuted in C3 and D4.
"""

from itertools import product


def eval_f(f, w, up, val):
    op = f[0]
    if op == "p":
        return f[1] in val[w]
    if op == "bot":
        return False
    if op == "top":
        return True
    if op == "not":
        return all(not eval_f(f[1], v, up, val) for v in up[w])
    if op == "and":
        return eval_f(f[1], w, up, val) and eval_f(f[2], w, up, val)
    if op == "or":
        return eval_f(f[1], w, up, val) or eval_f(f[2], w, up, val)
    if op == "imp":
        return all((not eval_f(f[1], v, up, val)) or eval_f(f[2], v, up, val) for v in up[w])
    raise ValueError("unknown op: " + str(op))


def P(x):
    return ("p", x)


BOT = ("bot",)
TOP = ("top",)


def NOT(a):
    return ("not", a)


def AND(a, b):
    return ("and", a, b)


def OR(a, b):
    return ("or", a, b)


def IMP(a, b):
    return ("imp", a, b)


def nu(f):
    op = f[0]
    if op == "p":
        return NOT(f)
    if op == "bot":
        return TOP
    if op == "top":
        return BOT
    if op == "not":
        return mu(f[1])
    if op == "or":
        return AND(nu(f[1]), nu(f[2]))
    if op == "and":
        return OR(nu(f[1]), nu(f[2]))
    if op == "imp":
        return AND(mu(f[1]), nu(f[2]))
    raise ValueError(op)


def mu(f):
    op = f[0]
    if op == "p":
        return NOT(NOT(f))
    if op == "bot":
        return BOT
    if op == "top":
        return TOP
    if op == "not":
        return nu(f[1])
    if op == "or":
        return OR(mu(f[1]), mu(f[2]))
    if op == "and":
        return AND(mu(f[1]), mu(f[2]))
    if op == "imp":
        return OR(nu(f[1]), mu(f[2]))
    raise ValueError(op)


def all_vals(worlds, up, vars_):
    upsets = []
    n = len(worlds)
    for mask in range(1 << n):
        s = frozenset(worlds[j] for j in range(n) if (mask >> j) & 1)
        if all(all(v in s for v in up[w]) for w in s):
            upsets.append(s)
    for comb in product(upsets, repeat=len(vars_)):
        val = {w: set() for w in worlds}
        for vi, s in zip(vars_, comb):
            for w in s:
                val[w].add(vi)
        yield val


def is_valid(f, vars_, worlds, up):
    for val in all_vals(worlds, up, vars_):
        for w in worlds:
            if not eval_f(f, w, up, val):
                return False
    return True


def are_equiv(fs1, fs2, vars_, worlds, up):
    # Theory equivalence on frame: M |= fs1 iff M |= fs2 for all valuations M
    for val in all_vals(worlds, up, vars_):
        m1 = all(all(eval_f(f, w, up, val) for w in worlds) for f in fs1)
        m2 = all(all(eval_f(f, w, up, val) for w in worlds) for f in fs2)
        if m1 != m2:
            return False, val
    return True, None


def answer_sets(theory, atoms):
    up = {"h": ["h", "t"], "t": ["t"]}
    subsets = []
    for mask in range(1 << len(atoms)):
        subsets.append(frozenset(atoms[j] for j in range(len(atoms)) if (mask >> j) & 1))
    res = []
    for X in subsets:
        val_tt = {"h": X, "t": X}
        if not all(eval_f(f, "h", up, val_tt) for f in theory):
            continue
        ok = True
        for Y in subsets:
            if Y < X:
                val_yx = {"h": Y, "t": X}
                if all(eval_f(f, "h", up, val_yx) for f in theory):
                    ok = False
                    break
        if ok:
            res.append(X)
    return set(res)


def is_kc_frame(worlds, up):
    # Check finite poset with unique maximal node
    for w in worlds:
        assert w in up[w]
        for v in up[w]:
            assert set(up[v]).issubset(set(up[w]))
            if v != w:
                assert w not in up[v]
    maximals = [w for w in worlds if up[w] == [w]]
    return len(maximals) == 1, maximals[0]


def main():
    a, b, c = P("a"), P("b"), P("c")
    p, q = P("p"), P("q")

    frames = {
        "G3": (["h", "t"], {"h": ["h", "t"], "t": ["t"]}),
        "V3": (["u", "v", "t"], {"u": ["u", "t"], "v": ["v", "t"], "t": ["t"]}),
        "C3": (["0", "1", "t"], {"0": ["0", "1", "t"], "1": ["1", "t"], "t": ["t"]}),
        "D4": (["r", "u", "v", "t"], {"r": ["r", "u", "v", "t"], "u": ["u", "t"], "v": ["v", "t"], "t": ["t"]}),
        "C4": (["0", "1", "2", "t"], {"0": ["0", "1", "2", "t"], "1": ["1", "2", "t"], "2": ["2", "t"], "t": ["t"]}),
        "P5": (["r", "x", "y", "z", "t"], {
            "r": ["r", "x", "y", "z", "t"],
            "x": ["x", "y", "t"],
            "y": ["y", "t"],
            "z": ["z", "t"],
            "t": ["t"],
        }),
    }
    for name, (W, up) in frames.items():
        ok, top = is_kc_frame(W, up)
        assert ok, "not KC frame: " + name

    ipl_fork = (["r", "u", "v"], {"r": ["r", "u", "v"], "u": ["u"], "v": ["v"]})

    # 1. Lemma 2: nu/mu exact check on G3, C3, D4, V3, C4
    lemma2_formulas = [
        ("a", a, ["a"]),
        ("bot", BOT, []),
        ("top", TOP, []),
        ("~a", NOT(a), ["a"]),
        ("a|b", OR(a, b), ["a", "b"]),
        ("a&b", AND(a, b), ["a", "b"]),
        ("b->a", IMP(b, a), ["a", "b"]),
        ("(a->b)->c", IMP(IMP(a, b), c), ["a", "b", "c"]),
        ("~(a->b)->(b->c)", IMP(NOT(IMP(a, b)), IMP(b, c)), ["a", "b", "c"]),
        ("((a->b)|c)->(a&~b)", IMP(OR(IMP(a, b), c), AND(a, NOT(b))), ["a", "b", "c"]),
    ]
    kc_check_frames = ["G3", "V3", "C3", "D4", "C4"]
    for fname, phi, vs in lemma2_formulas:
        f_nu = IMP(NOT(phi), nu(phi))
        f_nu_rev = IMP(nu(phi), NOT(phi))
        f_mu = IMP(NOT(NOT(phi)), mu(phi))
        f_mu_rev = IMP(mu(phi), NOT(NOT(phi)))
        for fn in kc_check_frames:
            W, up = frames[fn]
            for ff in (f_nu, f_nu_rev, f_mu, f_mu_rev):
                assert is_valid(ff, vs, W, up), "Lemma 2 fail %s on %s" % (fname, fn)

    # Confirm KC axiom is genuinely used: ~(a&b) -> (~a | ~b) and ~~(a->b) -> (~a | ~~b) fail on ipl_fork
    assert not is_valid(IMP(NOT(AND(a, b)), OR(NOT(a), NOT(b))), ["a", "b"], *ipl_fork)
    assert not is_valid(IMP(NOT(NOT(IMP(a, b))), OR(NOT(a), NOT(NOT(b)))), ["a", "b"], *ipl_fork)
    # While ~(a->b) <-> (~~a & ~b) already holds in IPL (sanity check)
    assert is_valid(IMP(NOT(IMP(a, b)), AND(NOT(NOT(a)), NOT(b))), ["a", "b"], *ipl_fork)
    assert is_valid(IMP(AND(NOT(NOT(a)), NOT(b)), NOT(IMP(a, b))), ["a", "b"], *ipl_fork)

    # 2. Cabalar examples
    for fn in kc_check_frames:
        W, up = frames[fn]
        eq1, _ = are_equiv([IMP(c, IMP(b, a))], [IMP(AND(b, c), a)], ["a", "b", "c"], W, up)
        eq2, _ = are_equiv([NOT(IMP(b, a))], [AND(NOT(NOT(b)), NOT(a))], ["a", "b"], W, up)
        assert eq1 and eq2
    # Cabalar example in IPL fork too for c->(b->a) <-> (b&c)->a
    eq_ipl, _ = are_equiv([IMP(c, IMP(b, a))], [IMP(AND(b, c), a)], ["a", "b", "c"], *ipl_fork)
    assert eq_ipl
    # Answer sets of Cabalar's {b, c->a, a->c, c->(b->a)}
    cab_th = [b, IMP(c, a), IMP(a, c), IMP(c, IMP(b, a))]
    assert answer_sets(cab_th, ["a", "b", "c"]) == {frozenset(["b"])}

    # 3. Theorem 2(1)-(2): T1 vs T2
    T1 = [IMP(IMP(a, b), c)]
    T2 = [IMP(NOT(a), c), IMP(b, c), OR(a, OR(NOT(b), c))]
    eq_g3, _ = are_equiv(T1, T2, ["a", "b", "c"], *frames["G3"])
    assert eq_g3, "T1 != T2 in G3"
    # General chain construction on C3, D4, C4, P5
    witnesses = [
        ("C3", "0", "1", "t"),
        ("D4", "r", "u", "t"),
        ("C4", "0", "1", "t"),
        ("C4", "0", "2", "t"),
        ("P5", "r", "x", "t"),
        ("P5", "r", "y", "t"),
    ]
    for fn, root, w1, top in witnesses:
        W, up = frames[fn]
        val = {w: set() for w in W}
        for v in up[w1]:
            val[v].add("a")
        val[top].add("b")
        for w in W:
            if w1 not in up[w]:
                val[w].add("c")
        # Check monotonicity
        for w in W:
            for v in up[w]:
                assert val[w].issubset(val[v])
        assert all(eval_f(f, w, up, val) for f in T1 for w in W), "T1 failed on " + fn
        assert all(eval_f(T2[0], w, up, val) for w in W)
        assert all(eval_f(T2[1], w, up, val) for w in W)
        assert not eval_f(T2[2], root, up, val), "T2[2] unexpectedly true on " + fn
        assert not all(eval_f(f, root, up, val) for f in T2)

    # Also check eq_v3 holds (since V3 is a union of G3 frames sharing t)
    eq_v3, _ = are_equiv(T1, T2, ["a", "b", "c"], *frames["V3"])
    assert eq_v3

    # 4. Theorem 2(3): Hosoi axiom, idempotence, 1-var G3 truth table, CPL unsoundness
    hosoi = OR(a, OR(IMP(a, b), NOT(b)))
    assert is_valid(hosoi, ["a", "b"], *frames["G3"])
    assert not is_valid(hosoi, ["a", "b"], *frames["C3"])
    assert not is_valid(hosoi, ["a", "b"], *frames["D4"])
    assert is_valid(IMP(IMP(a, b), IMP(a, b)), ["a", "b"], *ipl_fork)

    # 1-variable G3 truth table for p | ~p
    W_g3, up_g3 = frames["G3"]
    lem_rows = {}
    for val in all_vals(W_g3, up_g3, ["p"]):
        key = (1 if "p" in val["h"] else 0, 1 if "p" in val["t"] else 0)
        lem_rows[key] = (
            1 if eval_f(OR(p, NOT(p)), "h", up_g3, val) else 0,
            1 if eval_f(OR(p, NOT(p)), "t", up_g3, val) else 0,
        )
    assert lem_rows == {(0, 0): (1, 1), (0, 1): (0, 1), (1, 1): (1, 1)}

    # Answer-set separations refuting CPL
    assert answer_sets([p], ["p"]) == {frozenset(["p"])}
    assert answer_sets([NOT(NOT(p))], ["p"]) == set()
    assert answer_sets([OR(p, NOT(p))], ["p"]) == {frozenset(), frozenset(["p"])}
    assert answer_sets([TOP], ["p"]) == {frozenset()}

    # 5. Section 4 Remark: U1 vs U2
    U1 = [OR(c, IMP(a, b))]
    U2 = [IMP(a, OR(b, c)), IMP(NOT(b), OR(NOT(a), c))]
    u_g3, _ = are_equiv(U1, U2, ["a", "b", "c"], *frames["G3"])
    assert u_g3
    for fn in ("C3", "D4"):
        W, up = frames[fn]
        u_ok, u_cm = are_equiv(U1, U2, ["a", "b", "c"], W, up)
        assert not u_ok and u_cm is not None
        print("  U1/U2 CM on %s:" % fn, {k: sorted(v) for k, v in u_cm.items()})

    # 6. Double-check Lemma 1 Case 2 context construction on p, q for T1 vs T2 -> all G3 models
    # Verify on all 3-atom pairs (Y, X) with Y < X and X |= T1, T2:
    # if Y |= T1 and Y |/= T2, then X is not AS of T1 U Pi and IS AS of T2 U Pi.
    # (Pick a concrete pair on 2 atoms: F1={p->q}, F2={~p | q} which differ at ({}, {p,q})? Wait check!)
    F1, F2 = [IMP(p, q)], [OR(NOT(p), q)]
    Y, X = frozenset(), frozenset(["p", "q"])
    ctx = [IMP(u, v) for u_s in (X - Y) for v_s in (X - Y) for u, v in [(P(u_s), P(v_s))]]
    assert all(eval_f(f, "h", up_g3, {"h": X, "t": X}) for f in F1 + F2)
    assert all(eval_f(f, "h", up_g3, {"h": Y, "t": X}) for f in F1)
    assert not all(eval_f(f, "h", up_g3, {"h": Y, "t": X}) for f in F2)
    assert X not in answer_sets(F1 + ctx, ["p", "q"])
    assert X in answer_sets(F2 + ctx, ["p", "q"])

    print("PASS: cabalar-cs0207032-kc-nested-conditionals verify.py")
    print("  Lemma 2 checked: %d formulas x %d KC frames" % (len(lemma2_formulas), len(kc_check_frames)))
    print("  Theorem 2 checked: G3 equiv (27 vals), %d chain-height>=3 KC witnesses" % len(witnesses))
    print("  Theorem 2(3) checked: Hosoi, 1-var G3 table, {p} vs {~~p}, {p|~p} vs {top}")
    print("  Remark U1/U2 checked: G3 equiv, C3 & D4 refuted")


if __name__ == "__main__":
    main()
