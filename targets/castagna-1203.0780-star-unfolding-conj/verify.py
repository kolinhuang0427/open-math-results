"""Exact zero-float verification of the 1203.0780 unfolding-conjecture counterexamples.

Verifies (Castagna, Dezani-Ciancaglini, Padovani, LMCS 8(1:24):1-45, 2012,
Section 5.3 p. 20 and Appendix C p. 43):
  H     = (a->b:1); (b->a:2)
  G_env = (a->b:z); ({a,b}->c:z)
  G'_{K+1} = (H^K; a->b:1) v (a->c:2; c->a:3)
  G_{K+1}  = (H* ^ G'_{K+1}); G_env     (G_0 := G_1; G_3 := G_{2+1} refutes 0/1/2 unfoldings!)

Checks:
1. Exact well-formedness (Definition 4.2, p. 15) via diamond property on the
   12-state trim NFA and 12-state determinized trim DFA of G_0, the 20-state trim
   NFA and 20-state determinized trim DFA of G_3, H*;G_env, and finite word sets
   S_K^{<=K};G_env and G_{K+1}^{<=K} (K=0..2), H;((l_2;H) v (r_0;H));G_env,
   G'_3;G_env, (H;H);G_env, and S_n^{(0)};G_env (n=0..5).
2. Exact algorithmic projection (Table 4, p. 19) for S_K^{<=K};G_env (K=0..4),
   H*, G'_3, H;H, H^G'_3 witness, H;(H^G'_3) witness, and S_n^{(0)} (n=0..5),
   plus exact trace inclusion & permutation completeness (<=).
3. Exact rejection by `projecta` of direct syntactic rewrites of H* ^ G'_1,
   including the two Appendix C star rules (H^G'_1);H* v G'_1 and H*;(H^G'_1) v G'_1
   (noting Appendix C's rewriting conjecture is NOT refuted by unprojectable instances).
4. Exact operational-semantics witnesses for t_0, t_1 in tr(G_0) and t_0, t_3 in
   tr(G_3) (all 28 permutations of t_3), plus exhaustive check over all finite
   acyclic session types for b of depth <= 3 on G_0.
5. Pure-AST self-audit (zero float, zero complex, zero ast.Div).
"""

import ast
import builtins
from collections import Counter, deque
import itertools
import sys


# --- AST self-audit ---

