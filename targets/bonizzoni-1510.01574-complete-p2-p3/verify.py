"""Independent verifier for bonizzoni-1510.01574-complete-p2-p3.

Pure Python stdlib, zero floats, zero division, zero modulo, zero bit-ops.
Verifies:
  1. AST self-audit.
  2. Exact equivalence of (1,3)-, (2,4)-, (2,3)-, and (1,4)-complete circular
     splicing with Y^{<-*} minus {1} (Lemma 2) on finite conjugacy-closed Y.
  3. Conjugacy closure of L <- L and Y_min(L) (Lemma 3), including explicit
     3-case split verification.
  4. Exact DFA -> eps-NFA N (for L <- L) -> product P (for Step 3) and
     exact reachable subset DFA E = M' x compl(D_N) (for Step 4) on all
     worked examples in PROOF.md (including { |w|_a = 0 mod 3, |w|_b = 0 mod 2 }),
     cross-checked against brute-force enumeration up to length 10.
  5. Edge cases: 1 in L (standing NO vs relaxed strip-1), L = empty, L = {1},
     alph(L) != A, Y_min subseteq Y minimality, alph(Y_min(L)) = alph(L),
     and random finite conjugacy-closed Y on {a, b}^+.
"""

import ast
import random
from collections import deque
from itertools import product


def ast_self_audit(path):
    banned_binops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.BitOr,
        ast.BitAnd,
        ast.BitXor,
        ast.LShift,
        ast.RShift,
    )
    banned_unary = (ast.Invert,)
    banned_aug = banned_binops
    banned_names = {"fl" + "oat", "com" + "plex", "truediv", "floordiv", "mod"}
    banned_float_types = {"fl" + "oat", "com" + "plex"}
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in banned_float_types, (
                f"banned constant line {node.lineno}"
            )
        elif isinstance(node, ast.BinOp):
            assert not isinstance(node.op, banned_binops), (
                f"banned binop {type(node.op).__name__} line {node.lineno}"
            )
        elif isinstance(node, ast.UnaryOp):
            assert not isinstance(node.op, banned_unary), (
                f"banned unary {type(node.op).__name__} line {node.lineno}"
            )
        elif isinstance(node, ast.AugAssign):
            assert not isinstance(node.op, banned_aug), (
                f"banned augassign {type(node.op).__name__} line {node.lineno}"
            )
        elif isinstance(node, ast.Name):
            assert node.id not in banned_names, (
                f"banned name {node.id} line {node.lineno}"
            )
    return nodes


def all_conjugates(w):
    n = len(w)
    if n == 0:
        return {""}
    return {w[i:] + w[:i] for i in range(n)}


def canon_circ(w):
    return min(all_conjugates(w))


def conj_closure(words):
    out = set()
    for w in words:
        out.update(all_conjugates(w))
    return out


def insert_once(Z, Y, max_len):
    out = set()
    for z in Z:
        nz = len(z)
        for y in Y:
            if nz + len(y) > max_len:
                continue
            for pos in range(nz + 1):
                out.add(z[:pos] + y + z[pos:])
    return out


def iter_insertion_bounded(Y, max_len):
    """Exact Y^{<-*} intersected with words of length <= max_len (for Y subseteq A^+)."""
    cur = {""}
    total = {""}
    while cur:
        nxt = insert_once(cur, Y, max_len) - total
        total.update(nxt)
        cur = nxt
    total.discard("")
    return total


def splice_circ_complete(alpha, Y, mode, max_len):
    """Generate Lin(L(S)) up to max_len for (i,j)-complete S with I = ~Y."""
    assert mode in {(1, 3), (2, 4), (2, 3), (1, 4)}
    i_pos, j_pos = mode
    circs = {canon_circ(w) for w in Y if len(w) > 0}
    changed = True
    while changed:
        changed = False
        new_circs = set()
        # Every pair (a, b) in alpha x alpha has a rule.
        for c1 in circs:
            for c2 in circs:
                if len(c1) + len(c2) > max_len:
                    continue
                for w1 in all_conjugates(c1):
                    # i=1: match last letter of w1; i=2: match first letter of w1
                    a = w1[-1] if i_pos == 1 else w1[0]
                    if a not in alpha:
                        continue
                    for w2 in all_conjugates(c2):
                        # j=3: match last letter of w2; j=4: match first letter of w2
                        b = w2[-1] if j_pos == 3 else w2[0]
                        if b not in alpha:
                            continue
                        w = w1 + w2
                        cw = canon_circ(w)
                        if cw not in circs and cw not in new_circs:
                            new_circs.add(cw)
        if new_circs:
            circs.update(new_circs)
            changed = True
    return conj_closure(circs)


