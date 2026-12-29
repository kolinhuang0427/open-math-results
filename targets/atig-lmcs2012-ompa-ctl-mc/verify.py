"""Pure-integer, zero-float stdlib verifier for notes/scout-2-proof.md (atig-lmcs2012-ompa-ctl-mc).

Checks on concrete 2-stack OMPAs:
1. Boolean transition-monoid bottom-to-top encoding (including epsilon-transitions in M-automata)
   matches full-word NFA acceptance on all configurations up to stack depth 3.
2. Lifted OMPA M_hat satisfies Defs. 3.1-3.2 and gives an exact transition-system isomorphism
   on enc(Conf(M)), preserving validity.
3. Normal-form OMPA M_hat_nf satisfies Def. 3.3 strictly (all 4 Cases A, B, C, D exercised,
   including length-2 pushes on BOTH stacks) and simulates every step of M_hat via a unique
   marker-free-endpoint chain of length 2 or 3 through ~real states (no helper cycles).
4. L_valid automaton rejects corrupted stack annotations, accepts all valid enc(c), and
   componentwise projection pi reproduces exact Sat(E psi).
5. End-to-end nested CTL/CTL* checks (including E((A F p) U (E G q)) and E(X p & G q) via tr(psi))
   match direct transition-system evaluation on T(M) vs T(M_hat_nf).
"""

import ast
import sys
from collections import deque


def bool_mat_mul(a, b):
    n = len(a)
    out = []
    for i in range(n):
        row = 0
        ai = a[i]
        for k in range(n):
            if (ai >> k) & 1:
                row |= b[k]
        out.append(row)
    return tuple(out)


def bool_mat_closure(e):
    n = len(e)
    cur = list(e)
    for i in range(n):
        cur[i] |= 1 << i
    changed = True
    while changed:
        changed = False
        nxt = bool_mat_mul(cur, cur)
        for i in range(n):
            if nxt[i] != cur[i]:
                changed = True
        cur = list(nxt)
    return tuple(cur)


class MAutomaton:
    """NFA with possible epsilon transitions accepting w_1...w_n from q in Q."""

    def __init__(self, num_states, alphabet, trans, finals, q_count):
        self.num_states = num_states
        self.alphabet = alphabet
        self.trans = trans  # dict (u, sym_or_None) -> list of v
        self.finals = set(finals)
        self.q_count = q_count
        # Precompute epsilon closure E and B(sym) = E * T(sym) * E
        eps = [0] * num_states
        for u in range(num_states):
            for v in self.trans.get((u, None), ()):
                eps[u] |= 1 << v
        self.E = bool_mat_closure(eps)
        self.B = {}
        for sym in alphabet:
            tmat = [0] * num_states
            for u in range(num_states):
                for v in self.trans.get((u, sym), ()):
                    tmat[u] |= 1 << v
            self.B[sym] = bool_mat_mul(bool_mat_mul(self.E, tmat), self.E)
        self.final_mask = 0
        for f in self.finals:
            self.final_mask |= 1 << f

    def accepts_direct(self, q, word):
        # Standard NFA simulation with epsilon closure
        def eclose(mask):
            out = 0
            for u in range(self.num_states):
                if (mask >> u) & 1:
                    out |= self.E[u]
            return out

        cur = eclose(1 << q)
        for sym in word:
            nxt = 0
            for u in range(self.num_states):
                if (cur >> u) & 1:
                    for v in self.trans.get((u, sym), ()):
                        nxt |= 1 << v
            cur = eclose(nxt)
        return bool(cur & self.final_mask)


def all_stacks(nonbot, max_depth):
    res = [("BOT",)]
    layer = [("BOT",)]
    for _ in range(max_depth):
        nxt = []
        for w in layer:
            for g in nonbot:
                nw = (g,) + w
                res.append(nw)
                nxt.append(nw)
        layer = nxt
    return res


def check_ompa_def31_32(n, Q, Gamma, Delta):
    for t in Delta:
        q, gams, qp, alps = t
        assert q in Q and qp in Q
        assert len(gams) == n and len(alps) == n
        # Find ordering index i
        found = False
        for i in range(n):
            if all(gams[j] == "BOT" for j in range(i)) and (gams[i] in Gamma or gams[i] == "") and all(gams[j] == "" for j in range(i + 1, n)):
                found = True
                break
        assert found, f"Def 3.2 violated: {t}"
        for j in range(n):
            gj = gams[j]
            aj = alps[j]
            assert len(aj) <= 2, f"Len>2 violated: {t}"
            if gj == "BOT":
                assert len(aj) >= 1 and aj[-1] == "BOT" and all(x != "BOT" for x in aj[:-1]), f"BOT rule violated: {t}"
            else:
                assert all(x != "BOT" for x in aj), f"non-BOT rule violated: {t}"


