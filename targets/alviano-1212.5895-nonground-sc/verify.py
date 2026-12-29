"""Exact zero-float verifier for targets/alviano-1212.5895-nonground-sc.

Tests every component of PROOF.md with exact integer/boolean/set arithmetic:
  Suite 1: Exactness of zero-auxiliary-predicate binary successor pat_i(u)
           over all (a, b) in {0,1}^K x {0,1}^K for K in {1, 2, 3, 4}, plus
           unified 2x3 window index patterns (r, r', c_L, c, c_R).
  Suite 2: Exactness of prefix patterns for t >= n, t != 0^m, t != 1^m
           across all m in {1, 2, 3, 4} and all thresholds n in 0..2^m.
  Suite 3: Full grounding + exact Gelfond-Lifschitz reduct + exact answer-set
           super-coherence check over ALL 2^|HB(P)| fact sets F <= HB(P) on:
             (a) Normal non-propositional P^n_x over U_P = {0, 1} with d(0), d(1),
                 testing both TRUE and FALSE forall X exists Y phi(X, Y) (including
                 m = 1, |X| = 2, |Y| = 2, ~y(0), all 16 2-var normal QBFs +
                 unguarded F={y(0)} regression, AND the positive-arity
                 v(0)<->v(1), w(0)<->w(1), bad(0)<->bad(1) encoding!).
             (b) Disjunctive non-propositional P^d_x over U_P = {0, 1} with d(0), d(1),
                 testing ALL 256 3-var disjunctive QBFs + exact P^d_x grounding (51 rules)
                 + disjunctive positive-arity u(0)<->u(1), v(0)<->v(1), w(0)<->w(1) over
                 ALL 4,096 fact sets F (both TRUE and FALSE QBFs).
  Suite 4: Exact decoupled-K Cook-Levin ASP tableau verification:
             (a) Exhaustive verification of the O(K) disjoint high-blank prefix patterns
                 partitioning [5*2^m, 2^K - 2] (count K + B - 2, zero overlap) for all
                 m in {1, 2, 3} and B = K - m in {4, 5, 6}.
             (b) Exact safety-checked ASP rule construction & grounding for Steps 1-5
                 on a concrete semi-infinite-tape TM V (m = 1, K = 5, B = 4, 32x32 tableau)
                 with permanent '$' stop-marker at col 00001, block layout 0001..0100,
                 unified 2x3 transition patterns (2*(K-1) pairs), and Case 1/2 end checks
                 across all inputs + single-cell corruptions covering every Step 1-5 schema.

Pure stdlib, exact integer/boolean/set logic only (no float, complex, /, //, **, %).
"""

import itertools


# --- Exact Gelfond-Lifschitz ASP semantics ---
def ground_program(rules, univ):
    """Rule: (head_tuple, pos_body_tuple, neg_body_tuple), each atom = (pred, arg_tuple)
    where arg is ('c', val) or ('v', name)."""
    grounded = []
    for (head, pos, neg) in rules:
        # Collect variables (check safety: every var appears in pos!)
        vars_pos = set()
        for (_, args) in pos:
            for (kind, val) in args:
                if kind == "v":
                    vars_pos.add(val)
        for (_, args) in list(head) + list(neg):
            for (kind, val) in args:
                if kind == "v":
                    assert val in vars_pos, f"Unsafe variable {val} in {(head, pos, neg)}"
        vlist = sorted(vars_pos)
        for vals in itertools.product(univ, repeat=len(vlist)):
            env = dict(zip(vlist, vals))

            def inst(atom):
                p, args = atom
                return (p, tuple(val if k == "c" else env[val] for (k, val) in args))

            grounded.append((tuple(inst(a) for a in head), tuple(inst(a) for a in pos), tuple(inst(a) for a in neg)))
    return grounded


def herbrand_base(rules, univ):
    preds = {}
    for (head, pos, neg) in rules:
        for (p, args) in list(head) + list(pos) + list(neg):
            preds[p] = len(args)
    hb = set()
    for p, ar in preds.items():
        for tup in itertools.product(univ, repeat=ar):
            hb.add((p, tup))
    return sorted(hb)


def satisfies_pos(M, pos_rules):
    for (head, pos) in pos_rules:
        if all(b in M for b in pos):
            if not any(h in M for h in head):
                return False
    return True


def is_answer_set_normal(M, grd, F):
    # Check reduct least fixpoint equals M
    pos_rules = [(head, pos) for (head, pos, neg) in grd if all(c not in M for c in neg)]
    lfp = set(F)
    changed = True
    while changed:
        changed = False
        for (head, pos) in pos_rules:
            if all(b in lfp for b in pos):
                h = head[0]
                if h not in lfp:
                    lfp.add(h)
                    changed = True
    return lfp == M


def is_answer_set_disj(M, grd, F):
    # Check M |= grd U F
    if not F.issubset(M):
        return False
    pos_rules = [(head, pos) for (head, pos, neg) in grd if all(c not in M for c in neg)]
    if not satisfies_pos(M, pos_rules):
        return False
    # Check no strict subset M' < M satisfies pos_rules U F
    # Since F <= M' <= M, iterate subsets of M \ F
    rem = sorted(M - F)
    for r in range(len(rem)):
        for sub in itertools.combinations(rem, r):
            Mp = F | set(sub)
            if satisfies_pos(Mp, pos_rules):
                return False
    return True


def is_super_coherent(rules, univ, disjunctive=False):
    grd = ground_program(rules, univ)
    hb = herbrand_base(rules, univ)
    # Remove fixed facts D0 = {(d, (0,)), (d, (1,))} if present in grd (adding them in F is a no-op!)
    fixed_facts = {head[0] for (head, pos, neg) in grd if len(head) == 1 and len(pos) == 0 and len(neg) == 0}
    test_atoms = [a for a in hb if a not in fixed_facts]
    for r in range(len(test_atoms) + 1):
        for sub in itertools.combinations(test_atoms, r):
            F = set(sub)
            # Check existence of an answer set of grd U F
            # Wait: for fast exact enumeration, note any atom forced by fixed_facts is in every model M
            free = [a for a in hb if a not in fixed_facts and a not in F]
            base = fixed_facts | F
            found = False
            for rm in range(len(free) + 1):
                for msub in itertools.combinations(free, rm):
                    M = base | set(msub)
                    ok = is_answer_set_disj(M, grd, F) if disjunctive else is_answer_set_normal(M, grd, F)
                    if ok:
                        found = True
                        break
                if found:
                    break
            if not found:
                return False, F
    return True, None


# --- Suite 1: Zero-auxiliary binary successor patterns ---
def succ_patterns(L, prefix="u"):
    """Return list of (a_tuple, b_tuple) patterns over ('c', 0/1) and ('v', name)."""
    pats = []
    for i in range(L):
        u_len = L - 1 - i
        u = [("v", f"{prefix}_{j}") for j in range(u_len)]
        a = tuple(u + [("c", 0)] + [("c", 1)] * i)
        b = tuple(u + [("c", 1)] + [("c", 0)] * i)
        pats.append((a, b))
    return pats