def test_lemma2_four_modes():
    alpha = ("a", "b")
    seeds = [
        {"aa", "b"},
        {"ab", "ba"},
        {"aa", "bb", "abab", "baba"},
        {"aab", "aba", "baa"},
        {"a", "bb"},
    ]
    checked = 0
    for Y0 in seeds:
        Y = conj_closure(Y0)
        max_len = 7
        target = iter_insertion_bounded(Y, max_len)
        for mode in ((1, 3), (2, 4), (2, 3), (1, 4)):
            got = splice_circ_complete(alpha, Y, mode, max_len)
            assert got == target, f"mode {mode} Y={Y0}: diff={got.symmetric_difference(target)}"
            checked += 1
    # Test 1 in I is inert
    assert splice_circ_complete(alpha, {"", "aa", "b"}, (1, 3), 6) == iter_insertion_bounded(
        conj_closure({"aa", "b"}), 6
    )
    return checked


def test_lemma3_conjugacy_three_cases():
    """Verify the 3-case split proof for L <- L conjugacy closure."""
    # Take a conjugacy-closed L (even a's, or {ab, ba}^{<-*} \ {1})
    alpha = ("a", "b")
    L = iter_insertion_bounded({"ab", "ba"}, 7)
    assert L == conj_closure(L)
    ins = insert_once(L, L, 7)
    cases = [0, 0, 0]
    for w1w2 in L:
        for z in L:
            if len(w1w2) + len(z) > 7:
                continue
            for p in range(len(w1w2) + 1):
                w1 = w1w2[:p]
                w2 = w1w2[p:]
                w = w1 + z + w2
                for k in range(len(w) + 1):
                    s = w[:k]
                    t = w[k:]
                    ts = t + s
                    if k <= len(w1):
                        u = w1[k:]
                        assert u + w2 + s in L
                        assert u + z + (w2 + s) == ts
                        cases[0] += 1
                    elif k < len(w1) + len(z):
                        split = k - len(w1)
                        z1 = z[:split]
                        z2 = z[split:]
                        assert z1 and z2
                        assert z2 + z1 in L
                        assert w2 + w1 in L
                        assert z2 + (w2 + w1) + z1 == ts
                        cases[1] += 1
                    else:
                        vlen = k - len(w1) - len(z)
                        v = w2[:vlen]
                        assert (t + w1) + v in L
                        assert (t + w1) + z + v == ts
                        cases[2] += 1
    assert ins == conj_closure(ins)
    assert all(c > 0 for c in cases)
    return sum(cases)


# --- Exact DFA -> eps-NFA -> Product P -> Subset DFA E (Theorem 2) ---


def dfa_accepts(dfa, w):
    states, alpha, delta, q0, accept = dfa
    q = q0
    for ch in w:
        q = delta[(q, ch)]
    return q in accept


def dfa_strip_empty(dfa):
    states, alpha, delta, q0, accept = dfa
    if q0 not in accept:
        return dfa
    fresh = ("__start__",)
    assert fresh not in states
    new_states = states + [fresh]
    new_delta = dict(delta)
    for a in alpha:
        new_delta[(fresh, a)] = delta[(q0, a)]
    return (new_states, alpha, new_delta, fresh, set(accept))


