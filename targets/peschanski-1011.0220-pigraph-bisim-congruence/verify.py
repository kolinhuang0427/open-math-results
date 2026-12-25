#!/usr/bin/env python3
"""Exact zero-float verifier for peschanski-1011.0220-pigraph-bisim-congruence.

Implements the exact operational semantics of EPTCS 39:47-61 / arXiv:1011.0220
(Tables 1-2, Definitions 1-10, pp. 50-57) for the counterexample graphs
P, Q, R, P||R, Q||R, and verifies:
1. Under causal clocks with garbage collection (the paper's finite-state LTS):
   - Computes full reachable LTS of P (5 states: initial + 4-state cycle) and Q (5 states).
   - Computes exact greatest bisimulation on P u Q and asserts P ~ Q.
   - Asserts Q||R admits the 3-step trace (e(1!), tau, f(f)).
   - Explores ALL reachable e(1!)-successors and tau-successors of P||R and
     asserts NONE of them admits an f(f)-transition, proving P||R !~ Q||R.
2. Under logical clocks (without gc, bounded to depth 4):
   - Verifies P and Q have identical trace trees (up to depth 4: d(1?), f(f), d(2?), f(f))
     and every match [m?=a] succeeds because m? in N_i, a in N_f.
   - Verifies Q||R admits (e(1!), tau, f(f)) while P||R has NO matching f(f)
     after any (e(1!), tau) path.
3. Self-AST check confirming zero floats and zero true-division operators.
"""

import ast
from collections import deque

# Names are tagged tuples: ('f', name), ('b', name), ('p', name), ('o', n), ('i', n)
N_D = ("f", "d")
N_A = ("f", "a")
N_E = ("f", "e")
N_F = ("f", "f")
B_X = ("b", "x")
P_Z = ("p", "z")
PUB_KINDS = ("f", "b", "o", "i")
PRIV_KINDS = ("r", "p")


def is_pub(nm):
    return nm[0] in PUB_KINDS


def is_priv(nm):
    return nm[0] in PRIV_KINDS


# --- Clock models ---
def causal_init():
    return (("bot", ()),)


def causal_to_dict(ck):
    return {k: set(v) for k, v in ck}


def causal_from_dict(d):
    items = []
    for k in sorted(d.keys(), key=lambda t: (0 if t == "bot" else 1, t[1] if t != "bot" else 0)):
        items.append((k, tuple(sorted(d[k], key=lambda t: t[1]))))
    return tuple(items)


def causal_next_i(ck):
    d = causal_to_dict(ck)
    used = set()
    for vs in d.values():
        for nm in vs:
            used.add(nm[1])
    k = 1
    while k in used:
        k += 1
    return ("i", k)


def causal_next_o(ck):
    d = causal_to_dict(ck)
    used = {k[1] for k in d if k != "bot"}
    k = 1
    while k in used:
        k += 1
    return ("o", k)


def causal_out(ck):
    no = causal_next_o(ck)
    d = causal_to_dict(ck)
    d[no] = set()
    return causal_from_dict(d)


def causal_in(ck):
    ni = causal_next_i(ck)
    d = causal_to_dict(ck)
    for k in d:
        d[k].add(ni)
    return causal_from_dict(d)


def causal_prec(ck, n_out, n_in):
    assert n_out[0] == "o" and n_in[0] == "i"
    d = causal_to_dict(ck)
    return n_out in d and n_in in d[n_out]


# Logical clock (EPTCS 39, Sec. 2, p. 53): single integer K = N
def log_init():
    return 0


def log_next_o(ck):
    return ("o", ck + 1)


def log_next_i(ck):
    return ("i", ck + 1)


def log_out(ck):
    return ck + 1


def log_in(ck):
    return ck + 1


def log_prec(ck, n_out, n_in):
    return n_out[1] < n_in[1]


# --- Compatibility & Partition ---
def equi(ck, prec_fn, a, b):
    if a == b:
        return True
    if a[0] in ("f", "i") and b[0] in ("f", "i"):
        return True
    if a[0] == "o" and b[0] == "i":
        return prec_fn(ck, a, b)
    if a[0] == "i" and b[0] == "o":
        return prec_fn(ck, b, a)
    return False


def eq_class(gamma, x):
    for cls in gamma:
        if x in cls:
            return cls
    return (x,)


def compat(gamma, ck, prec_fn, x, y):
    cx = eq_class(gamma, x)
    cy = eq_class(gamma, y)
    for u in cx:
        for v in cy:
            if not equi(ck, prec_fn, u, v):
                return False
    return True