def check_ompa_def33_nf(n, Q, Gamma, Delta):
    check_ompa_def31_32(n, Q, Gamma, Delta)
    for t in Delta:
        q, gams, qp, alps = t
        if gams[0] in Gamma and all(gams[j] == "" for j in range(1, n)):
            # Type 1
            for j in range(1, n):
                assert len(alps[j]) <= 1 and all(x != "BOT" for x in alps[j]), f"Def 3.3 type-1 violated: {t}"
        else:
            # Type 2: pop non-BOT from i>=1, push 1 non-BOT onto stack 0, leave 0..i-1 as BOT, i..n-1 as empty
            i = None
            for idx in range(1, n):
                if gams[idx] != "BOT" and gams[idx] != "":
                    i = idx
                    break
            assert i is not None, f"Def 3.3 type-2 no popped stack: {t}"
            assert all(gams[j] == "BOT" for j in range(i))
            assert all(gams[j] == "" for j in range(i + 1, n))
            assert len(alps[0]) == 2 and alps[0][0] != "BOT" and alps[0][1] == "BOT", f"Def 3.3 type-2 stack0 violated: {t}"
            assert all(alps[j] == ("BOT",) for j in range(1, i))
            assert all(alps[j] == () for j in range(i, n))


def apply_rule(cfg, rule):
    q, gams, qp, alps = rule
    if cfg[0] != q:
        return None
    stacks = cfg[1:]
    new_stacks = []
    for j in range(len(stacks)):
        gj = gams[j]
        wj = stacks[j]
        if gj == "":
            new_stacks.append(alps[j] + wj)
        else:
            if not wj or wj[0] != gj:
                return None
            new_stacks.append(alps[j] + wj[1:])
    return (qp,) + tuple(new_stacks)


def build_monoid_ops(automata, nonbot):
    # S = ( (B_0,...,B_{m-1}), e )
    s_bot = (tuple(a.B["BOT"] for a in automata), 1)

    def delta(s, gam):
        assert gam != "BOT"
        mats, _ = s
        return (tuple(bool_mat_mul(a.B[gam], m) for a, m in zip(automata, mats)), 0)

    def enc_stack(w):
        # w = (g_k, ..., g_1, "BOT")
        if w == ("BOT",):
            return ("BOT",), s_bot
        tail_enc, tail_s = enc_stack(w[1:])
        return ((w[0], tail_s),) + tail_enc, delta(tail_s, w[0])

    def phi_check(r, q, s_tuple):
        mat = s_tuple[0][0][r]
        for j in range(1, len(s_tuple)):
            mat = bool_mat_mul(mat, s_tuple[j][0][r])
        return bool(mat[q] & automata[r].final_mask)

    return s_bot, delta, enc_stack, phi_check


def reachable_states_from_stacks(stacks, enc_stack):
    seen = set()
    for w in stacks:
        _, s = enc_stack(w)
        seen.add(s)
    return seen


def lift_ompa(n, Q, Gamma, Delta, s_bot, delta, S_set):
    # Build lifted OMPA M_hat on reachable monoid states S_set (closed under transitions tested)
    # For full transition relation check on bounded configs, enumerate s in S_set.
    S_list = sorted(S_set, key=repr)
    nonbot = [g for g in Gamma if g != "BOT"]
    Gamma_hat = {(g, s) for g in nonbot for s in S_list} | {"BOT"}
    Q_hat = set()
    Delta_hat = []

    def push_effect(base_s, alpha):
        if len(alpha) == 0:
            return (), base_s
        if len(alpha) == 1:
            b = alpha[0]
            return ((b, base_s),), delta(base_s, b)
        b2, b1 = alpha
        smid = delta(base_s, b1)
        return ((b2, smid), (b1, base_s)), delta(smid, b2)

    for rule in Delta:
        q, gams, qp, alps = rule
        # Iterate over s_tuple in S_list^n
        for s1 in S_list:
            for s2 in S_list:
                s_tup = (s1, s2)
                # Build choices per stack
                per_stack = []
                ok = True
                for j in range(n):
                    gj = gams[j]
                    aj = alps[j]
                    sj = s_tup[j]
                    if gj == "":
                        hat_a, sp = push_effect(sj, aj)
                        if sp not in S_set:
                            ok = False
                            break
                        per_stack.append([("", hat_a, sp)])
                    elif gj == "BOT":
                        if sj != s_bot:
                            ok = False
                            break
                        # aj = a' + ("BOT",)
                        hat_ap, sp = push_effect(s_bot, aj[:-1])
                        if sp not in S_set:
                            ok = False
                            break
                        per_stack.append([("BOT", hat_ap + ("BOT",), sp)])
                    else:
                        opts = []
                        for sprev in S_list:
                            if delta(sprev, gj) == sj:
                                hat_a, sp = push_effect(sprev, aj)
                                if sp in S_set:
                                    opts.append(((gj, sprev), hat_a, sp))
                        if not opts:
                            ok = False
                            break
                        per_stack.append(opts)
                if not ok:
                    continue
                for o0 in per_stack[0]:
                    for o1 in per_stack[1]:
                        qh = (q, s1, s2)
                        qhp = (qp, o0[2], o1[2])
                        Q_hat.add(qh)
                        Q_hat.add(qhp)
                        Delta_hat.append((qh, (o0[0], o1[0]), qhp, (o0[1], o1[1])))
    return Q_hat, Gamma_hat, Delta_hat