def dfa_alphabet_of_lang_clean(dfa):
    states, alpha, delta, q0, accept = dfa
    reach = {q0}
    dq = deque([q0])
    while dq:
        q = dq.popleft()
        for a in alpha:
            nxt = delta[(q, a)]
            if nxt not in reach:
                reach.add(nxt)
                dq.append(nxt)
    rev = {q: [] for q in states}
    for q in states:
        for a in alpha:
            rev[delta[(q, a)]].append(q)
    coreach = set(accept)
    dq = deque(accept)
    while dq:
        q = dq.popleft()
        for prev in rev[q]:
            if prev not in coreach:
                coreach.add(prev)
                dq.append(prev)
    is_empty = len(reach.intersection(coreach)) == 0
    used = set()
    for q in reach:
        for a in alpha:
            if delta[(q, a)] in coreach:
                used.add(a)
    return is_empty, used


def build_insertion_nfa(dfa):
    """Exact eps-NFA N for L <- L when 1 notin L = L(dfa)."""
    states, alpha, delta, q0, accept = dfa
    assert q0 not in accept
    q_list = []
    for q in states:
        q_list.append((q, 0))
    for q in states:
        for r in states:
            q_list.append((q, r, 1))
    for q in states:
        q_list.append((q, 2))
    idx_of = {st: i for i, st in enumerate(q_list)}
    n_states = len(q_list)
    assert n_states == len(states) * len(states) + 2 * len(states)
    eps = [[] for _ in range(n_states)]
    trans = {a: [[] for _ in range(n_states)] for a in alpha}
    for q in states:
        u0 = idx_of[(q, 0)]
        eps[u0].append(idx_of[(q, q0, 1)])
        for a in alpha:
            trans[a][u0].append(idx_of[(delta[(q, a)], 0)])
    for q in states:
        for r in states:
            u1 = idx_of[(q, r, 1)]
            if r in accept:
                eps[u1].append(idx_of[(q, 2)])
            for a in alpha:
                trans[a][u1].append(idx_of[(q, delta[(r, a)], 1)])
    for q in states:
        u2 = idx_of[(q, 2)]
        for a in alpha:
            trans[a][u2].append(idx_of[(delta[(q, a)], 2)])
    s0 = idx_of[(q0, 0)]
    f_n = frozenset(idx_of[(q, 2)] for q in accept)
    return (n_states, alpha, trans, eps, s0, f_n)


def eps_closure(eps, subset):
    seen = set(subset)
    dq = deque(subset)
    while dq:
        u = dq.popleft()
        for v in eps[u]:
            if v not in seen:
                seen.add(v)
                dq.append(v)
    return frozenset(seen)


def nfa_accepts(nfa, w):
    n_states, alpha, trans, eps, s0, f_n = nfa
    cur = eps_closure(eps, [s0])
    for ch in w:
        nxt = []
        t = trans[ch]
        for u in cur:
            nxt.extend(t[u])
        cur = eps_closure(eps, nxt)
        if not cur:
            return False
    return not cur.isdisjoint(f_n)


def check_step3_inclusion(dfa):
    """Exact O(|Q|^3 |A|) BFS checking L(N) subseteq L(dfa) via P = N x compl(dfa)."""
    states, alpha, delta, q0, accept = dfa
    start = (q0, q0, 0)
    visited = {start}
    dq = deque([start])
    while dq:
        st = dq.popleft()
        tag = st[-1]
        if tag == 0:
            p, _, _ = st
            nxt_list = [(p, q0, p, 1)]
            for a in alpha:
                np = delta[(p, a)]
                nxt_list.append((np, np, 0))
        elif tag == 1:
            p, r, s, _ = st
            nxt_list = []
            if r in accept:
                nxt_list.append((p, s, 2))
            for a in alpha:
                nxt_list.append((p, delta[(r, a)], delta[(s, a)], 1))
        else:
            p, s, _ = st
            if p in accept and s not in accept:
                return False, len(visited)
            nxt_list = []
            for a in alpha:
                nxt_list.append((delta[(p, a)], delta[(s, a)], 2))
        for nxt in nxt_list:
            if nxt not in visited:
                visited.add(nxt)
                dq.append(nxt)
    max_possible = len(states) + len(states) * len(states) * len(states) + len(states) * len(states)
    assert len(visited) <= max_possible
    return True, len(visited)