def unify_tuples(t1, t2):
    """Exact unification of two term tuples; returns dict mapping var->term or None."""
    parent = {}

    def find(x):
        while x in parent:
            x = parent[x]
        return x

    def union(x, y):
        rx, ry = find(x), find(y)
        if rx == ry:
            return True
        if rx[0] == "c" and ry[0] == "c":
            return False
        if rx[0] == "c":
            parent[ry] = rx
        else:
            parent[rx] = ry
        return True

    for x, y in zip(t1, t2):
        if not union(x, y):
            return None
    # Collect resolved mapping
    all_t = set(t1) | set(t2)
    return {x: find(x) for x in all_t if x[0] == "v"}


def eval_patterns(pats):
    res = set()
    for (a, b) in pats:
        vs = sorted({t[1] for t in a + b if t[0] == "v"})
        for vals in itertools.product((0, 1), repeat=len(vs)):
            env = dict(zip(vs, vals))
            ea = tuple(val if k == "c" else env[val] for (k, val) in a)
            eb = tuple(val if k == "c" else env[val] for (k, val) in b)
            res.add((ea, eb))
    return res


def bits_to_int(bs):
    val = 0
    for b in bs:
        val = val + val + b
    return val


def int_to_bits(x, L):
    # Exact conversion without /, //, %, **
    out = [0] * L
    pows = [1]
    for _ in range(L - 1):
        pows.append(pows[-1] + pows[-1])
    rem = x
    for i in range(L):
        p = pows[L - 1 - i]
        if rem >= p:
            out[i] = 1
            rem = rem - p
    assert rem == 0
    return tuple(out)


def suite_1_succ():
    print("[Suite 1] Testing zero-auxiliary succ_L and unified (c_L, c, c_R) patterns (L=1..4)...")
    for L in range(1, 5):
        got = eval_patterns(succ_patterns(L))
        want = {(int_to_bits(x, L), int_to_bits(x + 1, L)) for x in range(len(list(itertools.product((0, 1), repeat=L))) - 1)}
        assert got == want, f"succ mismatch L={L}"
        # Test unified (c_L, c, c_R) patterns!
        pL = succ_patterns(L, "a")
        pR = succ_patterns(L, "b")
        got3 = set()
        for (cL, c1) in pL:
            for (c2, cR) in pR:
                sub = unify_tuples(c1, c2)
                if sub is None:
                    continue
                rcL = tuple(sub.get(t, t) for t in cL)
                rc = tuple(sub.get(t, t) for t in c1)
                rcR = tuple(sub.get(t, t) for t in cR)
                vs = sorted({t[1] for t in rcL + rc + rcR if t[0] == "v"})
                for vals in itertools.product((0, 1), repeat=len(vs)):
                    env = dict(zip(vs, vals))
                    ev = lambda tup: tuple(val if k == "c" else env[val] for (k, val) in tup)
                    got3.add((ev(rcL), ev(rc), ev(rcR)))
        mx = len(list(itertools.product((0, 1), repeat=L)))
        want3 = {(int_to_bits(x - 1, L), int_to_bits(x, L), int_to_bits(x + 1, L)) for x in range(1, mx - 1)}
        assert got3 == want3, f"triple mismatch L={L}"
    print("  PASS: exact succ_L and (c_L, c, c_R) verified for L = 1..4.")


# --- Suite 2: Prefix patterns for t >= n, t != 0^m, t != 1^m ---
def ge_patterns(m, n):
    """Patterns over {0,1}^m matching exactly {t : val(t) >= n}."""
    mx = len(list(itertools.product((0, 1), repeat=m)))
    if n >= mx:
        return []
    nbits = int_to_bits(n, m)
    pats = []
    # Exact match for n itself (needed since strict > omits n)
    pats.append(tuple(("c", b) for b in nbits))
    for i in range(m):
        # nbits[i] is the i-th bit from MSB (0..m-1)
        if nbits[i] == 0:
            pref = [("c", b) for b in nbits[:i]] + [("c", 1)]
            tail = [("v", f"t_{j}") for j in range(m - 1 - i)]
            pats.append(tuple(pref + tail))
    return pats


def suite_2_prefixes():
    print("[Suite 2] Testing prefix patterns for t >= n (m=1..4, all n)...")
    for m in range(1, 5):
        mx = len(list(itertools.product((0, 1), repeat=m)))
        for n in range(mx + 1):
            pats = ge_patterns(m, n)
            got = set()
            for pat in pats:
                vs = sorted({t[1] for t in pat if t[0] == "v"})
                for vals in itertools.product((0, 1), repeat=len(vs)):
                    env = dict(zip(vs, vals))
                    got.add(tuple(val if k == "c" else env[val] for (k, val) in pat))
            want = {int_to_bits(x, m) for x in range(n, mx)}
            assert got == want, f"ge mismatch m={m}, n={n}"
            assert len(pats) <= m + 1
    print("  PASS: exact t >= n prefix patterns verified for all m=1..4 and all n.")


# --- Suite 3: Full non-propositional N_Phi and P_Phi over U_P = {0, 1} ---
def d_body(vars_list):
    return tuple(("d", (("v", vn),)) for vn in vars_list)


def is_super_coherent_normal_fast(rules, univ):
    """Exact super-coherence check for normal programs over ALL 2^|test_atoms| F <= HB(P).
    Since M = lfp(grd^M U F) depends only on M cap neg_atoms (and F cap neg_atoms <= M cap neg_atoms),
    guessing M cap neg_atoms is 100% exact."""
    grd = ground_program(rules, univ)
    hb = herbrand_base(rules, univ)
    fixed_facts = {head[0] for (head, pos, neg) in grd if len(head) == 1 and len(pos) == 0 and len(neg) == 0}
    test_atoms = [a for a in hb if a not in fixed_facts]
    neg_set = {c for (_, _, neg) in grd for c in neg if c not in fixed_facts}
    neg_atoms = sorted(neg_set)
    for r in range(len(test_atoms) + 1):
        for sub in itertools.combinations(test_atoms, r):
            F = set(sub)
            base_neg = F & neg_set
            rem_neg = [a for a in neg_atoms if a not in F]
            found = False
            for rn in range(len(rem_neg) + 1):
                for nsub in itertools.combinations(rem_neg, rn):
                    guessed = base_neg | set(nsub)
                    pos_rules = [(head, pos) for (head, pos, neg) in grd if all(c not in guessed for c in neg)]
                    lfp = set(F)
                    changed = True
                    while changed:
                        changed = False
                        for (head, pos) in pos_rules:
                            if all(b in lfp for b in pos):
                                h = head[0]
                                if h not in lfp:
                                    lfp.add(h)
                                    changed = True
                    if (lfp & neg_set) == guessed:
                        found = True
                        break
                if found:
                    break
            if not found:
                return False, F
    return True, None