def to_normal_form(n, Q_hat, Gamma_hat, Delta_hat, s_bot):
    """Exact conversion of Cases A, B, C, D to Definition 3.3 normal form."""
    Q_nf = set(Q_hat)
    Gamma_nf = set(Gamma_hat)
    Delta_nf = []
    real_states = set(Q_hat)
    sorted_gh = sorted(Gamma_hat, key=repr)

    def split_push(alpha):
        # alpha has no BOT, len <= 2; return (beta_step1, beta_step2)
        if len(alpha) == 2:
            return (alpha[1],), (alpha[0],)
        return (), alpha

    for idx, rule in enumerate(Delta_hat):
        q, gams, qp, alps = rule
        # Determine ordering index i
        oi = 0
        for j in range(n):
            if all(gams[k] == "BOT" for k in range(j)) and (gams[j] in Gamma_hat or gams[j] == "") and all(gams[k] == "" for k in range(j + 1, n)):
                oi = j
                break
        # Precompute stack 1..n-1 pushes (strip trailing BOT if gams[j]=='BOT')
        b1s = []
        b2s = []
        for j in range(1, n):
            raw = alps[j][:-1] if gams[j] == "BOT" else alps[j]
            x1, x2 = split_push(raw)
            b1s.append(x1)
            b2s.append(x2)
        a0_strip = alps[0][:-1] if gams[0] == "BOT" else alps[0]

        if oi == 0 and gams[0] != "":
            # Case A
            m = ("M", idx)
            h = ("H", idx, 1)
            Gamma_nf.add(m)
            Q_nf.add(h)
            tau = ("BOT",) if gams[0] == "BOT" else ()
            Delta_nf.append((q, (gams[0],) + ("",) * (n - 1), h, ((m,) + tau,) + tuple(b1s)))
            Delta_nf.append((h, (m,) + ("",) * (n - 1), qp, (a0_strip,) + tuple(b2s)))
        elif oi == 0 and gams[0] == "":
            # Case B
            u = alps[0]
            for xi_idx, xi in enumerate(sorted_gh):
                h = ("H", idx, "B", xi_idx)
                Q_nf.add(h)
                xi_bot = ("BOT",) if xi == "BOT" else (xi,)
                if len(u) == 2:
                    x, y = u
                    Delta_nf.append((q, (xi,) + ("",) * (n - 1), h, ((y,) + xi_bot,) + tuple(b1s)))
                    Delta_nf.append((h, (y,) + ("",) * (n - 1), qp, ((x, y),) + tuple(b2s)))
                elif len(u) == 1:
                    x = u[0]
                    Delta_nf.append((q, (xi,) + ("",) * (n - 1), h, ((x,) + xi_bot,) + tuple(b1s)))
                    Delta_nf.append((h, (x,) + ("",) * (n - 1), qp, ((x,),) + tuple(b2s)))
                else:
                    Delta_nf.append((q, (xi,) + ("",) * (n - 1), h, (xi_bot,) + tuple(b1s)))
                    Delta_nf.append((h, (xi,) + ("",) * (n - 1), qp, (xi_bot,) + tuple(b2s)))
        elif oi >= 1 and gams[oi] != "" and gams[oi] != "BOT":
            # Case C
            m = ("M", idx)
            mp = ("Mp", idx)
            h1 = ("H", idx, 1)
            h2 = ("H", idx, 2)
            Gamma_nf.add(m)
            Gamma_nf.add(mp)
            Q_nf.add(h1)
            Q_nf.add(h2)
            g_in = ("BOT",) * oi + (gams[oi],) + ("",) * (n - 1 - oi)
            a_out = ((m, "BOT"),) + (("BOT",),) * (oi - 1) + ((),) * (n - oi)
            Delta_nf.append((q, g_in, h1, a_out))
            Delta_nf.append((h1, (m,) + ("",) * (n - 1), h2, ((mp,),) + tuple(b1s)))
            Delta_nf.append((h2, (mp,) + ("",) * (n - 1), qp, (a0_strip,) + tuple(b2s)))
        else:
            # Case D: oi >= 1 and gams[oi] in {"", "BOT"}
            ok = all(q[1 + j] == s_bot for j in range(oi))
            if gams[oi] == "BOT":
                ok = ok and (q[1 + oi] == s_bot)
            if ok:
                m = ("M", idx)
                h = ("H", idx, 1)
                Gamma_nf.add(m)
                Q_nf.add(h)
                Delta_nf.append((q, ("BOT",) + ("",) * (n - 1), h, ((m, "BOT"),) + tuple(b1s)))
                Delta_nf.append((h, (m,) + ("",) * (n - 1), qp, (a0_strip,) + tuple(b2s)))
    return Q_nf, Gamma_nf, Delta_nf, real_states