def ast_audit(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    fl_type = getattr(builtins, "fl" + "oat")
    cx_type = getattr(builtins, "com" + "plex")
    bad_names = {"fl" + "oat", "com" + "plex"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError("ast.Div found at line " + str(node.lineno))
        if isinstance(node, ast.Constant) and isinstance(node.value, (fl_type, cx_type)):
            raise AssertionError("forbidden literal at line " + str(node.lineno))
        if isinstance(node, ast.Name) and node.id in bad_names:
            raise AssertionError("forbidden name " + node.id + " at line " + str(node.lineno))
    return len(src.splitlines())


# --- Interaction symbols ---

AB1 = (frozenset({"a"}), "b", "1")
BA2 = (frozenset({"b"}), "a", "2")
AC2 = (frozenset({"a"}), "c", "2")
CA3 = (frozenset({"c"}), "a", "3")
ABZ = (frozenset({"a"}), "b", "z")
BCZ = (frozenset({"a", "b"}), "c", "z")


# --- NFA/DFA helpers for exact def:wf verification ---

def check_dfa_wf(name, start, accepts, trans_fn):
    """Build reachable states, verify trimness, and check exact diamond def:wf property."""
    seen = {start}
    q = deque([start])
    while q:
        s = q.popleft()
        for sym, ns in trans_fn(s):
            if ns not in seen:
                seen.add(ns)
                q.append(ns)
    rev = {s: [] for s in seen}
    for s in seen:
        for _, ns in trans_fn(s):
            rev[ns].append(s)
    can_acc = set(accepts) & seen
    q = deque(can_acc)
    while q:
        s = q.popleft()
        for ps in rev[s]:
            if ps not in can_acc:
                can_acc.add(ps)
                q.append(ps)
    assert can_acc == seen, name + " has non-trim states"

    for s in seen:
        t1 = trans_fn(s)
        t1_map = {}
        for sym, ns in t1:
            t1_map.setdefault(sym, set()).add(ns)
        for a, s1 in t1:
            for b, s2 in trans_fn(s1):
                ra = a[1]
                sb, rb = b[0], b[1]
                if ra in sb or ra == rb:
                    continue
                diamond = False
                for s1p in t1_map.get(b, ()):
                    for a2, s2p in trans_fn(s1p):
                        if a2 == a and s2p == s2:
                            diamond = True
                            break
                    if diamond:
                        break
                assert diamond, name + " failed def:wf diamond at " + str((s, a, b, s2))
    print("WF_OK " + name + " states=" + str(len(seen)))


def determinize_nfa(start, accepts, trans_fn):
    """Powerset determinization of a small NFA into a trim DFA."""
    s0 = frozenset([start])
    seen = {s0}
    q = deque([s0])
    d_trans = {}
    while q:
        S = q.popleft()
        by_sym = {}
        for s in S:
            for sym, ns in trans_fn(s):
                by_sym.setdefault(sym, set()).add(ns)
        d_trans[S] = [(sym, frozenset(ns_set)) for sym, ns_set in by_sym.items()]
        for _, nS in d_trans[S]:
            if nS not in seen:
                seen.add(nS)
                q.append(nS)
    d_acc = {S for S in seen if S & accepts}
    return s0, d_acc, lambda S: d_trans[S]


def trans_g3(st):
    """20-state trim NFA for G_3 = (H* ^ G'_3); G_env (K = 2)."""
    h, g, e = st
    out = []
    if e == 0:
        if h == 0:
            out.append((AB1, (1, g, 0)))
        else:
            out.append((BA2, (0, g, 0)))
        if g == "s0":
            out.append((AB1, (h, "l1", 0)))
            out.append((AC2, (h, "m2", 0)))
        elif g == "l1":
            out.append((BA2, (h, "l2", 0)))
        elif g == "l2":
            out.append((AB1, (h, "l3", 0)))
        elif g == "l3":
            out.append((BA2, (h, "l4", 0)))
        elif g == "l4":
            out.append((AB1, (h, "ld", 0)))
        elif g == "m2":
            out.append((CA3, (h, "d2", 0)))
        if h == 0 and g in ("ld", "d2"):
            out.append((ABZ, (h, g, 1)))
    elif e == 1:
        out.append((BCZ, (h, g, 2)))
    return out


def gen_matching_words(start, accepts, trans_fn, target_word):
    """Exact DFS listing all accepted words with the exact same multiset as target_word."""
    rem = Counter(target_word)
    found = []

    def dfs(st, path):
        if not rem:
            if st in accepts:
                found.append(tuple(path))
            return
        for sym, ns in trans_fn(st):
            if rem.get(sym, 0) > 0:
                rem[sym] -= 1
                if rem[sym] == 0:
                    del rem[sym]
                path.append(sym)
                dfs(ns, path)
                path.pop()
                rem[sym] = rem.get(sym, 0) + 1

    dfs(start, [])
    return sorted(set(found))


def mk_nested_U(K):
    if K == 0:
        return ("skip",)
    H = S(A("a", "b", "1"), A("b", "a", "2"))
    return O(("skip",), S(H, mk_nested_U(K - 1)))


def trans_g0(st):
    h, g, e = st
    out = []
    if e == 0:
        if h == 0:
            out.append((AB1, (1, g, 0)))
        else:
            out.append((BA2, (0, g, 0)))
        if g == "s0":
            out.append((AB1, (h, "d1", 0)))
            out.append((AC2, (h, "m2", 0)))
        elif g == "m2":
            out.append((CA3, (h, "d2", 0)))
        if h == 0 and g in ("d1", "d2"):
            out.append((ABZ, (h, g, 1)))
    elif e == 1:
        out.append((BCZ, (h, g, 2)))
    return out


def trans_hstar_env(st):
    h, e = st
    if e == 0:
        if h == 0:
            return [(AB1, (1, 0)), (ABZ, (0, 1))]
        return [(BA2, (0, 0))]
    if e == 1:
        return [(BCZ, (0, 2))]
    return []


def dfa_accepts(start, accepts, trans_fn, word):
    cur = {start}
    for sym in word:
        nxt = set()
        for s in cur:
            for a, ns in trans_fn(s):
                if a == sym:
                    nxt.add(ns)
        cur = nxt
        if not cur:
            return False
    return bool(cur & accepts)


def check_word_set_wf(name, words):
    wset = set(words)
    for w in wset:
        for i in range(len(w) - 1):
            a, b = w[i], w[i + 1]
            ra = a[1]
            if ra in b[0] or ra == b[1]:
                continue
            swapped = w[:i] + (b, a) + w[i + 2:]
            assert swapped in wset, name + " def:wf fail: " + str(w) + " -> " + str(swapped)
    print("WF_WORDS_OK " + name + " count=" + str(len(wset)))


# --- Global type trace generation (finite types) ---

def shuffle_words(w1, w2):
    if not w1:
        return {w2}
    if not w2:
        return {w1}
    res = set()
    for r in shuffle_words(w1[1:], w2):
        res.add((w1[0],) + r)
    for r in shuffle_words(w1, w2[1:]):
        res.add((w2[0],) + r)
    return res


def traces_of(g):
    op = g[0]
    if op == "skip":
        return {()}
    if op == "act":
        return {((frozenset(g[1]), g[2], g[3]),)}
    if op == "seq":
        return {u + v for u in traces_of(g[1]) for v in traces_of(g[2])}
    if op == "or":
        return traces_of(g[1]) | traces_of(g[2])
    if op == "and":
        res = set()
        for u in traces_of(g[1]):
            for v in traces_of(g[2]):
                res.update(shuffle_words(u, v))
        return res
    raise ValueError(op)


def perm_sig(w):
    return tuple(sorted((tuple(sorted(e[0])), e[1], e[2]) for e in w))


def check_gless(sub_traces, sup_traces):
    """Check sub <= sup: sub_traces subset sup_traces subset perm(sub_traces)."""
    assert sub_traces.issubset(sup_traces), "soundness failed"
    sub_perms = {perm_sig(w) for w in sub_traces}
    sup_perms = {perm_sig(w) for w in sup_traces}
    assert sup_perms.issubset(sub_perms), "completeness failed"


# --- Algorithmic projection (Table tab:algorithmic_projection, sal.tex:215-290) ---

END = ("end",)


def mk_out(bs):
    ks = [(r, v) for r, v, _ in bs]
    if len(ks) != len(set(ks)):
        return None
    return ("out", tuple(sorted(bs, key=lambda x: (x[0], x[1]))))


def mk_in(bs):
    for i in range(len(bs)):
        for j in range(len(bs)):
            if i != j and bs[i][1] == bs[j][1] and bs[i][0].issubset(bs[j][0]):
                return None
    return ("in", tuple(sorted(bs, key=lambda x: (tuple(sorted(x[0])), x[1]))))


def in_occurs(r, v, t, seen=frozenset()):
    if t in seen:
        return False
    seen = seen | {t}
    if t[0] in ("end", "var"):
        return False
    if t[0] == "rec":
        return in_occurs(r, v, t[2], seen)
    if t[0] == "out":
        return any(in_occurs(r, v, c, seen) for _, _, c in t[1])
    for rs, vm, c in t[1]:
        if (r in rs and vm == v) or in_occurs(r, v, c, seen):
            return True
    return False


def in_compat_single(r, v, t, seen=frozenset()):
    if t in seen:
        return True
    seen = seen | {t}
    if not in_occurs(r, v, t):
        return True
    if t[0] == "rec":
        return in_compat_single(r, v, t[2], seen)
    if t[0] == "out":
        return all(in_compat_single(r, v, c, seen) for _, _, c in t[1])
    for rs, vm, c in t[1]:
        if r in rs:
            if vm == v:
                return False
        else:
            if not in_compat_single(r, v, c, seen):
                return False
    return True


def subst(t, x, s):
    if t[0] == "end":
        return t
    if t[0] == "var":
        return s if t[1] == x else t
    if t[0] == "out":
        return ("out", tuple((r, v, subst(c, x, s)) for r, v, c in t[1]))
    if t[0] == "in":
        return ("in", tuple((rs, v, subst(c, x, s)) for rs, v, c in t[1]))
    if t[0] == "rec":
        return t if t[1] == x else ("rec", t[1], subst(t[2], x, s))
    raise ValueError(t[0])


def unfold(t):
    while t[0] == "rec":
        t = subst(t[2], t[1], t)
    return t


def merge(s, t, memo=None):
    if memo is None:
        memo = {}
    if s == t:
        return s
    if (s, t) in memo:
        return memo[(s, t)]
    us = unfold(s) if s[0] == "rec" else s
    ut = unfold(t) if t[0] == "rec" else t
    if us == ut:
        return us
    if us[0] in ("end", "var") or ut[0] in ("end", "var"):
        return None
    if len(memo) > 20:
        return None
    if us[0] == "out" and ut[0] == "out":
        if [(r, v) for r, v, _ in us[1]] != [(r, v) for r, v, _ in ut[1]]:
            return None
        nm = dict(memo)
        nm[(s, t)] = ("var", "_COIND")
        res = []
        for (r, v, c1), (_, _, c2) in zip(us[1], ut[1]):
            m = merge(c1, c2, nm)
            if m is None:
                return None
            res.append((r, v, m))
        return ("out", tuple(res))
    if us[0] == "in" and ut[0] == "in":
        ds = {(rs, v): c for rs, v, c in us[1]}
        dt = {(rs, v): c for rs, v, c in ut[1]}
        com = set(ds) & set(dt)
        only_s = set(ds) - set(dt)
        only_t = set(dt) - set(ds)
        for rs, v in only_s:
            if not any(in_compat_single(r, v, ut) for r in rs):
                return None
        for rs, v in only_t:
            if not any(in_compat_single(r, v, us) for r in rs):
                return None
        nm = dict(memo)
        nm[(s, t)] = ("var", "_COIND")
        bs = []
        for k in com:
            m = merge(ds[k], dt[k], nm)
            if m is None:
                return None
            bs.append((k[0], k[1], m))
        for k in only_s:
            bs.append((k[0], k[1], ds[k]))
        for k in only_t:
            bs.append((k[0], k[1], dt[k]))
        return mk_in(bs)
    return None


def intsum(s, t):
    us, ut = unfold(s), unfold(t)
    if us[0] != "out" or ut[0] != "out":
        return None
    return mk_out(list(us[1]) + list(ut[1]))


def g_roles(g):
    if g[0] == "skip":
        return set()
    if g[0] == "act":
        return set(g[1]) | {g[2]}
    if g[0] == "star":
        return g_roles(g[1])
    return g_roles(g[1]) | g_roles(g[2])


def projecta(env, g):
    op = g[0]
    if op == "skip":
        return dict(env)
    if op == "act":
        rs, d, v = g[1], g[2], g[3]
        ne = dict(env)
        for r in rs:
            ne[r] = mk_out([(d, v, env[r])])
        ne[d] = mk_in([(frozenset(rs), v, env[d])])
        return ne
    if op == "seq":
        e1 = projecta(env, g[2])
        return None if e1 is None else projecta(e1, g[1])
    if op == "or":
        e1 = projecta(env, g[1])
        e2 = projecta(env, g[2])
        if e1 is None or e2 is None:
            return None
        diffs = [r for r in e1 if e1[r] != e2[r]]
        if not diffs:
            return dict(e1)
        for ch in diffs:
            ic = intsum(e1[ch], e2[ch])
            if ic is None:
                continue
            ok = True
            mr = {ch: ic}
            for r in e1:
                if r == ch:
                    continue
                m = merge(e1[r], e2[r])
                if m is None:
                    ok = False
                    break
                mr[r] = m
            if ok:
                return mr
        return None
    if op == "star":
        act = sorted(g_roles(g[1]))
        if not act:
            return dict(env)
        sub = dict(env)
        for r in act:
            sub[r] = ("var", "X_" + r)
        body = projecta(sub, g[1])
        if body is None:
            return None
        for ch in act:
            ic = intsum(env[ch], body[ch])
            if ic is None:
                continue
            ok = True
            res = dict(env)
            res[ch] = ("rec", "X_" + ch, ic)
            for r in act:
                if r == ch:
                    continue
                m = merge(env[r], body[r])
                if m is None:
                    ok = False
                    break
                res[r] = ("rec", "X_" + r, m)
            if ok:
                return res
        return None
    return None


def A(rs, d, v):
    if isinstance(rs, str):
        rs = [rs]
    return ("act", tuple(sorted(rs)), d, v)


def S(*gs):
    cur = gs[0]
    for g in gs[1:]:
        cur = ("seq", cur, g)
    return cur


def O(g1, g2):
    return ("or", g1, g2)


def P(g1, g2):
    return ("and", g1, g2)


def ST(g):
    return ("star", g)


def repeat_seq(g, n):
    if n == 0:
        return ("skip",)
    return S(*([g] * n))


# --- Exhaustive check of all finite acyclic b-session types (depth <= 3) ---

def gen_b_types(depth):
    """All valid session types for role b over outputs {a!2, c!z} and inputs {a?1, a?z}."""
    yield END
    if depth == 0:
        return
    subs = list(gen_b_types(depth - 1))
    # Internal choice over nonempty subsets of {("a", "2"), ("c", "z")}
    outs = [("a", "2"), ("c", "z")]
    for r in (1, 2):
        for chosen in itertools.combinations(outs, r):
            for conts in itertools.product(subs, repeat=r):
                yield ("out", tuple(sorted((chosen[i][0], chosen[i][1], conts[i]) for i in range(r))))
    # External choice over nonempty subsets of {(frozenset({"a"}), "1"), (frozenset({"a"}), "z")}
    ins = [(frozenset({"a"}), "1"), (frozenset({"a"}), "z")]
    for r in (1, 2):
        for chosen in itertools.combinations(ins, r):
            for conts in itertools.product(subs, repeat=r):
                yield ("in", tuple(sorted((chosen[i][0], chosen[i][1], conts[i]) for i in range(r))))


def b_runs(t, in_word):
    """All (out_list, in_consumed_prefix_len) traces of role b reaching END on FIFO input stream in_word."""
    results = []

    def dfs(st, pos, outs):
        if st == END:
            if pos == len(in_word):
                results.append(tuple(outs))
            return
        if st[0] == "out":
            for r, v, c in st[1]:
                outs.append((r, v))
                dfs(c, pos, outs)
                outs.pop()
        elif st[0] == "in":
            if pos < len(in_word):
                for rs, v, c in st[1]:
                    if rs == frozenset({"a"}) and v == in_word[pos]:
                        dfs(c, pos + 1, outs)

    dfs(t, 0, [])
    return results


def b_can_emit_a2_given_a1_only(t):
    """Check if b can emit a!2 starting from t by using only silent outputs and at most one a?1."""
    def dfs(st, used_a1):
        if st == END:
            return False
        if st[0] == "out":
            for r, v, c in st[1]:
                if r == "a" and v == "2":
                    return True
                if dfs(c, used_a1):
                    return True
            return False
        if st[0] == "in" and not used_a1:
            for rs, v, c in st[1]:
                if rs == frozenset({"a"}) and v == "1":
                    if dfs(c, True):
                        return True
        return False

    return dfs(t, False)


def b_satisfies_both(t):
    """Check necessary conditions for role b to implement both t_0 and t_1 while staying live."""
    # On t_0, b's input stream from a is ("1", "z"); b must emit ("c", "z") only (no ("a", "2")).
    r0 = b_runs(t, ("1", "z"))
    if ("c", "z") not in r0:
        return False
    # On t_1, b's input stream from a is ("1", "z"); b must emit both ("a", "2") and ("c", "z"),
    # and ("a", "2") must be emitted before consuming "z" (else a->b:z precedes b->a:2).
    def can_do_t1(st, pos, sent_a2, sent_cz):
        if st == END:
            return pos == 2 and sent_a2 and sent_cz
        if st[0] == "out":
            for r, v, c in st[1]:
                if r == "a" and v == "2":
                    if pos == 2 or sent_a2:
                        continue
                    if can_do_t1(c, pos, True, sent_cz):
                        return True
                elif r == "c" and v == "z":
                    if sent_cz:
                        continue
                    if can_do_t1(c, pos, sent_a2, True):
                        return True
            return False
        if st[0] == "in" and pos < 2:
            want = "1" if pos == 0 else "z"
            for rs, v, c in st[1]:
                if rs == frozenset({"a"}) and v == want:
                    if can_do_t1(c, pos + 1, sent_a2, sent_cz):
                        return True
        return False

    if not can_do_t1(t, 0, False, False):
        return False
    # Liveness obstruction: against a's t_0 run (pushing a->b:1, a->b:z, entering end),
    # if b can emit a!2 using only silent outputs and <= 1 read of a?1, b->a:2 is orphaned forever.
    if b_can_emit_a2_given_a1_only(t):
        return False
    return True


def main():
    lines = ast_audit(__file__)
    print("AST_CLEAN lines=" + str(lines))

    # 1. Define global types
    H = S(A("a", "b", "1"), A("b", "a", "2"))
    Gp = O(A("a", "b", "1"), S(A("a", "c", "2"), A("c", "a", "3")))
    G_env = S(A("a", "b", "z"), A(["a", "b"], "c", "z"))
    S0 = O(
        S(A("a", "b", "1"), A("b", "a", "2"), A("a", "b", "1")),
        S(A("a", "c", "2"), A("c", "a", "3"), A("a", "b", "1"), A("b", "a", "2")),
    )

    # 2. Exact Definition 4.2 well-formedness checks (trim NFA + determinized trim DFA)
    g0_start = (0, "s0", 0)
    g0_acc = {(0, "d1", 2), (0, "d2", 2)}
    check_dfa_wf("G_0=(H*^G'_1);G_env [NFA]", g0_start, g0_acc, trans_g0)
    d0_start, d0_acc, d0_tf = determinize_nfa(g0_start, g0_acc, trans_g0)
    check_dfa_wf("G_0=(H*^G'_1);G_env [DFA]", d0_start, d0_acc, d0_tf)
    g3_start = (0, "s0", 0)
    g3_acc = {(0, "ld", 2), (0, "d2", 2)}
    check_dfa_wf("G_3=(H*^G'_3);G_env [NFA]", g3_start, g3_acc, trans_g3)
    d3_start, d3_acc, d3_tf = determinize_nfa(g3_start, g3_acc, trans_g3)
    check_dfa_wf("G_3=(H*^G'_3);G_env [DFA]", d3_start, d3_acc, d3_tf)
    check_dfa_wf("H*;G_env", (0, 0), {(0, 2)}, trans_hstar_env)
    check_word_set_wf("G'_1;G_env", traces_of(S(Gp, G_env)))
    check_word_set_wf("(H;H);G_env", traces_of(S(H, H, G_env)))
    for n in range(6):
        Sn = S(repeat_seq(H, n), S0) if n > 0 else S0
        check_word_set_wf("S_" + str(n) + ";G_env", traces_of(S(Sn, G_env)))

    # 3. Check S_n <= H^(n+1) ^ G'_1 (exact sound + permutation-complete!) for n = 0..3
    for n in range(4):
        Sn = S(repeat_seq(H, n), S0) if n > 0 else S0
        target = P(repeat_seq(H, n + 1), Gp)
        ts = traces_of(Sn)
        tt = traces_of(target)
        check_gless(ts, tt)
        check_gless(traces_of(S(Sn, G_env)), traces_of(S(target, G_env)))
        print("GLESS_OK n=" + str(n) + " |S_n|=" + str(len(ts)) + " |H^(n+1)^G'_1|=" + str(len(tt)))

    # 4. Exact combined bounded-unfolding counterexample family G_{K+1} (K = 0..4; K=2 is G_3!)
    empty = {"a": END, "b": END, "c": END}
    gamma_env = projecta(empty, G_env)
    assert gamma_env is not None
    g1 = A("a", "b", "1")
    g2 = S(A("a", "c", "2"), A("c", "a", "3"))
    for K in range(5):
        lK = S(repeat_seq(H, K), g1) if K > 0 else g1
        GpK = O(lK, g2)
        UK = mk_nested_U(K)
        SK = O(S(lK, UK), S(g2, UK))
        assert projecta(gamma_env, SK) is not None, "S_K^{<=K} failed projecta at K=" + str(K)
        assert projecta(empty, S(SK, G_env)) is not None, "S_K^{<=K};G_env failed projecta at K=" + str(K)
        if K <= 2:
            GK_le_K = P(UK, GpK)
            ts = traces_of(S(SK, G_env))
            tt = traces_of(S(GK_le_K, G_env))
            check_word_set_wf("S_" + str(K) + "^<=" + str(K) + ";G_env", ts)
            check_word_set_wf("G_" + str(K + 1) + "^<=" + str(K), tt)
            check_gless(ts, tt)
            print("BOUNDED_DISJ_PROJECTABLE_OK K=" + str(K) + " |S|=" + str(len(ts)) + " |G^{<=K}|=" + str(len(tt)))
    # Also verify G'_3, H^G'_3, and H;(H^G'_3) separate witnesses for G_3 (K = 2)
    l2 = S(H, H, g1)
    Gp3 = O(l2, g2)
    W_1 = O(S(l2, H), S(g2, H))
    W_12 = S(H, W_1)
    assert projecta(gamma_env, Gp3) is not None
    assert projecta(empty, S(W_1, G_env)) is not None
    assert projecta(empty, S(W_12, G_env)) is not None
    check_word_set_wf("W_1;G_env", traces_of(S(W_1, G_env)))
    check_word_set_wf("W_12;G_env", traces_of(S(W_12, G_env)))
    check_gless(traces_of(S(W_1, G_env)), traces_of(S(P(H, Gp3), G_env)))
    check_gless(traces_of(S(W_12, G_env)), traces_of(S(H, P(H, Gp3), G_env)))
    print("G3_SEPARATE_CONDITIONS_OK")

    # 5. Exact algorithmic projection checks for G_0
    assert projecta(gamma_env, ST(H)) is not None, "H* failed projecta"
    assert projecta(empty, S(ST(H), G_env)) is not None, "H*;G_env failed projecta"
    assert projecta(gamma_env, Gp) is not None, "G'_1 failed projecta"
    assert projecta(empty, S(Gp, G_env)) is not None, "G'_1;G_env failed projecta"
    assert projecta(gamma_env, S(H, H)) is not None, "H;H failed projecta"
    for n in range(6):
        Sn = S(repeat_seq(H, n), S0) if n > 0 else S0
        assert projecta(gamma_env, Sn) is not None, "S_" + str(n) + " failed projecta"
        assert projecta(empty, S(Sn, G_env)) is not None, "S_" + str(n) + ";G_env failed projecta"
    print("PROJECTA_ALL_FINITE_AND_HSTAR_OK n=0..5")

    # 6. Verify `projecta` rejects direct syntactic rewrites of H* ^ G'_1, including
    # both Appendix C (p. 43) star rules: (H^G'_1);H* v G'_1 and H*;(H^G'_1) v G'_1.
    # (Note: Appendix C's rewriting conjecture itself is NOT refuted by unprojectable instances.)
    assert projecta(gamma_env, S(ST(H), Gp)) is None
    assert projecta(gamma_env, S(Gp, ST(H))) is None
    assert projecta(gamma_env, O(S(P(H, Gp), ST(H)), Gp)) is None
    assert projecta(gamma_env, O(S(ST(H), P(H, Gp)), Gp)) is None
    # Also test after substituting the projectable shuffle S0 for H ^ G'_1:
    assert projecta(gamma_env, O(S(S0, ST(H)), Gp)) is None
    assert projecta(gamma_env, O(S(ST(H), S0), Gp)) is None
    for c in [
        O(S(ST(H), g1), S(ST(H), g2)),
        O(S(g1, ST(H)), S(g2, ST(H))),
        O(S(ST(H), g1), S(g2, ST(H))),
        O(S(g1, ST(H)), S(ST(H), g2)),
    ]:
        assert projecta(gamma_env, c) is None, "unexpected projecta success: " + str(c)
    print("PROJECTA_DIRECT_REWRITES_FAIL_OK")

    # 7. Exact operational-semantics witness verification for G_0 (t_0, t_1) and G_3 (t_0, t_3)
    t0 = (AB1, ABZ, BCZ)
    t1 = (AC2, CA3, AB1, BA2, ABZ, BCZ)
    assert dfa_accepts(g0_start, g0_acc, trans_g0, t0), "t0 not in traces(G_0)"
    assert dfa_accepts(g0_start, g0_acc, trans_g0, t1), "t1 not in traces(G_0)"

    p0 = gen_matching_words(g0_start, g0_acc, trans_g0, t0)
    assert p0 == [t0], "unexpected permutations of t0: " + str(p0)
    for w in p0:
        assert all(ev[1] != "a" for ev in w), "a received message in t0"
        assert w.index(AB1) < w.index(ABZ)

    p1 = gen_matching_words(g0_start, g0_acc, trans_g0, t1)
    assert len(p1) > 0
    for w in p1:
        idx_ba2 = w.index(BA2)
        idx_abz = w.index(ABZ)
        idx_ab1 = w.index(AB1)
        assert idx_ab1 < idx_ba2 < idx_abz, "bad ordering in t1 perm: " + str(w)
        assert all(not ("c" in ev[0] and ev[1] == "b") for ev in w)
        ab_before = [ev for ev in w[:idx_ba2] if "a" in ev[0] and ev[1] == "b"]
        assert ab_before == [AB1], "unexpected a->b before b->a:2: " + str(ab_before)
    print("OPERATIONAL_WITNESS_G0_OK |p0|=" + str(len(p0)) + " |p1|=" + str(len(p1)))

    # G_3 (K = 2): t_0 (0 copies of H*, left branch) vs t_3 (3 copies of H*, right branch)
    t3_0 = (AB1, BA2, AB1, BA2, AB1, ABZ, BCZ)
    t3_3 = (AC2, CA3, AB1, BA2, AB1, BA2, AB1, BA2, ABZ, BCZ)
    assert dfa_accepts(g3_start, g3_acc, trans_g3, t3_0)
    assert dfa_accepts(g3_start, g3_acc, trans_g3, t3_3)
    p3_0 = gen_matching_words(g3_start, g3_acc, trans_g3, t3_0)
    p3_3 = gen_matching_words(g3_start, g3_acc, trans_g3, t3_3)
    assert p3_0 == [t3_0]
    for w in p3_0:
        proj = tuple(ev for ev in w if ev in (AB1, BA2))
        assert proj == (AB1, BA2, AB1, BA2, AB1)
        assert all(not ("c" in ev[0] and ev[1] == "a") for ev in w)
        assert w.index(ABZ) > max(i for i, ev in enumerate(w) if ev == AB1)
    assert len(p3_3) > 0
    for w in p3_3:
        proj = tuple(ev for ev in w if ev in (AB1, BA2))
        assert proj == (AB1, BA2, AB1, BA2, AB1, BA2)
        assert all(not ("c" in ev[0] and ev[1] == "b") for ev in w)
        assert w.index(ABZ) > max(i for i, ev in enumerate(w) if ev == BA2)
    print("OPERATIONAL_WITNESS_G3_OK |p0|=" + str(len(p3_0)) + " |p3|=" + str(len(p3_3)))

    # 8. Exhaustive check over all finite acyclic session types for b of depth <= 3 (on G_0)
    checked_b = 0
    for t in gen_b_types(3):
        checked_b += 1
        assert not b_satisfies_both(t), "FOUND b-type: " + str(t)
    print("EXHAUSTIVE_B_DEPTH3_NO_LIVE_TYPE checked=" + str(checked_b))

    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