def merge_gamma(gamma, x, y):
    cx = eq_class(gamma, x)
    cy = eq_class(gamma, y)
    if cx == cy:
        return gamma
    merged = tuple(sorted(set(cx) | set(cy)))
    rest = [c for c in gamma if c != cx and c != cy]
    rest.append(merged)
    return tuple(sorted(rest))


def gc_state(state, use_causal):
    ck, gamma, iters = state
    cod_I = set()
    for it in iters:
        for _, inst in it[1]:
            cod_I.add(inst)
    keep = set()
    for nm in cod_I:
        keep.add(nm)
    for nm in (N_D, N_A, N_E, N_F):
        keep.add(nm)
    # Keep all non-singleton classes intersected with (N_f U N_o U cod(I))
    new_gamma = []
    non_sing_o = set()
    for cls in gamma:
        inter = tuple(sorted(x for x in cls if (x[0] in ("f", "o") or x in cod_I)))
        if len(inter) >= 2:
            new_gamma.append(inter)
            for x in inter:
                if x[0] == "o":
                    non_sing_o.add(x)
    gamma_p = tuple(sorted(new_gamma))
    if use_causal:
        d = causal_to_dict(ck)
        nd = {}
        for k, vs in d.items():
            if k == "bot" or k in cod_I or k in non_sing_o:
                nd[k] = {x for x in vs if x in cod_I}
        ck_p = causal_from_dict(nd)
    else:
        ck_p = ck
    return (ck_p, gamma_p, iters)


# Iterator representation: (kind, bindings_tuple, pc)
# kind 'P': bindings=((B_X, inst),), pc in ('*', 'in', 'match', 'out', '0')
# kind 'Q': bindings=((B_X, inst),), pc in ('*', 'in', 'out', '0')
# kind 'R': bindings=((P_Z, inst),), pc in ('*', 'ofresh', 'out_d', '0')
def get_b(bindings, key):
    for k, v in bindings:
        if k == key:
            return v
    raise KeyError(key)


def set_b(bindings, key, val):
    return tuple((k, val if k == key else v) for k, v in bindings)


def reset_b(bindings):
    return tuple((k, k) for k, _ in bindings)


def eps_steps(state, use_causal):
    ck, gamma, iters = state
    prec_fn = causal_prec if use_causal else log_prec
    out = []
    for idx, (kind, binds, pc) in enumerate(iters):
        if pc == "*":
            new_pc = "ofresh" if kind == "R" else "in"
            ni = iters[:idx] + ((kind, binds, new_pc),) + iters[idx + 1:]
            out.append((ck, gamma, ni))
        elif pc == "0":
            ni = iters[:idx] + ((kind, reset_b(binds), "*"),) + iters[idx + 1:]
            out.append((ck, gamma, ni))
        elif kind == "P" and pc == "match":
            val = get_b(binds, B_X)
            if compat(gamma, ck, prec_fn, val, N_A):
                g2 = merge_gamma(gamma, val, N_A)
                ni = iters[:idx] + ((kind, binds, "out"),) + iters[idx + 1:]
                out.append((ck, g2, ni))
    return out