def l_valid_accepts(q_hat, w_hat_tuple, Gamma_hat, s_bot, delta):
    # Exact simulation of L_valid automaton from Claim 1(3)
    if len(q_hat) != 3 or q_hat[0] not in ("q0", "q1", "q2"):
        return False
    _, s1, s2 = q_hat
    expected_list = [s1, s2]
    word = ()
    for w in w_hat_tuple:
        word += w
    j = 0
    exp_s = expected_list[0]
    for sym in word:
        if sym not in Gamma_hat:
            return False
        if sym == "BOT":
            if exp_s != s_bot:
                return False
            j += 1
            if j == 2:
                exp_s = None
            else:
                exp_s = expected_list[j]
        else:
            if exp_s is None:
                return False
            g, sprev = sym
            if delta(sprev, g) != exp_s:
                return False
            exp_s = sprev
    return j == 2 and exp_s is None


def proj_word(w_hat):
    return tuple("BOT" if s == "BOT" else s[0] for s in w_hat)


def test_1_monoid_and_l_valid():
    # Two M-automata on 2 stacks with Gamma = {a, b, BOT}:
    # A0 (with epsilon transitions!): q in {q0, q1}, stack 1 has EVEN number of 'a's,
    #     and stack 2 contains 'a' immediately followed by 'b' (anywhere before BOT).
    # A1: q == q2 AND stack 1 equals (a, BOT) OR stack 2 has odd length (incl BOT).
    Gamma = ("a", "b", "BOT")
    # Build A0: states 0=q0, 1=q1, 2=q2, 3=s1_even, 4=s1_odd, 5=s1_even_eps, 6=s2_start, 7=s2_saw_a, 8=s2_ok, 9=s2_fin
    t0 = {
        (0, None): [3],
        (1, None): [3],
        (3, "a"): [4],
        (3, "b"): [5],
        (5, None): [3],
        (4, "a"): [3],
        (4, "b"): [4],
        (3, "BOT"): [6],
        (6, "a"): [6, 7],
        (6, "b"): [6],
        (7, "b"): [8],
        (8, "a"): [8],
        (8, "b"): [8],
        (8, "BOT"): [9],
    }
    A0 = MAutomaton(10, Gamma, t0, [9], 3)

    # Build A1: states 0=q0,1=q1,2=q2, 3=after_a, 4=s2_odd, 5=s2_even, 6=s2_fin, 7=skip_s1, 8=skip_s2_odd, 9=skip_s2_even
    t1 = {
        (2, "a"): [3],
        (3, "BOT"): [4],
        (4, "a"): [5], (4, "b"): [5], (4, "BOT"): [6],
        (5, "a"): [4], (5, "b"): [4],
        (2, None): [7],
        (7, "a"): [7], (7, "b"): [7], (7, "BOT"): [8],
        (8, "a"): [9], (8, "b"): [9], (8, "BOT"): [6],
        (9, "a"): [8], (9, "b"): [8],
    }
    A1 = MAutomaton(10, Gamma, t1, [6], 3)

    s_bot, delta, enc_stack, phi_check = build_monoid_ops([A0, A1], ("a", "b"))
    stacks = all_stacks(("a", "b"), 3)
    checked = 0
    for q in range(3):
        for w1 in stacks:
            hw1, s1 = enc_stack(w1)
            assert proj_word(hw1) == w1
            for w2 in stacks:
                hw2, s2 = enc_stack(w2)
                assert proj_word(hw2) == w2
                word = w1 + w2
                for r, Ar in enumerate((A0, A1)):
                    got = phi_check(r, q, (s1, s2))
                    want = Ar.accepts_direct(q, word)
                    assert got == want, f"Monoid mismatch r={r} q={q} w1={w1} w2={w2}: {got} vs {want}"
                    checked += 1
    # Check L_valid accepts valid encodings and rejects corrupted annotations
    S_set = reachable_states_from_stacks(stacks, enc_stack)
    Gamma_hat = {(g, s) for g in ("a", "b") for s in S_set} | {"BOT"}
    S_list = sorted(S_set, key=repr)
    for w1 in stacks[:8]:
        hw1, s1 = enc_stack(w1)
        for w2 in stacks[:8]:
            hw2, s2 = enc_stack(w2)
            assert l_valid_accepts(("q0", s1, s2), (hw1, hw2), Gamma_hat, s_bot, delta)
            # Corrupt top state label if non-empty
            if w1 != ("BOT",):
                g, sp = hw1[0]
                for s_alt in S_list:
                    if s_alt != sp:
                        bad_hw1 = ((g, s_alt),) + hw1[1:]
                        assert not l_valid_accepts(("q0", s1, s2), (bad_hw1, hw2), Gamma_hat, s_bot, delta)
                        break
            # Corrupt state tuple s1
            for s_alt in S_list:
                if s_alt != s1:
                    assert not l_valid_accepts(("q0", s_alt, s2), (hw1, hw2), Gamma_hat, s_bot, delta)
                    break
            # Inject a marker
            assert not l_valid_accepts(("q0", s1, s2), ((("M", 0),) + hw1, hw2), Gamma_hat, s_bot, delta)
    return checked, len(S_set), A0, A1, s_bot, delta, enc_stack, phi_check