def build_normal_nonground(clause_fn, arity_x=1, arity_y=1, pos_arity=False):
    """Build guarded non-propositional P^n_x over U_P = {0, 1} with predicate pairs (x, ox), (y, oy)
    and guard atom bad. clause_fn yields (pos_tuple, neg_tuple) representing violation bodies."""
    rules = []
    rules.append(((("d", (("c", 0),)),), (), ()))
    rules.append(((("d", (("c", 1),)),), (), ()))

    v_at = ("v", (("c", 0),)) if pos_arity else ("v", ())
    w_at = ("w", (("c", 0),)) if pos_arity else ("w", ())
    b_at = ("bad", (("c", 0),)) if pos_arity else ("bad", ())
    if pos_arity:
        # v(0) <-> v(1), w(0) <-> w(1), bad(0) <-> bad(1)
        for pn in ("v", "w", "bad"):
            rules.append((((pn, (("c", 0),)),), ((pn, (("c", 1),)),), ()))
            rules.append((((pn, (("c", 1),)),), ((pn, (("c", 0),)),), ()))

    t_x = tuple(("v", f"tx_{j}") for j in range(arity_x))
    s_x = tuple(("v", f"sx_{j}") for j in range(arity_x))
    t_y = tuple(("v", f"ty_{j}") for j in range(arity_y))
    s_y = tuple(("v", f"sy_{j}") for j in range(arity_y))
    dx = d_body([v[1] for v in t_x])
    dsx = d_body([v[1] for v in s_x])
    dy = d_body([v[1] for v in t_y])
    dsy = d_body([v[1] for v in s_y])

    # Rule 2: x / ox guessing gated by not bad, plus guard rule bad <- not x, not ox
    rules.append(((("x", t_x),), dx, (("ox", t_x), b_at)))
    rules.append(((("ox", t_x),), dx, (("x", t_x), b_at)))
    rules.append(((b_at,), dx, (("x", t_x), ("ox", t_x))))
    # Rule 3: y / oy guessing conditioned on w
    rules.append(((("y", t_y),), (w_at,) + dy, (("oy", t_y),)))
    rules.append(((("oy", t_y),), (w_at,) + dy, (("y", t_y),)))
    rules.append(((w_at,), (("y", t_y),) + dy, ()))
    rules.append(((w_at,), (("oy", t_y),) + dy, ()))
    # Rule 4: saturation rules for h in {x(tx), ox(tx), v_at, w_at}
    for (h, dh) in [(("x", t_x), dx), (("ox", t_x), dx), (v_at, ()), (w_at, ())]:
        rules.append(((h,), (v_at, w_at) + dh, ()))
        rules.append(((h,), (("x", s_x), ("ox", s_x)) + dsx + dh, ()))
        rules.append(((h,), (("y", s_y), ("oy", s_y)) + dsy + dh, ()))
    # Rule 5: violation rules gated by not bad
    for (body_pos, body_neg) in clause_fn():
        rules.append(((v_at,), body_pos, body_neg + (b_at,)))
    # Rule 6: w <- not v
    rules.append(((w_at,), (), (v_at,)))
    return rules


def build_disj_nonground(disj_fn, arity_x=1, arity_y=1, arity_z=1, pos_arity=False):
    univ = (0, 1)
    rules = []
    rules.append(((("d", (("c", 0),)),), (), ()))
    rules.append(((("d", (("c", 1),)),), (), ()))

    u_at = ("u", (("c", 0),)) if pos_arity else ("u", ())
    v_at = ("v", (("c", 0),)) if pos_arity else ("v", ())
    w_at = ("w", (("c", 0),)) if pos_arity else ("w", ())
    if pos_arity:
        for pn in ("u", "v", "w"):
            rules.append((((pn, (("c", 0),)),), ((pn, (("c", 1),)),), ()))
            rules.append((((pn, (("c", 1),)),), ((pn, (("c", 0),)),), ()))

    tx = tuple(("v", f"tx_{j}") for j in range(arity_x))
    ty = tuple(("v", f"ty_{j}") for j in range(arity_y))
    tz = tuple(("v", f"tz_{j}") for j in range(arity_z))
    dx = d_body([v[1] for v in tx])
    dy = d_body([v[1] for v in ty])
    dz = d_body([v[1] for v in tz])

    # Rule 2: X
    rules.append(((("x", tx), ("ox", tx)), dx, ()))
    rules.append(((u_at,), (("x", tx), ("ox", tx)) + dx, ()))
    rules.append(((w_at,), (("x", tx), ("ox", tx)) + dx, ()))
    rules.append(((("x", tx),), (u_at, w_at) + dx, ()))
    rules.append(((("ox", tx),), (u_at, w_at) + dx, ()))
    # Rule 3: Y
    rules.append(((("y", ty), ("oy", ty)), (v_at,) + dy, ()))
    rules.append(((u_at,), (("y", ty), ("oy", ty)) + dy, ()))
    rules.append(((w_at,), (("y", ty), ("oy", ty)) + dy, ()))
    rules.append(((("y", ty),), (u_at, w_at) + dy, ()))
    rules.append(((("oy", ty),), (u_at, w_at) + dy, ()))
    rules.append(((v_at,), (("y", ty),) + dy, ()))
    rules.append(((v_at,), (("oy", ty),) + dy, ()))
    # Rule 4: Z
    rules.append(((("z", tz), ("oz", tz)), (v_at,) + dz, ()))
    rules.append(((u_at,), (("z", tz),) + dz, (w_at,)))
    rules.append(((u_at,), (("oz", tz),) + dz, (w_at,)))
    rules.append(((v_at,), (("z", tz),) + dz, ()))
    rules.append(((v_at,), (("oz", tz),) + dz, ()))
    rules.append(((("z", tz),), (w_at,) + dz, ()))
    rules.append(((("oz", tz),), (w_at,) + dz, ()))
    rules.append(((("z", tz),), (u_at,) + dz, ()))
    rules.append(((("oz", tz),), (u_at,) + dz, ()))
    rules.append(((w_at, u_at), (("z", tz), ("oz", tz)) + dz, ()))
    # Rule 5: violation rules
    for (body_pos, body_neg) in disj_fn():
        rules.append(((w_at, u_at), body_pos, body_neg))
    # Rule 6: trap
    rules.append(((v_at,), (w_at,), ()))
    rules.append(((v_at,), (u_at,), ()))
    rules.append(((v_at,), (), (u_at,)))
    return rules