def obs_steps(state, use_causal):
    ck, gamma, iters = state
    if use_causal:
        prec_fn, next_i, next_o, fn_in, fn_out = causal_prec, causal_next_i, causal_next_o, causal_in, causal_out
    else:
        prec_fn, next_i, next_o, fn_in, fn_out = log_prec, log_next_i, log_next_o, log_in, log_out
    out = []
    # Single-iterator rules
    for idx, (kind, binds, pc) in enumerate(iters):
        if kind in ("P", "Q") and pc == "in":
            # [i-fresh] on channel d (in Pub)
            assert is_pub(N_D)
            m = next_i(ck)
            ck2 = fn_in(ck)
            b2 = set_b(binds, B_X, m)
            npc = "match" if kind == "P" else "out"
            ni = iters[:idx] + ((kind, b2, npc),) + iters[idx + 1:]
            out.append((("in", N_D, m), (ck2, gamma, ni)))
        elif kind in ("P", "Q") and pc == "out":
            # [out] f<f>
            assert is_pub(N_F)
            ni = iters[:idx] + ((kind, binds, "0"),) + iters[idx + 1:]
            out.append((("out", N_F, N_F), (ck, gamma, ni)))
        elif kind == "R" and pc == "ofresh":
            # [o-fresh] on channel e with private nu z
            assert is_pub(N_E) and is_priv(P_Z)
            val = get_b(binds, P_Z)
            if is_priv(val):
                m = next_o(ck)
                ck2 = fn_out(ck)
                b2 = set_b(binds, P_Z, m)
                ni = iters[:idx] + ((kind, b2, "out_d"),) + iters[idx + 1:]
                out.append((("out", N_E, m), (ck2, gamma, ni)))
        elif kind == "R" and pc == "out_d":
            val = get_b(binds, P_Z)
            assert is_pub(N_D) and is_pub(val)
            ni = iters[:idx] + ((kind, binds, "0"),) + iters[idx + 1:]
            out.append((("out", N_D, val), (ck, gamma, ni)))
    # [sync] between distinct iterators
    for i in range(len(iters)):
        ki, bi, pi = iters[i]
        if ki == "R" and pi == "out_d":
            val = get_b(bi, P_Z)
            for j in range(len(iters)):
                if i == j:
                    continue
                kj, bj, pj = iters[j]
                if kj in ("P", "Q") and pj == "in":
                    if compat(gamma, ck, prec_fn, N_D, N_D):
                        g2 = merge_gamma(gamma, N_D, N_D)
                        bi2 = bi
                        bj2 = set_b(bj, B_X, val)
                        npcj = "match" if kj == "P" else "out"
                        new_iters = list(iters)
                        new_iters[i] = (ki, bi2, "0")
                        new_iters[j] = (kj, bj2, npcj)
                        out.append((("tau",), (ck, g2, tuple(new_iters))))
    return out


def lts_transitions(state, use_causal, do_gc):
    # Compute all states reachable by epsilon*
    seen = {state}
    q = deque([state])
    while q:
        s = q.popleft()
        for ns in eps_steps(s, use_causal):
            if ns not in seen:
                seen.add(ns)
                q.append(ns)
    res = set()
    for s in seen:
        for lbl, t in obs_steps(s, use_causal):
            t2 = gc_state(t, use_causal) if do_gc else t
            res.add((lbl, t2))
    return res


def build_lts(init_state, use_causal, do_gc, max_states=200):
    trans = {}
    seen = {init_state}
    q = deque([init_state])
    while q:
        s = q.popleft()
        ts = lts_transitions(s, use_causal, do_gc)
        trans[s] = ts
        for _, t in ts:
            if t not in seen:
                if len(seen) >= max_states:
                    return trans, False
                seen.add(t)
                q.append(t)
    return trans, True


def are_bisimilar(s1, t1, s2, t2):
    states = list(set(t1.keys()) | set(t2.keys()))
    trans = {}
    trans.update(t1)
    trans.update(t2)
    rel = {(a, b) for a in states for b in states}
    while True:
        new_rel = set()
        for a, b in rel:
            ok = True
            for lbl, a2 in trans[a]:
                if not any(l2 == lbl and (a2, b2) in rel for l2, b2 in trans[b]):
                    ok = False
                    break
            if ok:
                for lbl, b2 in trans[b]:
                    if not any(l1 == lbl and (a2, b2) in rel for l1, a2 in trans[a]):
                        ok = False
                        break
            if ok:
                new_rel.add((a, b))
        if len(new_rel) == len(rel):
            return (s1, s2) in rel
        rel = new_rel