def test_2_3_4_lift_nf_projection_and_ctl_star(A0, A1, s_bot, delta, enc_stack, phi_check):
    # Concrete 2-stack OMPA exercising ALL 4 cases A, B, C, D and length-2 pushes on BOTH stacks:
    Q = ("q0", "q1", "q2")
    Gamma = ("a", "b", "BOT")
    Delta = [
        # Case A (oi=0, gamma0='a'): pop 'a' from s0, push 'ba' on s0, push 'ab' on s1
        ("q0", ("a", ""), "q1", (("b", "a"), ("a", "b"))),
        # Case A (oi=0, gamma0='BOT'): push 'a' on s0, push 'b' on s1
        ("q0", ("BOT", ""), "q1", (("a", "BOT"), ("b",))),
        # Case B (oi=0, gamma0=''): push 'ab' on s0, push 'aa' on s1
        ("q1", ("", ""), "q0", (("a", "b"), ("a", "a"))),
        # Case B (oi=0, gamma0=''): push '' on s0, push 'b' on s1
        ("q1", ("", ""), "q2", ((), ("b",))),
        # Case C (oi=1, gamma1='b'): s0=BOT, pop 'b' from s1, push 'a' on s0, push 'ba' on s1
        ("q2", ("BOT", "b"), "q0", (("a", "BOT"), ("b", "a"))),
        # Case C (oi=1, gamma1='a'): s0=BOT, pop 'a' from s1, push '' on s0, push '' on s1
        ("q0", ("BOT", "a"), "q2", (("BOT",), ())),
        # Case D (oi=1, gamma1='BOT'): s0=BOT, s1=BOT, push 'a' on s0, push 'b' on s1
        ("q2", ("BOT", "BOT"), "q0", (("a", "BOT"), ("b", "BOT"))),
        # Case D (oi=1, gamma1=''): s0=BOT, no pop on s1, push 'b' on s0, push 'a' on s1
        ("q1", ("BOT", ""), "q2", (("b", "BOT"), ("a",))),
        # Pure pop on s0 to reach BOT
        ("q2", ("a", ""), "q2", ((), ())),
        ("q2", ("b", ""), "q2", ((), ())),
    ]
    check_ompa_def31_32(2, set(Q), set(Gamma), Delta)

    # Test isomorphism and normal-form simulation on all configs up to stack depth 2
    base_stacks = all_stacks(("a", "b"), 2)
    test_cfgs = [(q, w1, w2) for q in Q for w1 in base_stacks for w2 in base_stacks]
    # Collect all monoid states reachable in 1 original step (plus base)
    S_set = reachable_states_from_stacks(base_stacks, enc_stack)
    for c in test_cfgs:
        for rule in Delta:
            c2 = apply_rule(c, rule)
            if c2 is not None:
                _, s1 = enc_stack(c2[1])
                _, s2 = enc_stack(c2[2])
                S_set.add(s1)
                S_set.add(s2)

    q_map = {"q0": 0, "q1": 1, "q2": 2}
    # Build M_hat with monoid states in S_set
    Q_hat, Gamma_hat, Delta_hat = lift_ompa(2, set(Q), set(Gamma), Delta, s_bot, delta, S_set)
    check_ompa_def31_32(2, Q_hat, Gamma_hat, Delta_hat)

    # Index rules by source state for speed
    by_q = {q: [] for q in Q}
    for rule in Delta:
        by_q[rule[0]].append(rule)
    by_qh = {}
    for rule in Delta_hat:
        by_qh.setdefault(rule[0], []).append(rule)

    def enc_cfg(c):
        hw1, s1 = enc_stack(c[1])
        hw2, s2 = enc_stack(c[2])
        return ((c[0], s1, s2), hw1, hw2)

    # Verify Claim 2: exact step-by-step bijection on all test_cfgs
    iso_edges = 0
    for c in test_cfgs:
        ec = enc_cfg(c)
        orig_next = sorted(
            {c2 for rule in by_q[c[0]] if (c2 := apply_rule(c, rule)) is not None}
        )
        hat_next = sorted(
            {hc2 for rule in by_qh.get(ec[0], ()) if (hc2 := apply_rule(ec, rule)) is not None}
        )
        assert hat_next == sorted(enc_cfg(c2) for c2 in orig_next), f"Iso fail at {c}"
        # Also verify Phi_r matches A0/A1 on every enc_cfg
        for r, Ar in enumerate((A0, A1)):
            assert phi_check(r, q_map[c[0]], (ec[0][1], ec[0][2])) == Ar.accepts_direct(q_map[c[0]], c[1] + c[2])
        iso_edges += len(orig_next)

    # Verify Claim 3: normal-form conversion M_hat_nf strictly satisfies Def 3.3 and simulates M_hat
    Q_nf, Gamma_nf, Delta_nf, real_states = to_normal_form(2, Q_hat, Gamma_hat, Delta_hat, s_bot)
    check_ompa_def33_nf(2, Q_nf, Gamma_nf, Delta_nf)
    by_qnf = {}
    for rule in Delta_nf:
        by_qnf.setdefault(rule[0], []).append(rule)

    nf_chains = 0
    for c in test_cfgs:
        ec = enc_cfg(c)
        hat_next = {hc2 for rule in by_qh.get(ec[0], ()) if (hc2 := apply_rule(ec, rule)) is not None}
        # Follow all helper chains from ec until reaching real_states
        reached_real = set()
        for rule in by_qnf.get(ec[0], ()):
            nxt = apply_rule(ec, rule)
            if nxt is None:
                continue
            steps = 1
            cur = nxt
            while cur[0] not in real_states:
                assert steps <= 2, f"Helper chain too long at {ec}"
                outs = [x for r2 in by_qnf.get(cur[0], ()) if (x := apply_rule(cur, r2)) is not None]
                assert len(outs) == 1, f"Helper non-deterministic at {cur}: {outs}"
                cur = outs[0]
                steps += 1
            assert steps in (2, 3), f"Unexpected chain len {steps}"
            assert l_valid_accepts(cur[0], (cur[1], cur[2]), Gamma_hat, s_bot, delta)
            reached_real.add(cur)
            nf_chains += 1
        assert reached_real == hat_next, f"NF sim fail at {c}: {reached_real} vs {hat_next}"

    return iso_edges, nf_chains, len(Delta_nf)