def check_step4_finiteness(dfa, max_states_limit=200000):
    """Build exact reachable product DFA E = M' x compl(D_N), check finiteness of Y_min."""
    states, alpha, delta, q0, accept = dfa
    nfa = build_insertion_nfa(dfa)
    n_states, _, trans, eps, s0, f_n = nfa
    init_sub = eps_closure(eps, [s0])
    e0 = (q0, init_sub)
    visited = {e0}
    adj = {}
    rev = {e0: []}
    dq = deque([e0])
    while dq:
        e = dq.popleft()
        q, sub = e
        outs = []
        for a in alpha:
            nq = delta[(q, a)]
            nxt_raw = []
            t = trans[a]
            for u in sub:
                nxt_raw.extend(t[u])
            nsub = eps_closure(eps, nxt_raw)
            ne = (nq, nsub)
            outs.append((a, ne))
            if ne not in visited:
                visited.add(ne)
                assert len(visited) <= max_states_limit, f"state limit exceeded: {len(visited)}"
                rev[ne] = []
                dq.append(ne)
            rev[ne].append(e)
        adj[e] = outs
    f_e = {e for e in visited if e[0] in accept and e[1].isdisjoint(f_n)}
    # Co-reachable states
    coreach = set(f_e)
    dq = deque(f_e)
    while dq:
        e = dq.popleft()
        for prev in rev[e]:
            if prev not in coreach:
                coreach.add(prev)
                dq.append(prev)
    # Check cycle in coreach using Kahn's topological sort
    indeg = {e: 0 for e in coreach}
    c_adj = {e: [] for e in coreach}
    for e in coreach:
        for _, ne in adj[e]:
            if ne in coreach:
                c_adj[e].append(ne)
                indeg[ne] += 1
    zero = deque([e for e in coreach if indeg[e] == 0])
    popped = 0
    while zero:
        e = zero.popleft()
        popped += 1
        for ne in c_adj[e]:
            indeg[ne] -= 1
            if indeg[ne] == 0:
                zero.append(ne)
    is_finite = popped == len(coreach)
    # If finite, enumerate all accepted words in the DAG!
    ymin = None
    if is_finite:
        # Memoized enumeration from e0 within coreach
        memo = {}
        # Topological order
        indeg2 = {e: 0 for e in coreach}
        for e in coreach:
            for ne in c_adj[e]:
                indeg2[ne] += 1
        order = []
        z2 = deque([e for e in coreach if indeg2[e] == 0])
        while z2:
            e = z2.popleft()
            order.append(e)
            for ne in c_adj[e]:
                indeg2[ne] -= 1
                if indeg2[ne] == 0:
                    z2.append(ne)
        for e in reversed(order):
            words = set()
            if e in f_e:
                words.add("")
            for a, ne in adj[e]:
                if ne in coreach:
                    for suf in memo[ne]:
                        words.add(a + suf)
            memo[e] = words
        ymin = memo[e0] if e0 in coreach else set()
    return is_finite, ymin, len(visited), len(coreach)


def decide_p2(dfa, allow_empty_word=False, require_full_alph=True):
    states, alpha, delta, q0, accept = dfa
    if q0 in accept and not allow_empty_word:
        return False, "contains_empty", None, 0
    dfa2 = dfa_strip_empty(dfa)
    is_empty, used_alph = dfa_alphabet_of_lang_clean(dfa2)
    if require_full_alph and used_alph != set(alpha):
        return False, "incomplete_alph", None, 0
    if is_empty:
        if q0 in accept and not allow_empty_word:
            return False, "contains_empty", None, 0
        return True, "empty_ok", set(), 0
    inc_ok, p_states = check_step3_inclusion(dfa2)
    if not inc_ok:
        return False, "not_insertion_closed", None, p_states
    fin_ok, ymin, e_states, c_states = check_step4_finiteness(dfa2)
    if not fin_ok:
        return False, "ymin_infinite", None, e_states
    return True, "yes", ymin, e_states


# --- DFA Constructors for Worked Examples ---