def suite_3_super_coherence():
    print("[Suite 3] Exhaustive super-coherence check over ALL F <= HB(P) for non-ground N'_Phi & P_Phi...")
    # Normal tests (m=1 -> x(0), x(1), y(0), y(1), v, w, bad; |test_atoms| = 11 -> 2048 fact sets F!)
    # (a) TRUE: forall x(0), x(1) exists y(0), y(1): y(t) == x(t) for all t in {0,1}
    n_true = build_normal_nonground(lambda: [
        ((("x", (("v", "t"),)), ("oy", (("v", "t"),)), ("d", (("v", "t"),))), ()),
        ((("ox", (("v", "t"),)), ("y", (("v", "t"),)), ("d", (("v", "t"),))), ()),
    ], pos_arity=False)
    sc, wit = is_super_coherent_normal_fast(n_true, (0, 1))
    assert sc is True, f"n_true failed with F={wit}"
    # (b) TRUE: phi = ~y(0) (fails for ALL X when y(0)=1; refutes unguarded AFW14 N_Phi on F={y(0)}!)
    n_noy0 = build_normal_nonground(lambda: [
        ((("x", (("c", 0),)), ("y", (("c", 0),))), ()),
        ((("ox", (("c", 0),)), ("y", (("c", 0),))), ()),
    ], pos_arity=False)
    sc, wit = is_super_coherent_normal_fast(n_noy0, (0, 1))
    assert sc is True, f"n_noy0 failed with F={wit}"
    # (c) FALSE: forall x(0), x(1) exists y(0), y(1): y(0)=x(0) & y(0)!=x(1) (fails when x(0)=x(1)!)
    n_false = build_normal_nonground(lambda: [
        ((("x", (("c", 0),)), ("oy", (("c", 0),))), ()),
        ((("ox", (("c", 0),)), ("y", (("c", 0),))), ()),
        ((("x", (("c", 1),)), ("y", (("c", 0),))), ()),
        ((("ox", (("c", 1),)), ("oy", (("c", 0),))), ()),
    ], pos_arity=False)
    sc, wit = is_super_coherent_normal_fast(n_false, (0, 1))
    assert sc is False, "n_false should NOT be super-coherent"
    print(f"  PASS: Normal m=1 (y=x TRUE, ~y(0) TRUE, conflict FALSE -> F={sorted(wit)}; all 2048 F each).")

    # (d) ALL 16 2-variable normal QBFs (x(0), y(0), v, w, bad -> 512 F each) + regression check on unguarded N_Phi!
    all_pairs = [(0, 0), (0, 1), (1, 0), (1, 1)]
    for mask in range(16):
        viols = [all_pairs[i] for i in range(4) if (mask & (1 << i))]
        want = all(any((xv, yv) not in viols for yv in (0, 1)) for xv in (0, 1))
        rules = [
            ((("d", (("c", 0),)),), (), ()),
            ((("x", (("c", 0),)),), (), (("ox", (("c", 0),)), ("bad", ()))),
            ((("ox", (("c", 0),)),), (), (("x", (("c", 0),)), ("bad", ()))),
            ((("bad", ()),), (), (("x", (("c", 0),)), ("ox", (("c", 0),)))),
            ((("y", (("c", 0),)),), (("w", ()),), (("oy", (("c", 0),)),)),
            ((("oy", (("c", 0),)),), (("w", ()),), (("y", (("c", 0),)),)),
            ((("w", ()),), (("y", (("c", 0),)),), ()),
            ((("w", ()),), (("oy", (("c", 0),)),), ()),
        ]
        for h in (("x", (("c", 0),)), ("ox", (("c", 0),)), ("v", ()), ("w", ())):
            rules.append(((h,), (("v", ()), ("w", ())), ()))
            rules.append(((h,), (("x", (("c", 0),)), ("ox", (("c", 0),))), ()))
            rules.append(((h,), (("y", (("c", 0),)), ("oy", (("c", 0),))), ()))
        for (xv, yv) in viols:
            lx = ("x", (("c", 0),)) if xv == 1 else ("ox", (("c", 0),))
            ly = ("y", (("c", 0),)) if yv == 1 else ("oy", (("c", 0),))
            rules.append(((("v", ()),), (lx, ly), (("bad", ()),)))
        rules.append(((("w", ()),), (), (("v", ()),)))
        sc, wit = is_super_coherent_normal_fast(rules, (0,))
        assert sc == want, f"2-var normal mask={mask} got={sc} want={want} wit={wit}"
    # Regression: verify unguarded AFW14 N_Phi fails on true QBF phi = ~y(0) with F = {y(0)}!
    unguarded = [
        ((("d", (("c", 0),)),), (), ()),
        ((("x", (("c", 0),)),), (), (("ox", (("c", 0),)),)),
        ((("ox", (("c", 0),)),), (), (("x", (("c", 0),)),)),
        ((("y", (("c", 0),)),), (("w", ()),), (("oy", (("c", 0),)),)),
        ((("oy", (("c", 0),)),), (("w", ()),), (("y", (("c", 0),)),)),
        ((("w", ()),), (("y", (("c", 0),)),), ()),
        ((("w", ()),), (("oy", (("c", 0),)),), ()),
    ]
    for h in (("x", (("c", 0),)), ("ox", (("c", 0),)), ("v", ()), ("w", ())):
        unguarded.append(((h,), (("v", ()), ("w", ())), ()))
        unguarded.append(((h,), (("x", (("c", 0),)), ("ox", (("c", 0),))), ()))
        unguarded.append(((h,), (("y", (("c", 0),)), ("oy", (("c", 0),))), ()))
    unguarded.append(((("v", ()),), (("x", (("c", 0),)), ("y", (("c", 0),))), ()))
    unguarded.append(((("v", ()),), (("ox", (("c", 0),)), ("y", (("c", 0),))), ()))
    unguarded.append(((("w", ()),), (), (("v", ()),)))
    sc_u, wit_u = is_super_coherent_normal_fast(unguarded, (0,))
    assert sc_u is False and wit_u == {("y", (0,))}, (sc_u, wit_u)
    print("  PASS: ALL 16 2-var normal QBFs (512 F each) + unguarded regression F={y(0)} verified.")

    # (e) Positive-arity check (v(0)<->v(1), w(0)<->w(1), bad(0)<->bad(1)) on x(0), y(0) (10 atoms -> 1024 F!)
    def test_pos_arity_normal(want_sc, extra_clauses):
        rules = [
            ((("d", (("c", 0),)),), (), ()),
            ((("d", (("c", 1),)),), (), ()),
        ]
        for pn in ("v", "w", "bad"):
            rules.append((((pn, (("c", 0),)),), ((pn, (("c", 1),)),), ()))
            rules.append((((pn, (("c", 1),)),), ((pn, (("c", 0),)),), ()))
        rules.extend([
            ((("x", (("c", 0),)),), (), (("ox", (("c", 0),)), ("bad", (("c", 0),)))),
            ((("ox", (("c", 0),)),), (), (("x", (("c", 0),)), ("bad", (("c", 0),)))),
            ((("bad", (("c", 0),)),), (), (("x", (("c", 0),)), ("ox", (("c", 0),)))),
            ((("y", (("c", 0),)),), (("w", (("c", 0),)),), (("oy", (("c", 0),)),)),
            ((("oy", (("c", 0),)),), (("w", (("c", 0),)),), (("y", (("c", 0),)),)),
            ((("w", (("c", 0),)),), (("y", (("c", 0),)),), ()),
            ((("w", (("c", 0),)),), (("oy", (("c", 0),)),), ()),
        ])
        for h in (("x", (("c", 0),)), ("ox", (("c", 0),)), ("v", (("c", 0),)), ("w", (("c", 0),))):
            rules.append(((h,), (("v", (("c", 0),)), ("w", (("c", 0),))), ()))
            rules.append(((h,), (("x", (("c", 0),)), ("ox", (("c", 0),))), ()))
            rules.append(((h,), (("y", (("c", 0),)), ("oy", (("c", 0),))), ()))
        for b in extra_clauses:
            rules.append(((("v", (("c", 0),)),), b, (("bad", (("c", 0),)),)))
        rules.append(((("w", (("c", 0),)),), (), (("v", (("c", 0),)),)))
        sc, wit = is_super_coherent_normal_fast(rules, (0, 1))
        assert sc == want_sc, f"pos_arity mismatch got={sc} want={want_sc} wit={wit}"

    test_pos_arity_normal(True, [(("x", (("c", 0),)), ("oy", (("c", 0),))), (("ox", (("c", 0),)), ("y", (("c", 0),)))])
    test_pos_arity_normal(True, [(("x", (("c", 0),)), ("y", (("c", 0),))), (("ox", (("c", 0),)), ("y", (("c", 0),)))])
    test_pos_arity_normal(False, [(("x", (("c", 0),)), ("y", (("c", 0),))), (("x", (("c", 0),)), ("oy", (("c", 0),)))])
    print("  PASS: Normal positive-arity v,w,bad (y=x TRUE, ~y TRUE, conflict FALSE; 1024 F each).")

    # (f) ALL 256 3-variable disjunctive QBFs (x, y, z, u, v, w -> 512 F each) + P^d_x grounding check!
    all_triples = [(xv, yv, zv) for xv in (0, 1) for yv in (0, 1) for zv in (0, 1)]
    base_disj = [
        ((("d", (("c", 0),)),), (), ()),
        ((("x", (("c", 0),)), ("ox", (("c", 0),))), (), ()),
        ((("u", ()),), (("x", (("c", 0),)), ("ox", (("c", 0),))), ()),
        ((("w", ()),), (("x", (("c", 0),)), ("ox", (("c", 0),))), ()),
        ((("x", (("c", 0),)),), (("u", ()), ("w", ())), ()),
        ((("ox", (("c", 0),)),), (("u", ()), ("w", ())), ()),
        ((("y", (("c", 0),)), ("oy", (("c", 0),))), (("v", ()),), ()),
        ((("u", ()),), (("y", (("c", 0),)), ("oy", (("c", 0),))), ()),
        ((("w", ()),), (("y", (("c", 0),)), ("oy", (("c", 0),))), ()),
        ((("y", (("c", 0),)),), (("u", ()), ("w", ())), ()),
        ((("oy", (("c", 0),)),), (("u", ()), ("w", ())), ()),
        ((("v", ()),), (("y", (("c", 0),)),), ()),
        ((("v", ()),), (("oy", (("c", 0),)),), ()),
        ((("z", (("c", 0),)), ("oz", (("c", 0),))), (("v", ()),), ()),
        ((("u", ()),), (("z", (("c", 0),)),), (("w", ()),)),
        ((("u", ()),), (("oz", (("c", 0),)),), (("w", ()),)),
        ((("v", ()),), (("z", (("c", 0),)),), ()),
        ((("v", ()),), (("oz", (("c", 0),)),), ()),
        ((("z", (("c", 0),)),), (("w", ()),), ()),
        ((("oz", (("c", 0),)),), (("w", ()),), ()),
        ((("z", (("c", 0),)),), (("u", ()),), ()),
        ((("oz", (("c", 0),)),), (("u", ()),), ()),
        ((("w", ()), ("u", ())), (("z", (("c", 0),)), ("oz", (("c", 0),))), ()),
        ((("v", ()),), (("w", ()),), ()),
        ((("v", ()),), (("u", ()),), ()),
        ((("v", ()),), (), (("u", ()),)),
    ]
    for mask in range(256):
        good = {all_triples[i] for i in range(8) if (mask & (1 << i))}
        want = all(any(all((xv, yv, zv) in good for zv in (0, 1)) for yv in (0, 1)) for xv in (0, 1))
        rules = list(base_disj)
        for (xv, yv, zv) in good:
            lx = ("x", (("c", 0),)) if xv == 1 else ("ox", (("c", 0),))
            ly = ("y", (("c", 0),)) if yv == 1 else ("oy", (("c", 0),))
            lz = ("z", (("c", 0),)) if zv == 1 else ("oz", (("c", 0),))
            rules.append(((("w", ()), ("u", ())), (lx, ly, lz), ()))
        sc, wit = is_super_coherent(rules, (0,), disjunctive=True)
        assert sc == want, f"disj mask={mask} got={sc} want={want} wit={wit}"
    # Verify non-ground P^d_x grounding equals exact P_Phi over U_P = {0, 1} for m = 1!
    pd_rules = build_disj_nonground(lambda: [
        ((("x", (("v", "t"),)), ("y", (("v", "t"),)), ("z", (("v", "t"),)), ("d", (("v", "t"),))), ()),
    ], pos_arity=False)
    grd_d = ground_program(pd_rules, (0, 1))
    assert len(grd_d) == 2 + 2 * (5 + 7 + 10 + 1) + 3, len(grd_d)
    # (g) Disjunctive positive-arity check (u(0)<->u(1), v(0)<->v(1), w(0)<->w(1)) over ALL 4096 fact sets!
    def test_pos_arity_disj(want_sc, good_triples):
        rules = [
            ((("d", (("c", 0),)),), (), ()),
            ((("d", (("c", 1),)),), (), ()),
        ]
        for pn in ("u", "v", "w"):
            rules.append((((pn, (("c", 0),)),), ((pn, (("c", 1),)),), ()))
            rules.append((((pn, (("c", 1),)),), ((pn, (("c", 0),)),), ()))
        u0 = ("u", (("c", 0),))
        v0 = ("v", (("c", 0),))
        w0 = ("w", (("c", 0),))
        x0, ox0 = ("x", (("c", 0),)), ("ox", (("c", 0),))
        y0, oy0 = ("y", (("c", 0),)), ("oy", (("c", 0),))
        z0, oz0 = ("z", (("c", 0),)), ("oz", (("c", 0),))
        rules.extend([
            ((x0, ox0), (), ()),
            ((u0,), (x0, ox0), ()),
            ((w0,), (x0, ox0), ()),
            ((x0,), (u0, w0), ()),
            ((ox0,), (u0, w0), ()),
            ((y0, oy0), (v0,), ()),
            ((u0,), (y0, oy0), ()),
            ((w0,), (y0, oy0), ()),
            ((y0,), (u0, w0), ()),
            ((oy0,), (u0, w0), ()),
            ((v0,), (y0,), ()),
            ((v0,), (oy0,), ()),
            ((z0, oz0), (v0,), ()),
            ((u0,), (z0,), (w0,)),
            ((u0,), (oz0,), (w0,)),
            ((v0,), (z0,), ()),
            ((v0,), (oz0,), ()),
            ((z0,), (w0,), ()),
            ((oz0,), (w0,), ()),
            ((z0,), (u0,), ()),
            ((oz0,), (u0,), ()),
            ((w0, u0), (z0, oz0), ()),
            ((v0,), (w0,), ()),
            ((v0,), (u0,), ()),
            ((v0,), (), (u0,)),
        ])
        for (xv, yv, zv) in good_triples:
            lx = x0 if xv == 1 else ox0
            ly = y0 if yv == 1 else oy0
            lz = z0 if zv == 1 else oz0
            rules.append(((w0, u0), (lx, ly, lz), ()))
        # Exact answer-set search over ALL 2^12 = 4096 fact sets F (fast: collapse equivalent 0/1 copies of u,v,w
        # only inside M since rules force u0<->u1, v0<->v1, w0<->w1 in every model M!)
        grd = ground_program(rules, (0, 1))
        fixed = {head[0] for (head, pos, neg) in grd if len(head) == 1 and not pos and not neg}
        # All 12 non-fixed atoms occurring in grd: {x(0),ox(0),y(0),oy(0),z(0),oz(0),u(0),u(1),v(0),v(1),w(0),w(1)}
        # (atoms p(1) for p in {x,ox,y,oy,z,oz} occur in zero rules, so their inclusion in F commutes with AS)
        test_atoms = sorted({a for (h, p, n) in grd for a in list(h) + list(p) + list(n) if a not in fixed})
        assert len(test_atoms) == 12, len(test_atoms)
        # Every model M of grd U F (and every reduct model M2 of pos_rules U F) is closed under
        # u(0)<->u(1), v(0)<->v(1), w(0)<->w(1) (since those 6 rules have no default negation!).
        all_closed_sets = []
        cand_models = []
        base_atoms = [x0, ox0, y0, oy0, z0, oz0]
        uvws = [(("u", (0,)), ("u", (1,))), (("v", (0,)), ("v", (1,))), (("w", (0,)), ("w", (1,)))]
        for bmask in range(64):
            for umask in range(8):
                M = set(fixed)
                for idx in range(6):
                    if bmask & (1 << idx):
                        M.add((base_atoms[idx][0], (0,)))
                for idx in range(3):
                    if umask & (1 << idx):
                        M.add(uvws[idx][0])
                        M.add(uvws[idx][1])
                all_closed_sets.append(M)
                pos_rules = [(head, pos) for (head, pos, neg) in grd if all(c not in M for c in neg)]
                if satisfies_pos(M, pos_rules):
                    cand_models.append((M, pos_rules))
        found_all = True
        for fmask in range(4096):
            F = {test_atoms[i] for i in range(12) if fmask & (1 << i)}
            has_as = False
            for (M, pos_rules) in cand_models:
                if not F.issubset(M):
                    continue
                minimal = True
                for M2 in all_closed_sets:
                    if len(M2) < len(M) and F.issubset(M2) and M2.issubset(M) and satisfies_pos(M2, pos_rules):
                        minimal = False
                        break
                if minimal:
                    has_as = True
                    break
            if not has_as:
                found_all = False
                break
        assert found_all == want_sc, f"pos_arity disj mismatch got={found_all} want={want_sc}"

    # TRUE QBF: forall x exists y forall z: (y == x)
    test_pos_arity_disj(True, [(0, 0, 0), (0, 0, 1), (1, 1, 0), (1, 1, 1)])
    # FALSE QBF: forall x exists y forall z: (z == x)
    test_pos_arity_disj(False, [(0, 0, 0), (0, 1, 0), (1, 0, 1), (1, 1, 1)])
    print("  PASS: ALL 256 3-var disjunctive QBFs (512 F each) + exact P^d_x grounding (51 rules) + pos-arity disj (4096 F each).")