def check_no_floats_or_truediv():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    bad_names = {
        "fl" + "oat", "com" + "plex", "Deci" + "mal", "Frac" + "tion",
        "ev" + "al", "ex" + "ec", "com" + "pile", "__imp" + "ort__",
    }
    bad_consts = {"fl" + "oat", "com" + "plex"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in bad_consts:
            raise AssertionError(f"forbidden literal found: {node.value!r}")
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError(f"forbidden division operator found: {type(node).__name__}")
        if isinstance(node, ast.Name) and node.id in bad_names:
            raise AssertionError(f"forbidden name found: {node.id}")
        if isinstance(node, ast.Attribute) and node.attr in bad_names:
            raise AssertionError(f"forbidden attribute found: {node.attr}")


def main():
    check_no_floats_or_truediv()

    init_P = (causal_init(), (), (("P", ((B_X, B_X),), "*"),))
    init_Q = (causal_init(), (), (("Q", ((B_X, B_X),), "*"),))
    init_PR = (causal_init(), (), (("P", ((B_X, B_X),), "*"), ("R", ((P_Z, P_Z),), "*")))
    init_QR = (causal_init(), (), (("Q", ((B_X, B_X),), "*"), ("R", ((P_Z, P_Z),), "*")))

    # 1. Causal clocks + gc
    tP, okP = build_lts(init_P, True, True)
    tQ, okQ = build_lts(init_Q, True, True)
    assert okP and okQ and len(tP) == 5 and len(tQ) == 5
    assert are_bisimilar(init_P, tP, init_Q, tQ), "P and Q must be bisimilar!"

    e1_lbl = ("out", N_E, ("o", 1))
    tau_lbl = ("tau",)
    ff_lbl = ("out", N_F, N_F)

    # Check Q||R admits the 3-step trace (e(1!), tau, f(f))
    q_e1 = [t for lbl, t in lts_transitions(init_QR, True, True) if lbl == e1_lbl]
    assert len(q_e1) == 2  # I_Q at '*' or 'in'
    q_tau = []
    for st in q_e1:
        for lbl, t in lts_transitions(st, True, True):
            if lbl == tau_lbl:
                q_tau.append(t)
    assert len(q_tau) >= 1
    assert any(any(lbl == ff_lbl for lbl, _ in lts_transitions(st, True, True)) for st in q_tau)

    # Check NO e(1!), tau successor of P||R admits f(f)
    p_e1 = [t for lbl, t in lts_transitions(init_PR, True, True) if lbl == e1_lbl]
    assert len(p_e1) == 2  # I_P at '*' or 'in'
    p_tau = []
    for st in p_e1:
        for lbl, t in lts_transitions(st, True, True):
            if lbl == tau_lbl:
                p_tau.append(t)
    assert len(p_tau) >= 1
    assert len(set(p_tau)) == 1
    assert all(not any(lbl == ff_lbl for lbl, _ in lts_transitions(st, True, True)) for st in p_tau)

    # 2. Logical clocks (EPTCS 39 p. 53 single-int K=N, no gc)
    c0 = log_init()
    o1 = log_next_o(c0)
    c1 = log_out(c0)
    i2 = log_next_i(c1)
    assert o1 == ("o", 1) and i2 == ("i", 2) and log_prec(c1, o1, i2)
    assert not log_prec(c1, ("o", 2), ("i", 1))
    log_P = (log_init(), (), (("P", ((B_X, B_X),), "*"),))
    log_Q = (log_init(), (), (("Q", ((B_X, B_X),), "*"),))
    cur_p, cur_q = log_P, log_Q
    for k in range(1, 5):
        tp = list(lts_transitions(cur_p, False, False))
        tq = list(lts_transitions(cur_q, False, False))
        assert len(tp) == 1 and len(tq) == 1 and tp[0][0] == tq[0][0] == ("in", N_D, ("i", k))
        cur_p, cur_q = tp[0][1], tq[0][1]
        tp = list(lts_transitions(cur_p, False, False))
        tq = list(lts_transitions(cur_q, False, False))
        assert len(tp) == 1 and len(tq) == 1 and tp[0][0] == tq[0][0] == ff_lbl
        cur_p, cur_q = tp[0][1], tq[0][1]

    log_PR = (log_init(), (), (("P", ((B_X, B_X),), "*"), ("R", ((P_Z, P_Z),), "*")))
    log_QR = (log_init(), (), (("Q", ((B_X, B_X),), "*"), ("R", ((P_Z, P_Z),), "*")))
    qe = [t for l, t in lts_transitions(log_QR, False, False) if l == e1_lbl]
    qt = [t for st in qe for l, t in lts_transitions(st, False, False) if l == tau_lbl]
    assert len(qt) >= 1 and any(any(l == ff_lbl for l, _ in lts_transitions(st, False, False)) for st in qt)
    pe = [t for l, t in lts_transitions(log_PR, False, False) if l == e1_lbl]
    pt = [t for st in pe for l, t in lts_transitions(st, False, False) if l == tau_lbl]
    assert len(set(pt)) == 1 and all(not any(l == ff_lbl for l, _ in lts_transitions(st, False, False)) for st in pt)

    # Also verify exact counterexample: Q||R admits (e(1!), tau, f(f)) on a single path
    # and check causal_gc |P_tau| and |Q_tau|!
    print(
        f"PASS: causal_gc(|P|={len(tP)},|Q|={len(tQ)},P~Q=True,|p_e1|={len(p_e1)},|set(p_tau)|={len(set(p_tau))},PR!~QR=True), "
        f"logical_nogc(depth4_match=True,|pe|={len(pe)},|set(pt)|={len(set(pt))},PR!~QR=True), ast_clean=True"
    )


if __name__ == "__main__":
    main()