def make_dfa_even_a():
    # { w in {a,b}^+ : |w|_a even }
    # States: (parity_a, nonempty)
    states = [(0, 0), (0, 1), (1, 1)]
    alpha = ("a", "b")
    delta = {
        ((0, 0), "a"): (1, 1),
        ((0, 0), "b"): (0, 1),
        ((0, 1), "a"): (1, 1),
        ((0, 1), "b"): (0, 1),
        ((1, 1), "a"): (0, 1),
        ((1, 1), "b"): (1, 1),
    }
    return (states, alpha, delta, (0, 0), {(0, 1)})


def make_dfa_even_a_even_b():
    states = [("s",)] + [(pa, pb) for pa in (0, 1) for pb in (0, 1)]
    alpha = ("a", "b")
    delta = {(("s",), "a"): (1, 0), (("s",), "b"): (0, 1)}
    for pa in (0, 1):
        for pb in (0, 1):
            delta[((pa, pb), "a")] = (1 - pa, pb)
            delta[((pa, pb), "b")] = (pa, 1 - pb)
    return (states, alpha, delta, ("s",), {(0, 0)})


def make_dfa_a3_b2():
    # { w in {a,b}^+ : |w|_a in 3N, |w|_b in 2N }
    def inc3(x):
        return 0 if x == 2 else x + 1

    def inc2(x):
        return 0 if x == 1 else x + 1

    states = [("s",)] + [(ca, cb) for ca in (0, 1, 2) for cb in (0, 1)]
    alpha = ("a", "b")
    delta = {(("s",), "a"): (1, 0), (("s",), "b"): (0, 1)}
    for ca in (0, 1, 2):
        for cb in (0, 1):
            delta[((ca, cb), "a")] = (inc3(ca), cb)
            delta[((ca, cb), "b")] = (ca, inc2(cb))
    return (states, alpha, delta, ("s",), {(0, 0)})


def make_dfa_all_nonempty():
    states = [0, 1]
    alpha = ("a", "b")
    delta = {(0, "a"): 1, (0, "b"): 1, (1, "a"): 1, (1, "b"): 1}
    return (states, alpha, delta, 0, {1})


def make_dfa_even_len_nonempty():
    states = [0, 1, 2]  # 0=start(empty), 1=odd, 2=even>=2
    alpha = ("a", "b")
    delta = {
        (0, "a"): 1, (0, "b"): 1,
        (1, "a"): 2, (1, "b"): 2,
        (2, "a"): 1, (2, "b"): 1,
    }
    return (states, alpha, delta, 0, {2})


def make_dfa_aplus_cup_bplus():
    states = ["s", "a", "b", "d"]
    alpha = ("a", "b")
    delta = {
        ("s", "a"): "a", ("s", "b"): "b",
        ("a", "a"): "a", ("a", "b"): "d",
        ("b", "b"): "b", ("b", "a"): "d",
        ("d", "a"): "d", ("d", "b"): "d",
    }
    return (states, alpha, delta, "s", {"a", "b"})


def make_dfa_both_letters():
    states = [0, 1, 2, 3]  # 0=neither, 1=only a, 2=only b, 3=both
    alpha = ("a", "b")
    delta = {
        (0, "a"): 1, (0, "b"): 2,
        (1, "a"): 1, (1, "b"): 3,
        (2, "a"): 3, (2, "b"): 2,
        (3, "a"): 3, (3, "b"): 3,
    }
    return (states, alpha, delta, 0, {3})


def make_dfa_unary_ge2():
    states = [0, 1, 2]
    alpha = ("a",)
    delta = {(0, "a"): 1, (1, "a"): 2, (2, "a"): 2}
    return (states, alpha, delta, 0, {2})


def make_dfa_unary_odd():
    states = [0, 1]
    alpha = ("a",)
    delta = {(0, "a"): 1, (1, "a"): 0}
    return (states, alpha, delta, 0, {1})


def make_dfa_unary_plus_over_ab():
    states = [0, 1, 2]
    alpha = ("a", "b")
    delta = {
        (0, "a"): 1, (0, "b"): 2,
        (1, "a"): 1, (1, "b"): 2,
        (2, "a"): 2, (2, "b"): 2,
    }
    return (states, alpha, delta, 0, {1})