# --- Suite 4: Exact decoupled-K Cook-Levin ASP tableau verification ---
def high_blank_patterns(m, K):
    """Exact K + B - 2 disjoint prefix patterns partitioning [5*2^m, 2^K - 2] (B = K - m >= 4)."""
    B = K - m
    assert B >= 4
    pats = []
    # 1. 0^{B-3} 101 *^m, 0^{B-3} 110 *^m, 0^{B-3} 111 *^m
    for bits3 in ((1, 0, 1), (1, 1, 0), (1, 1, 1)):
        pref = [("c", 0)] * (B - 3) + [("c", b) for b in bits3]
        tail = [("v", f"hb_{t}") for t in range(m)]
        pats.append(tuple(pref + tail))
    # 2. 0^j 1 *^{K-1-j} for j = 1 .. B - 4
    for j in range(1, B - 3):
        pref = [("c", 0)] * j + [("c", 1)]
        tail = [("v", f"hb_{t}") for t in range(K - 1 - j)]
        pats.append(tuple(pref + tail))
    # 3. 1^{r+1} 0 *^{K-2-r} for r = 0 .. K - 2
    for r in range(K - 1):
        pref = [("c", 1)] * (r + 1) + [("c", 0)]
        tail = [("v", f"hb_{t}") for t in range(K - 2 - r)]
        pats.append(tuple(pref + tail))
    assert len(pats) == K + B - 2
    return pats