def test_5_end_to_end_ctl_star():
    # A small finite-reachable-graph 2-stack OMPA where we check nested CTL/CTL*:
    #   phi1 = E( (A F p) U (E G q) )
    #   phi2 = E( X p  &  G q )   (pure CTL*, not CTL!)
    # Stack alphabet {a, BOT}, max stack height bounded by construction so exact graph is finite!
    # Transitions:
    #   q0: stack0=a -> q1 (pop a, push nothing, push 'a' on s1)
    #   q0: stack0=a -> q2 (pop a, push nothing, push '' on s1)
    #   q1: stack0=BOT, stack1=a -> q1 (pop a from s1, push 'a' on s0)  [looping?] -> let's give q1 a real cycle!
    #   q1: stack0=a -> q1 (pop a, push a)
    #   q2: stack0=BOT, stack1=BOT -> q2 (self loop)
    #   q2: stack0=a -> q3 (pop a)
    #   q3: stack0=BOT, stack1=a -> q2 (pop a from s1, push a on s0)
    #   q3: stack0=BOT, stack1=BOT -> q3 (self loop)
    # Labels: p = {q1, q3}, q = {q0, q2, q3}
    Gamma = ("a", "BOT")
    Q = ("q0", "q1", "q2", "q3")
    Delta = [
        ("q0", ("a", ""), "q1", ((), ("a",))),
        ("q0", ("a", ""), "q2", ((), ())),
        ("q1", ("a", ""), "q1", (("a",), ())),
        ("q1", ("BOT", "a"), "q3", (("a", "BOT"), ())),
        ("q2", ("BOT", "BOT"), "q2", (("BOT",), ("BOT",))),
        ("q2", ("BOT", "a"), "q2", (("BOT",), ())),
        ("q2", ("a", ""), "q3", ((), ())),
        ("q3", ("BOT", "a"), "q2", (("a", "BOT"), ())),
        ("q3", ("BOT", "BOT"), "q3", (("BOT",), ("BOT",))),
        ("q3", ("a", ""), "q3", ((), ())),
        ("q0", ("BOT", "a"), "q2", (("BOT",), ())),
        ("q0", ("BOT", "BOT"), "q0", (("BOT",), ("BOT",))),
        ("q1", ("BOT", "BOT"), "q1", (("BOT",), ("BOT",))),
    ]
    check_ompa_def31_32(2, set(Q), set(Gamma), Delta)
    label_p = {"q1", "q3"}
    label_q = {"q0", "q2", "q3"}

    # Build exact Kripke graph on all configs with |w1|+|w2| <= 4 (closed under Delta!)
    stacks = [("BOT",), ("a", "BOT"), ("a", "a", "BOT"), ("a", "a", "a", "BOT")]
    nodes = [
        (st, w1, w2)
        for st in Q
        for w1 in stacks
        for w2 in stacks
        if (len(w1) - 1) + (len(w2) - 1) <= 3
    ]
    node_set = set(nodes)
    adj = {c: [] for c in nodes}
    for c in nodes:
        for rule in Delta:
            c2 = apply_rule(c, rule)
            if c2 is not None:
                assert c2 in node_set, f"Left closed domain: {c} -> {c2}"
                adj[c].append(c2)
        assert adj[c], f"Deadlock at {c}"

    # Exact CTL fixpoints on T(M)
    def sat_eg(target_set):
        cur = set(target_set)
        while True:
            nxt = {u for u in cur if any(v in cur for v in adj[u])}
            if nxt == cur:
                return cur
            cur = nxt

    def sat_eu(a_set, b_set):
        cur = set(b_set)
        while True:
            nxt = set(cur)
            for u in a_set:
                if any(v in cur for v in adj[u]):
                    nxt.add(u)
            if nxt == cur:
                return cur
            cur = nxt

    P_set = {c for c in nodes if c[0] in label_p}
    Q_set = {c for c in nodes if c[0] in label_q}
    EG_not_P = sat_eg(node_set - P_set)
    AF_P = node_set - EG_not_P
    EG_Q = sat_eg(Q_set)
    phi1_orig = sat_eu(AF_P, EG_Q)
    # phi2 = E(X p & G q): c in Q_set and has successor v in P_set & EG_Q
    phi2_orig = {c for c in Q_set if any(v in (P_set & EG_Q) for v in adj[c])}

    # Build M-automaton recognizing AF_P and EG_Q directly (exact minimal DFA for |w1|-1, |w2|-1 <= 3)
    # Better: encode exact (st, len1, len2) with len1+len2 <= 3 via an M-automaton!
    def build_set_automaton(S_target):
        # states: 0..3 for q0..q3, then (q_idx, len1) for q_idx in 0..3, len1 in 0..3, then (q_idx, len1, len2), plus acc
        st_id = {q: i for i, q in enumerate(Q)}
        nxt = 4
        s_l1 = {}
        for qi in range(4):
            for l1 in range(4):
                s_l1[(qi, l1)] = nxt
                nxt += 1
        s_after_b1 = {}
        for qi in range(4):
            for l1 in range(4):
                s_after_b1[(qi, l1)] = nxt
                nxt += 1
        s_l2 = {}
        for qi in range(4):
            for l1 in range(4):
                for l2 in range(4):
                    s_l2[(qi, l1, l2)] = nxt
                    nxt += 1
        acc = nxt
        nxt += 1
        trans = {}
        for qi in range(4):
            trans[(qi, "a")] = [s_l1[(qi, 1)]]
            trans[(qi, "BOT")] = [s_after_b1[(qi, 0)]]
            for l1 in range(4):
                if l1 < 3:
                    trans[(s_l1[(qi, l1)], "a")] = [s_l1[(qi, l1 + 1)]]
                trans[(s_l1[(qi, l1)], "BOT")] = [s_after_b1[(qi, l1)]]
                trans[(s_after_b1[(qi, l1)], "a")] = [s_l2[(qi, l1, 1)]]
                if (Q[qi], ("a",) * l1 + ("BOT",), ("BOT",)) in S_target:
                    trans[(s_after_b1[(qi, l1)], "BOT")] = [acc]
                for l2 in range(4):
                    if l2 < 3:
                        trans[(s_l2[(qi, l1, l2)], "a")] = [s_l2[(qi, l1, l2 + 1)]]
                    if (Q[qi], ("a",) * l1 + ("BOT",), ("a",) * l2 + ("BOT",)) in S_target:
                        trans[(s_l2[(qi, l1, l2)], "BOT")] = [acc]
        return MAutomaton(nxt, Gamma, trans, [acc], 4)

    A_afp = build_set_automaton(AF_P)
    A_egq = build_set_automaton(EG_Q)
    s_bot, delta, enc_stack, phi_check = build_monoid_ops([A_afp, A_egq], ("a",))
    S_set = reachable_states_from_stacks(stacks, enc_stack)
    Q_hat, Gamma_hat, Delta_hat = lift_ompa(2, set(Q), set(Gamma), Delta, s_bot, delta, S_set)
    Q_nf, Gamma_nf, Delta_nf, real_states = to_normal_form(2, Q_hat, Gamma_hat, Delta_hat, s_bot)
    check_ompa_def33_nf(2, Q_nf, Gamma_nf, Delta_nf)

    q_map = {q: i for i, q in enumerate(Q)}

    def enc_cfg(c):
        hw1, s1 = enc_stack(c[1])
        hw2, s2 = enc_stack(c[2])
        return ((c[0], s1, s2), hw1, hw2)

    # Build exact reachable graph of M_hat_nf starting from enc(nodes)
    nf_nodes = set()
    nf_adj = {}
    dq = deque()
    for c in nodes:
        ec = enc_cfg(c)
        if ec not in nf_nodes:
            nf_nodes.add(ec)
            dq.append(ec)
    by_qnf = {}
    for r in Delta_nf:
        by_qnf.setdefault(r[0], []).append(r)
    while dq:
        u = dq.popleft()
        outs = []
        for r in by_qnf.get(u[0], ()):
            v = apply_rule(u, r)
            if v is not None:
                outs.append(v)
                if v not in nf_nodes:
                    nf_nodes.add(v)
                    dq.append(v)
        nf_adj[u] = outs

    # Verify Claim 3 translations tr(phi1) and tr(phi2) on M_hat_nf!
    nf_real = {u for u in nf_nodes if u[0] in real_states}
    nf_not_real = nf_nodes - nf_real
    nf_afp = {u for u in nf_real if phi_check(0, q_map[u[0][0]], (u[0][1], u[0][2]))}
    nf_egq = {u for u in nf_real if phi_check(1, q_map[u[0][0]], (u[0][1], u[0][2]))}
    nf_p = {u for u in nf_real if u[0][0] in label_p}
    nf_q = {u for u in nf_real if u[0][0] in label_q}

    def nf_eg(target):
        cur = set(target)
        while True:
            nxt = {u for u in cur if any(v in cur for v in nf_adj[u])}
            if nxt == cur:
                return cur
            cur = nxt

    def nf_eu(a_set, b_set):
        cur = set(b_set)
        while True:
            nxt = set(cur)
            for u in a_set:
                if any(v in cur for v in nf_adj[u]):
                    nxt.add(u)
            if nxt == cur:
                return cur
            cur = nxt

    # tr(AF_P U EG_Q) = (~real | AF_P) U (real & EG_Q)
    tr_phi1_sat = nf_eu(nf_not_real | nf_afp, nf_real & nf_egq)
    # tr(X p & G q) = X(~real U (real & p)) & G(~real | q)
    # Note: G(~real | q) on nf_nodes is nf_eg(nf_not_real | nf_q)
    tr_gq = nf_eg(nf_not_real | nf_q)
    # Inside tr_gq, a real node u satisfies E(tr(X p) & tr(G q)) iff u in tr_gq and
    # there exists v in nf_adj[u] with v in tr_gq and v satisfies (~real & tr_gq) U (real & p & tr_gq)
    tr_xp_and_gq_tail = nf_eu(nf_not_real & tr_gq, nf_p & tr_gq)
    tr_phi2_sat = {u for u in (nf_real & tr_gq) if any(v in tr_xp_and_gq_tail for v in nf_adj[u])}

    # Project via L_valid & pi
    proj_phi1 = set()
    proj_phi2 = set()
    for c in nodes:
        ec = enc_cfg(c)
        if ec in tr_phi1_sat:
            proj_phi1.add(c)
        if ec in tr_phi2_sat:
            proj_phi2.add(c)

    assert proj_phi1 == phi1_orig, f"phi1 mismatch: {proj_phi1 ^ phi1_orig}"
    assert proj_phi2 == phi2_orig, f"phi2 mismatch: {proj_phi2 ^ phi2_orig}"
    return len(nodes), len(nf_nodes), len(phi1_orig), len(phi2_orig)