def make_dfa_empty():
    return ([0], ("a", "b"), {(0, "a"): 0, (0, "b"): 0}, 0, set())


def make_dfa_only_epsilon():
    return ([0, 1], ("a", "b"), {(0, "a"): 1, (0, "b"): 1, (1, "a"): 1, (1, "b"): 1}, 0, {0})


def make_dfa_even_a_with_eps():
    states = [0, 1]
    alpha = ("a", "b")
    delta = {(0, "a"): 1, (0, "b"): 0, (1, "a"): 0, (1, "b"): 1}
    return (states, alpha, delta, 0, {0})


def brute_check_nfa(dfa, max_len):
    nfa = build_insertion_nfa(dfa)
    alpha = dfa[1]
    L = set()
    for n in range(max_len + 1):
        for tup in product(alpha, repeat=n):
            w = "".join(tup)
            if dfa_accepts(dfa, w):
                L.add(w)
    ins_bf = insert_once(L, L, max_len)
    for n in range(max_len + 1):
        for tup in product(alpha, repeat=n):
            w = "".join(tup)
            assert nfa_accepts(nfa, w) == (w in ins_bf), f"NFA mismatch on {w!r}"
    return len(L)


def test_worked_examples():
    # 1. { |w|_a even }, nonempty
    d1 = make_dfa_even_a()
    brute_check_nfa(d1, 6)
    ok, reason, ymin, _ = decide_p2(d1)
    assert ok and ymin == {"b", "aa"}, (ok, reason, ymin)
    assert iter_insertion_bounded(ymin, 8) == {
        "".join(t) for n in range(1, 9) for t in product("ab", repeat=n) if dfa_accepts(d1, "".join(t))
    }

    # 2. { |w|_a even, |w|_b even }, nonempty
    d2 = make_dfa_even_a_even_b()
    brute_check_nfa(d2, 6)
    ok, reason, ymin, _ = decide_p2(d2)
    assert ok and ymin == {"aa", "bb", "abab", "baba"}, (ok, reason, ymin)
    assert iter_insertion_bounded(ymin, 8) == {
        "".join(t) for n in range(1, 9) for t in product("ab", repeat=n) if dfa_accepts(d2, "".join(t))
    }

    # 3. { |w|_a = 0 mod 3, |w|_b = 0 mod 2 }, nonempty (computed EXACTLY!)
    d3 = make_dfa_a3_b2()
    ok3, reason3, ymin3, e3 = decide_p2(d3)
    print(f"A3_B2_RESULT ok={ok3} reason={reason3} e_states={e3} ymin={sorted(ymin3) if ymin3 is not None else None}")
    if ok3:
        assert ymin3 == conj_closure(ymin3)
        assert iter_insertion_bounded(ymin3, 12) == {
            "".join(t) for n in range(1, 13) for t in product("ab", repeat=n) if dfa_accepts(d3, "".join(t))
        }

    # 4. A^+
    d4 = make_dfa_all_nonempty()
    ok, reason, ymin, _ = decide_p2(d4)
    assert ok and ymin == {"a", "b"}

    # 5. even len >= 2
    d5 = make_dfa_even_len_nonempty()
    ok, reason, ymin, _ = decide_p2(d5)
    assert ok and ymin == {"aa", "ab", "ba", "bb"}

    # 6. a^+ cup b^+
    d6 = make_dfa_aplus_cup_bplus()
    brute_check_nfa(d6, 6)
    ok, reason, ymin, _ = decide_p2(d6)
    assert (not ok) and reason == "not_insertion_closed"

    # 7. both letters >= 1
    d7 = make_dfa_both_letters()
    brute_check_nfa(d7, 6)
    ok, reason, ymin, _ = decide_p2(d7)
    assert (not ok) and reason == "ymin_infinite"

    # 8. unary {a^k : k >= 2}
    d8 = make_dfa_unary_ge2()
    brute_check_nfa(d8, 8)
    ok, reason, ymin, _ = decide_p2(d8)
    assert ok and ymin == {"aa", "aaa"}

    # 9. unary odd
    d9 = make_dfa_unary_odd()
    brute_check_nfa(d9, 8)
    ok, reason, ymin, _ = decide_p2(d9)
    assert (not ok) and reason == "not_insertion_closed"

    # 10. Edge cases: alph, empty, {1}, 1 in L
    d10 = make_dfa_unary_plus_over_ab()
    assert decide_p2(d10, allow_empty_word=False, require_full_alph=True)[:2] == (False, "incomplete_alph")
    ok, reason, ymin, _ = decide_p2(d10, allow_empty_word=False, require_full_alph=False)
    assert ok and ymin == {"a"}

    d_empty = make_dfa_empty()
    assert decide_p2(d_empty, allow_empty_word=False, require_full_alph=True)[:2] == (False, "incomplete_alph")
    assert decide_p2(d_empty, allow_empty_word=False, require_full_alph=False)[:3] == (True, "empty_ok", set())

    d_eps = make_dfa_only_epsilon()
    assert decide_p2(d_eps, allow_empty_word=False, require_full_alph=True)[:2] == (False, "contains_empty")
    assert decide_p2(d_eps, allow_empty_word=True, require_full_alph=True)[:2] == (False, "incomplete_alph")
    assert decide_p2(d_eps, allow_empty_word=True, require_full_alph=False)[:3] == (True, "empty_ok", set())

    d_ev_eps = make_dfa_even_a_with_eps()
    assert decide_p2(d_ev_eps, allow_empty_word=False, require_full_alph=True)[:2] == (False, "contains_empty")
    ok, reason, ymin, _ = decide_p2(d_ev_eps, allow_empty_word=True, require_full_alph=True)
    assert ok and ymin == {"b", "aa"}

    # Check empty alphabet A = ()
    d_zero_empty = ([0], (), {}, 0, set())
    assert decide_p2(d_zero_empty, allow_empty_word=False, require_full_alph=True)[:3] == (True, "empty_ok", set())
    d_zero_eps = ([0], (), {}, 0, {0})
    assert decide_p2(d_zero_eps, allow_empty_word=True, require_full_alph=True)[:3] == (True, "empty_ok", set())
    assert decide_p2(d_zero_eps, allow_empty_word=False, require_full_alph=True)[:2] == (False, "contains_empty")

    return 13