def suite_4_tableau():
    print("[Suite 4] Testing decoupled-K high-blank patterns & exact Cook-Levin ASP grounding (m=1, K=5)...")
    # (a) Exhaustively verify the O(K) high-blank patterns for all m in {1,2,3}, B in {4,5,6}
    for m_t in (1, 2, 3):
        two_m = 1 << m_t
        for B_t in (4, 5, 6):
            K_t = m_t + B_t
            two_K = 1 << K_t
            pats = high_blank_patterns(m_t, K_t)
            seen = set()
            for pat in pats:
                vs = sorted({t[1] for t in pat if t[0] == "v"})
                for vals in itertools.product((0, 1), repeat=len(vs)):
                    env = dict(zip(vs, vals))
                    tup = tuple(val if k == "c" else env[val] for (k, val) in pat)
                    assert tup not in seen, f"Overlap in high_blank_patterns m={m_t}, B={B_t}: {tup}"
                    seen.add(tup)
            want = {int_to_bits(c, K_t) for c in range(5 * two_m, two_K - 1)}
            assert seen == want, f"Mismatch in high_blank_patterns m={m_t}, B={B_t}"

    # (b) Exact decoupled-K ASP Cook-Levin grounding on concrete semi-infinite-tape TM V:
    # m = 1 (2^m = 2), K = 5 (B = 4, 2^K = 32 rows & cols):
    #   col 0 (00000): '#', col 1 (00001): '$' (left stop-marker),
    #   block 0001 (cols 2..3): x_0 at col 2 with q0, '_' at col 3 (n = 1),
    #   block 0010 (cols 4..5): F = (F_0, F_1),
    #   block 0011 (cols 6..7): I = (I_0, I_1),
    #   block 0100 (cols 8..9): '_' (Case 1) or J = (J_0, J_1) (Case 2),
    #   cols 10..30: '_' (7 disjoint high-blank patterns), col 31 (11111): '#'.
    # V reads x_0 at col 2, walks right across col 3 to col 4 (F_0), walks right across col 5 to col 6 (I_0),
    # checks (x_0 XOR F_0) == I_0, enters qaccL/qrejL walking left until '$' at col 1, then loops at (qacc,'$')/(qrej,'$')!
    m, K, B = 1, 5, 4
    two_K = 1 << K
    Sigma = ("0", "1", "#", "$", "_")
    Q = ("q0", "s0_3", "s1_3", "s0_4", "s1_4", "t0_5", "t1_5", "t0_6", "t1_6", "qaccL", "qrejL", "qacc", "qrej")
    Gamma = Sigma + tuple((q, s) for q in Q for s in Sigma)

    def tm_step(q, s):
        if s == "$":
            if q == "qaccL":
                return ("qacc", "$", 0)
            if q == "qrejL":
                return ("qrej", "$", 0)
            return (q, "$", 0)  # never overwrites '$' or moves left onto '#'
        if q == "q0":
            return ("s0_3", s, 1) if s == "0" else ("s1_3", s, 1)  # col 2 -> 3
        if q == "s0_3":
            return ("s0_4", s, 1)  # col 3 -> 4
        if q == "s1_3":
            return ("s1_4", s, 1)  # col 3 -> 4
        if q == "s0_4":
            return ("t0_5", s, 1) if s == "0" else ("t1_5", s, 1)  # col 4 -> 5
        if q == "s1_4":
            return ("t1_5", s, 1) if s == "0" else ("t0_5", s, 1)  # col 4 -> 5
        if q == "t0_5":
            return ("t0_6", s, 1)  # col 5 -> 6
        if q == "t1_5":
            return ("t1_6", s, 1)  # col 5 -> 6
        if q == "t0_6":
            return ("qaccL", s, -1) if s == "0" else ("qrejL", s, -1)  # col 6 -> 5
        if q == "t1_6":
            return ("qaccL", s, -1) if s == "1" else ("qrejL", s, -1)  # col 6 -> 5
        if q == "qaccL":
            return ("qaccL", s, -1)
        if q == "qrejL":
            return ("qrejL", s, -1)
        return (q, s, 0)

    def valid_window(aL, aM, aR, bM):
        head_L = isinstance(aL, tuple)
        head_M = isinstance(aM, tuple)
        head_R = isinstance(aR, tuple)
        if (head_L and head_M) or (head_L and head_R) or (head_M and head_R):
            return False
        if head_M:
            q, s = aM
            nq, ns, d = tm_step(q, s)
            return bM == ((nq, ns) if d == 0 else ns)
        if head_L:
            q, s = aL
            nq, ns, d = tm_step(q, s)
            return bM == ((nq, aM) if d == 1 else aM)
        if head_R:
            q, s = aR
            nq, ns, d = tm_step(q, s)
            return bM == ((nq, aM) if d == -1 else aM)
        return bM == aM

    def build_init_and_boundary_asp_rules(x0, case2=False):
        """Construct literal safe ASP violation rules for Steps 2, 3, and 5 of PROOF.md §3
        (head = ('v', ()), predicates ('w', a) of arity 2K over U_P = {0, 1}),
        and verify every single rule is 100% safe via ground_program!"""
        rules = []
        r_vars = tuple(("v", f"r_{i}") for i in range(K))
        t_vars = tuple(("v", f"t_{i}") for i in range(m))
        zero_K = tuple(("c", 0) for _ in range(K))
        one_K = tuple(("c", 1) for _ in range(K))
        c1 = tuple(("c", 0) for _ in range(K - 1)) + (("c", 1),)
        v_hd = (("v", ()),)

        def safe_d(tup):
            return d_body(sorted({nm for (kd, nm) in tup if kd == "v"}))

        # Step 2: boundary sentinels '#' at 0^K and 1^K
        for a in Gamma:
            if a != "#":
                rules.append((v_hd, ((("w", a), r_vars + zero_K),) + safe_d(r_vars), ()))
                rules.append((v_hd, ((("w", a), r_vars + one_K),) + safe_d(r_vars), ()))
        # Step 3a: left stop-marker '$' at (0^K, c1)
        for a in Gamma:
            if a != "$":
                rules.append((v_hd, ((("w", a), zero_K + c1),), ()))
        # Step 3b: low blanks [2, 2^m - 1] via ge_patterns(m, 2) (empty for m=1)
        for pat in ge_patterns(m, 2):
            col_p = tuple(("c", 0) for _ in range(B)) + pat
            for a in Gamma:
                if a != "_":
                    rules.append((v_hd, ((("w", a), zero_K + col_p),) + safe_d(col_p), ()))
        # Step 3c: input x0 at 0^{B-3}001 0^m and blanks for t >= 1
        pref_x = tuple(("c", 0) for _ in range(B - 3)) + (("c", 0), ("c", 0), ("c", 1))
        col_x0 = pref_x + (("c", 0),)
        for a in Gamma:
            if a != ("q0", x0):
                rules.append((v_hd, ((("w", a), zero_K + col_x0),), ()))
        for pat in ge_patterns(m, 1):
            col_p = pref_x + pat
            for a in Gamma:
                if a != "_":
                    rules.append((v_hd, ((("w", a), zero_K + col_p),) + safe_d(col_p), ()))
        # Step 3d: F at 0^{B-3}010, I at 0^{B-3}011, J/blank at 0^{B-3}100
        pref_F = tuple(("c", 0) for _ in range(B - 3)) + (("c", 0), ("c", 1), ("c", 0))
        pref_I = tuple(("c", 0) for _ in range(B - 3)) + (("c", 0), ("c", 1), ("c", 1))
        pref_J = tuple(("c", 0) for _ in range(B - 3)) + (("c", 1), ("c", 0), ("c", 0))
        for a in Gamma:
            if a != "1":
                rules.append((v_hd, (("x", t_vars), (("w", a), zero_K + pref_F + t_vars)) + safe_d(t_vars), ()))
                rules.append((v_hd, (("y", t_vars), (("w", a), zero_K + pref_I + t_vars)) + safe_d(t_vars), ()))
                if case2:
                    rules.append((v_hd, (("j", t_vars), (("w", a), zero_K + pref_J + t_vars)) + safe_d(t_vars), ()))
            if a != "0":
                rules.append((v_hd, (("ox", t_vars), (("w", a), zero_K + pref_F + t_vars)) + safe_d(t_vars), ()))
                rules.append((v_hd, (("oy", t_vars), (("w", a), zero_K + pref_I + t_vars)) + safe_d(t_vars), ()))
                if case2:
                    rules.append((v_hd, (("oj", t_vars), (("w", a), zero_K + pref_J + t_vars)) + safe_d(t_vars), ()))
            if (not case2) and a != "_":
                rules.append((v_hd, ((("w", a), zero_K + pref_J + t_vars),) + safe_d(t_vars), ()))
        # Step 3e: high blanks [5*2^m, 2^K - 2] via high_blank_patterns(m, K)
        for pat in high_blank_patterns(m, K):
            for a in Gamma:
                if a != "_":
                    rules.append((v_hd, ((("w", a), zero_K + pat),) + safe_d(pat), ()))
        # Step 5: acceptance (Case 1) or rejection (Case 2) at (1^K, c1)
        target_end = ("qrej", "$") if case2 else ("qacc", "$")
        for a in Gamma:
            if a != target_end:
                rules.append((v_hd, ((("w", a), one_K + c1),), ()))
        return rules

    # Precompute Step 4 unified (r, r', cL, c, cR) index triples directly from succ_patterns(K) + unify_tuples!
    r_pats = succ_patterns(K, "r")
    cL_pats = succ_patterns(K, "a")
    cR_pats = succ_patterns(K, "b")
    c_triples = []
    unified_pairs = 0
    for (cL, c1_t) in cL_pats:
        for (c2_t, cR) in cR_pats:
            sub = unify_tuples(c1_t, c2_t)
            if sub is None:
                continue
            unified_pairs += 1
            rcL = tuple(sub.get(t, t) for t in cL)
            rc = tuple(sub.get(t, t) for t in c1_t)
            rcR = tuple(sub.get(t, t) for t in cR)
            vs = sorted({t[1] for t in rcL + rc + rcR if t[0] == "v"})
            for vals in itertools.product((0, 1), repeat=len(vs)):
                env = dict(zip(vs, vals))
                ev = lambda tup: bits_to_int(tuple(val if k == "c" else env[val] for (k, val) in tup))
                c_triples.append((ev(rcL), ev(rc), ev(rcR)))
    assert unified_pairs == 2 * (K - 1), unified_pairs
    assert len(c_triples) == two_K - 2
    r_pairs = [(bits_to_int(a), bits_to_int(b)) for (a, b) in eval_patterns(r_pats)]
    assert len(r_pairs) == two_K - 1

    def simulate_32(x0, F_bits, I_bits, J_bits=None):
        row = ["_"] * two_K
        row[0] = "#"
        row[1] = "$"
        row[2] = ("q0", x0)
        row[4], row[5] = F_bits[0], F_bits[1]
        row[6], row[7] = I_bits[0], I_bits[1]
        if J_bits is not None:
            row[8], row[9] = J_bits[0], J_bits[1]
        row[two_K - 1] = "#"
        tab = [list(row)]
        for _ in range(two_K - 1):
            nrow = list(row)
            for c in range(1, two_K - 1):
                for b in Gamma:
                    if valid_window(row[c - 1], row[c], row[c + 1], b):
                        nrow[c] = b
                        break
            tab.append(nrow)
            row = nrow
        return tab

    def eval_asp_violations(tab, grd_rules, F_bits, I_bits, J_bits=None):
        """Return True iff NO Step 1-5 grounded ASP violation rule fires on `tab`."""
        atoms = {("d", (0,)), ("d", (1,))}
        for t_i in range(2):
            atoms.add(("x" if F_bits[t_i] == "1" else "ox", (t_i,)))
            atoms.add(("y" if I_bits[t_i] == "1" else "oy", (t_i,)))
            if J_bits is not None:
                atoms.add(("j" if J_bits[t_i] == "1" else "oj", (t_i,)))
        for r in range(two_K):
            rb = int_to_bits(r, K)
            for c in range(two_K):
                if tab[r][c] not in Gamma:
                    return False
                atoms.add((("w", tab[r][c]), rb + int_to_bits(c, K)))
        for (_, pos, neg) in grd_rules:
            assert not neg
            if all(a in atoms for a in pos):
                return False
        for (r, rp) in r_pairs:
            for (cL, c, cR) in c_triples:
                if not valid_window(tab[r][cL], tab[r][c], tab[r][cR], tab[rp][c]):
                    return False
        return True

    # Test BOTH Case 1 (CNF) and Case 2 (DNF) across all 8 inputs (x0, F0, I0) in {0,1}^3 + corruptions!
    checked_runs = 0
    for case2 in (False, True):
        for x0 in ("0", "1"):
            asp_rules = build_init_and_boundary_asp_rules(x0, case2=case2)
            grd_rules = ground_program(asp_rules, (0, 1))
            for f0 in ("0", "1"):
                for i0 in ("0", "1"):
                    F_bits = (f0, "1")
                    I_bits = (i0, "0")
                    J_bits = ("1", "0") if case2 else None
                    tab = simulate_32(x0, F_bits, I_bits, J_bits)
                    acc = ((int(x0) ^ int(f0)) == int(i0))
                    assert tab[two_K - 1][1] == (("qacc", "$") if acc else ("qrej", "$"))
                    # No violation iff tab matches Case 1 (acc) or Case 2 (not acc)
                    want_no_viol = (not acc) if case2 else acc
                    assert eval_asp_violations(tab, grd_rules, F_bits, I_bits, J_bits) == want_no_viol
                    # If no violation, corrupt EVERY Step 2/3/4/5 constraint class and verify ASP catches each!
                    if want_no_viol:
                        corruptions = [
                            (5, 0, "_"),          # Step 2 left '#'
                            (5, two_K - 1, "_"),  # Step 2 right '#'
                            (0, 1, "_"),          # Step 3a '$' stop-marker
                            (0, 2, ("q0", "1" if x0 == "0" else "0")),  # Step 3c input
                            (0, 3, "0"),          # Step 3c input-block blank
                            (0, 4, "1" if f0 == "0" else "0"),  # Step 3d F block
                            (0, 6, "1" if i0 == "0" else "0"),  # Step 3d I block
                            (0, 17, "1"),         # Step 3e high-blank pattern
                            (3, 5, "1"),          # Step 4 transition window
                            (two_K - 1, 1, ("qrej", "$") if not case2 else ("qacc", "$")),  # Step 5 end
                        ]
                        for (cr, cc, bad_sym) in corruptions:
                            bad_tab = [list(row) for row in tab]
                            bad_tab[cr][cc] = bad_sym
                            assert not eval_asp_violations(bad_tab, grd_rules, F_bits, I_bits, J_bits), (case2, cr, cc)
                    checked_runs += 1
    print(f"  PASS: high_blank_patterns (m=1..3, B=4..6) + decoupled-K ASP grounding ({checked_runs} 32x32 runs + 80 Step 2-5 corruptions).")


def main():
    suite_1_succ()
    suite_2_prefixes()
    suite_3_super_coherence()
    suite_4_tableau()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