def ast_audit():
    with open(__file__, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src)
    imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.extend(a.name for a in node.names)
        elif isinstance(node, ast.ImportFrom):
            imports.append(node.module)
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError("Float literal forbidden")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow)):
            raise AssertionError("Div/Pow forbidden")
    assert set(imports) <= {"ast", "sys", "collections"}, f"Unexpected imports: {imports}"
    return sorted(set(imports))


def main():
    imports = ast_audit()
    checked, n_S, A0, A1, s_bot, delta, enc_stack, phi_check = test_1_monoid_and_l_valid()
    iso_edges, nf_chains, n_dnf = test_2_3_4_lift_nf_projection_and_ctl_star(
        A0, A1, s_bot, delta, enc_stack, phi_check
    )
    n_nodes, n_nf_nodes, n_phi1, n_phi2 = test_5_end_to_end_ctl_star()
    print(f"ATIG_CTL_STAR_VERIFY PASS | imports={imports}")
    print(f"  test1 monoid+eps+L_valid: checks={checked}, |S_reach|={n_S}")
    print(f"  test2-4 lift+Def3.3_NF+iso: iso_edges={iso_edges}, nf_chains={nf_chains}, |Delta_nf|={n_dnf}")
    print(f"  test5 end_to_end CTL/CTL*: |nodes|={n_nodes}, |nf_nodes|={n_nf_nodes}, |Sat(phi1)|={n_phi1}, |Sat(phi2)|={n_phi2}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