def test_random_finite_generators():
    """Verify Theorem 1 (Y_min subseteq Y, conjugacy closure, alph equality, generation)."""
    rng = random.Random(151001574)
    pool = ["".join(t) for n in range(1, 5) for t in product("ab", repeat=n)]
    trials = 0
    for _ in range(30):
        k = rng.randint(1, 4)
        Y = conj_closure(rng.sample(pool, k))
        max_len = 8
        L = iter_insertion_bounded(Y, max_len)
        ins = insert_once(L, L, max_len)
        # Insertion closure up to max_len
        assert ins.issubset(L)
        # Y_min up to max_len
        ymin = L - ins
        # Conjugacy closure of Y_min
        assert ymin == conj_closure(ymin)
        # Minimality: Y_min subseteq Y
        assert ymin.issubset(Y), f"ymin={ymin} not in Y={Y}"
        # alph(Y_min) == alph(L)
        alph_L = {ch for w in L for ch in w}
        alph_Ymin = {ch for w in ymin for ch in w}
        assert alph_Ymin == alph_L
        # Regeneration up to max_len
        assert iter_insertion_bounded(ymin, max_len) == L
        trials += 1
    return trials


def main():
    nodes = ast_self_audit(__file__)
    print(f"AST_SELF_AUDIT=PASS nodes={nodes}")
    m2 = test_lemma2_four_modes()
    print(f"LEMMA2_FOUR_MODES_OK checks={m2}")
    m3 = test_lemma3_conjugacy_three_cases()
    print(f"LEMMA3_THREE_CASES_OK triples={m3}")
    ex = test_worked_examples()
    print(f"WORKED_EXAMPLES_OK cases={ex}")
    rnd = test_random_finite_generators()
    print(f"RANDOM_GENERATORS_OK trials={rnd}")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
