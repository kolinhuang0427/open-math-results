"""Exact zero-float verification suite for PROOF.md (NWA (LimAvg; Sum+) in PSPACE).

Uses only stdlib exact integer and Fraction arithmetic (math.lcm is exact integer).
"""

import ast
import collections
import fractions
import math
import pathlib
import random
import sys

Fraction = fractions.Fraction


def int_pow(base, exp):
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res *= b
        b *= b
        e >>= 1
    return res


def ceil_log2(n):
    if n <= 1:
        return 0
    return (n - 1).bit_length()


def suite1_bounds_and_potential():
    # Exact polynomial bit-length bounds and potential inequality check.
    for m in (1, 2, 4, 8, 16):
        for s in (1, 2, 4, 8):
            for w_bits in (1, 2, 8, 32):
                W = int_pow(2, w_bits)
                C_star = m * int_pow(2, s) * int_pow(s + 2, 2 * s)
                M = (s + 3) * C_star
                T = 4 * M * W
                B_lim = T + W
                S_max = (4 * M + 1) * W + (4 * M + 1) * B_lim
                # Exact bit length of a single state in V_B plus P, D, counters, Delta.
                log_V_B = ceil_log2(m) + s * ceil_log2(4 * M + 1) + s * ceil_log2(B_lim + 2)
                bits_M = ceil_log2(M + 1)
                # Verify explicit polynomial upper bound:
                # log2(C_star) <= ceil_log2(m) + s + 2*s*ceil_log2(s+2).
                assert ceil_log2(C_star) <= ceil_log2(m) + s + 2 * s * ceil_log2(s + 2)
                assert ceil_log2(T) <= ceil_log2(4) + ceil_log2(s + 3) + ceil_log2(C_star) + w_bits
                assert bits_M <= ceil_log2(s + 3) + ceil_log2(m) + s + 2 * s * ceil_log2(s + 2) + 1
                assert log_V_B <= ceil_log2(m) + 2 * s * (ceil_log2(B_lim + 2) + 1)
                # Verify exact S_max bound is poly-bit-length.
                assert ceil_log2(S_max) <= 2 * ceil_log2(4 * M + 2) + w_bits + 2

                # Check potential step inequality for boundary values of N_k and |L_k|.
                for N_k in (4 * M + 1, 4 * M + 2, 10 * M):
                    for stay_L in (0, 1, M):
                        for respawn in (0, 1, M - stay_L):
                            for born_die in (0, 1, M):
                                active_drop = N_k - stay_L
                                assert active_drop >= 3 * M + 1
                                delta = (
                                    active_drop * (M * W - 4 * M * W)
                                    + stay_L * (M * W)
                                    + respawn * (4 * M * W)
                                    + born_die * (M * W)
                                )
                                assert delta <= -4 * M * M * W - 3 * M * W
                                assert delta < 0

                # Check exact-value automaton B_exact bit length & +1 fencepost for deterministic universality.
                if s >= 2:
                    assert m * (s - 1) * int_pow(2, s - 2) + 1 <= m * s * int_pow(2, s - 1)
                else:
                    assert 1 <= m * s * int_pow(2, s - 1)
                B_univ = W * m * s * int_pow(2, s - 1)
                log_V_exact = ceil_log2(m) + s * ceil_log2(B_univ + 2)
                assert log_V_exact <= ceil_log2(m) + s * (
                    w_bits + ceil_log2(m) + ceil_log2(s) + (s - 1) + 2
                )

    print("PASS Suite 1: exact polynomial bit-length bounds and potential inequality")


def run_segment(delta_m, delta_s, spawn_map, init_qm, init_mu, word, is_silent_fn, acc_sinks):
    """Run deterministic simple NWA segment on word, returning trace & stats."""
    qm = init_qm
    mu = dict(init_mu)
    A_init = {q for q, c in mu.items() if c > 0}
    # Track trajectory of each state in A_init and each spawn step.
    qm_trace = [qm]
    A_trace = [set(q for q, c in mu.items() if c > 0)]
    mu_trace = [dict(mu)]
    phi_trace = [{q: q for q in A_init}]
    weight_from_init = {q: 0 for q in A_init}
    finished_init = set()
    visited_F = []
    non_silent = []
    finish_pos = {}
    step_maps = []  # map q -> (q' or 'acc', w) for each step

    for idx, a in enumerate(word):
        pos = idx + 1
        qm_next, label, in_F = delta_m(qm, a)
        sil = is_silent_fn(label)
        if in_F:
            visited_F.append(pos)
        if not sil:
            non_silent.append(pos)
        smap = {}
        new_mu = {}
        for q, cnt in mu.items():
            if cnt == 0:
                continue
            q_next, w = delta_s(q, a)
            if q_next in acc_sinks:
                smap[q] = ("acc", w)
            else:
                smap[q] = (q_next, w)
                new_mu[q_next] = new_mu.get(q_next, 0) + cnt
        # Also record delta_s on ALL states for g_t.
        full_map = {}
        for q in spawn_map["all_states"]:
            res = delta_s(q, a)
            if res is None:
                full_map[q] = ("bot", 0)
            else:
                q_next, w = res
                full_map[q] = ("acc" if q_next in acc_sinks else q_next, w)
        step_maps.append(full_map)
        if not sil:
            q0 = spawn_map[label]
            q_next, w0 = delta_s(q0, a)
            if q_next not in acc_sinks:
                new_mu[q_next] = new_mu.get(q_next, 0) + 1
        # Update phi and weights for A_init.
        prev_phi = phi_trace[-1]
        cur_phi = {}
        for q in A_init:
            st = prev_phi[q]
            if st == "acc" or st == "bot":
                cur_phi[q] = st
            else:
                nxt, w = full_map[st]
                weight_from_init[q] += w
                cur_phi[q] = nxt
                if nxt == "acc" and q not in finished_init:
                    finished_init.add(q)
                    finish_pos[q] = pos
        qm = qm_next
        mu = new_mu
        qm_trace.append(qm)
        A_trace.append({q for q, c in mu.items() if c > 0})
        mu_trace.append(dict(mu))
        phi_trace.append(cur_phi)

    L = len(word)
    # Compute g_t backwards.
    g_trace = [None] * (L + 1)
    g_trace[L] = {q: q for q in spawn_map["all_states"]}
    for t in range(L - 1, -1, -1):
        fm = step_maps[t]
        gt = {}
        for q in spawn_map["all_states"]:
            nxt, _ = fm[q]
            if nxt in ("acc", "bot"):
                gt[q] = nxt
            else:
                gt[q] = g_trace[t + 1][nxt]
        g_trace[t] = gt

    return {
        "qm": qm_trace,
        "A": A_trace,
        "mu": mu_trace,
        "phi": phi_trace,
        "g": g_trace,
        "w_init": weight_from_init,
        "finished": finished_init,
        "finish_pos": finish_pos,
        "visited_F": visited_F,
        "non_silent": non_silent,
    }


def shorten_word(word, trace, keep_positions, use_phi=True, use_g=True):
    """Delete cycles inside segments between keep_positions matching signature."""
    w = list(word)
    keeps = sorted(set(p for p in keep_positions if 0 <= p <= len(w)))
    # Work repeatedly until no matching pair exists inside any segment.
    # Keep track of original indices via token list.
    tokens = list(range(len(w)))
    keep_set = set(keeps)
    while True:
        L = len(tokens)
        # Recompute segment boundaries as indices in [0..L] where original pos in keep_set.
        bounds = [0]
        for i in range(L):
            orig_pos = tokens[i] + 1
            if orig_pos in keep_set:
                bounds.append(i + 1)
        if bounds[-1] != L:
            bounds.append(L)

        # Build vertex positions: vertex k corresponds to original state index:
        # k=0 -> 0; k>0 -> tokens[k-1]+1.
        def orig_state(k):
            if k == 0:
                return 0
            return tokens[k - 1] + 1

        def sig(k):
            t = orig_state(k)
            parts = [trace["qm"][t], frozenset(trace["A"][t])]
            if use_phi:
                parts.append(tuple(sorted(trace["phi"][t].items())))
            if use_g:
                parts.append(tuple(sorted(trace["g"][t].items())))
            return tuple(parts)

        deleted = False
        for seg_i in range(len(bounds) - 1):
            lo = bounds[seg_i]
            hi = bounds[seg_i + 1]
            # Wait: edge k (0-indexed) moves vertex k -> vertex k+1.
            # Keep edge hi-1 if hi corresponds to a kept transition (i.e. orig_state(hi) in keep_set).
            v_hi = hi - 1 if orig_state(hi) in keep_set else hi
            if v_hi <= lo:
                continue
            seen = {}
            for k in range(lo, v_hi + 1):
                sk = sig(k)
                if sk in seen:
                    a = seen[sk]
                    b = k
                    # Delete transitions tokens[a:b].
                    del tokens[a:b]
                    deleted = True
                    break
                seen[sk] = k
            if deleted:
                break
        if not deleted:
            break
    return [w[i] for i in tokens]


def suite2_lemma2_shortening():
    # Randomized deterministic (LimAvg; Sum+)-automata with merges, deaths, spawns, silent steps, binary weights.
    rng = random.Random(20261221)
    trials = 0
    for trial in range(120):
        m = 2
        s_nonacc = 3
        all_states = tuple(range(s_nonacc))
        acc_sinks = {s_nonacc}
        alpha = ("a", "b")
        F_m = {1}
        # Random master automaton.
        dm_tab = {}
        for qm in range(m):
            for a in alpha:
                qn = rng.randrange(m)
                lbl = "sil" if rng.randrange(4) == 0 else "s0"
                dm_tab[(qm, a)] = (qn, lbl, qn in F_m)
        # Random deterministic slave automaton with non-negative weights in {0, 1, 2, 5}.
        wts = (0, 1, 2, 5)
        ds_tab = {}
        for q in all_states:
            for a in alpha:
                if rng.randrange(5) == 0:
                    ds_tab[(q, a)] = (s_nonacc, rng.choice(wts))
                else:
                    ds_tab[(q, a)] = (rng.randrange(s_nonacc), rng.choice(wts))
        # Ensure at least one path to acc on 'b' from every state to get terminating runs.
        for q in all_states:
            if rng.randrange(2) == 0:
                ds_tab[(q, "b")] = (s_nonacc, rng.choice(wts))

        delta_m = lambda qm, a, t=dm_tab: t[(qm, a)]
        delta_s = lambda q, a, t=ds_tab: t.get((q, a))
        spawn_map = {"s0": 0, "all_states": all_states}
        is_sil = lambda lbl: lbl == "sil"

        init_mu = {q: rng.randrange(0, 6) for q in all_states}
        A_init = {q for q, c in init_mu.items() if c > 0}
        if not A_init:
            init_mu[0] = 3
            A_init = {0}
        word = [rng.choice(alpha) for _ in range(rng.randrange(12, 28))]
        tr = run_segment(delta_m, delta_s, spawn_map, 0, init_mu, word, is_sil, acc_sinks)
        if not (tr["finished"] == A_init and tr["visited_F"] and tr["non_silent"]):
            continue
        L = len(word)
        if tr["qm"][L] != 0:
            continue
        keeps = [tr["visited_F"][0], tr["non_silent"][0]] + list(tr["finish_pos"].values())
        v = shorten_word(word, tr, keeps, use_phi=True, use_g=True)
        # Bound check: (s+3) * C_star (actual bound is far tighter).
        C_star = m * int_pow(2, s_nonacc) * int_pow(s_nonacc + 2, 2 * s_nonacc)
        assert 1 <= len(v) <= (s_nonacc + 3) * C_star

        tr_v = run_segment(delta_m, delta_s, spawn_map, 0, init_mu, v, is_sil, acc_sinks)
        assert tr_v["qm"][len(v)] == 0
        assert tr_v["visited_F"]
        assert tr_v["non_silent"]
        assert tr_v["finished"] == A_init
        # Lemma 2(a): w_v(q) <= w_word(q) for EVERY q in A_init.
        for q in A_init:
            assert tr_v["w_init"][q] <= tr["w_init"][q]
        # Lemma 2(b): mu_v(q) <= mu_L(q) for EVERY q in all_states.
        for q in all_states:
            assert tr_v["mu"][len(v)].get(q, 0) <= tr["mu"][L].get(q, 0)
        trials += 1

    assert trials >= 15

    # Explicit negative test 1: dropping phi_t can INCREASE inactive slave weight on v!
    # Master: 1 state, F={0}, spawns s0 on 'a', silent on 'b'.
    # Slave: q0 --a,0--> q1; q0 --b,10--> acc; q1 --a,0--> q1; q1 --b,0--> acc.
    # On word 'a', 'b': q0->q1->acc (weight 0). On 'a', 'a', 'b': weight 0.
    # Wait: use q0 --a,0--> q1, q1 --a,0--> q0, q0 --b,10--> acc, q1 --b,0--> acc,
    # where word = 'a','a','a','b': positions 0 and 1 have same qm, A={q0} vs {q1};
    # better: q0 --a,0--> q1, q1 --a,0--> q0, with spawn at q0 on 'a' so A={q0,q1} at pos 1 and 2!
    # At pos 1: A={q0,q1}, phi(q0)=q1, g(q0)=g(q1)=acc; at pos 2: A={q0,q1}, phi(q0)=q0.
    # Wait: if we start at q0, on 'a','a','b' we have phi_0(q0)=q0, phi_1(q0)=q1, phi_2(q0)=q0 (same!).
    # Start at q0 with word 'a','a','b': q0 --a,0--> q1 (wt 0), q1 --a,0--> q0 (wt 0), q0 --b,10--> acc (wt 10).
    # Instead let q0 --b,0--> acc, q1 --b,10--> acc! Then on 'a','a','b' total weight is 0.
    # Without phi_t, pos 1 and pos 2 have same (qm, A, g): wait, g_1(q0)=acc, g_2(q0)=acc (if both die!).
    # Use g_1(q0)=acc, g_1(q1)=acc, g_2(q0)=acc, g_2(q1)=acc! Both have SAME (qm, A, g)!
    # Deleting (1, 2] turns 'a','a','b' into 'a','b', where q0->q1->acc has weight 10 > 0!!
    all_st = (0, 1)
    acc_s = {2}
    dm_neg = lambda qm, a: (0, "s0" if a == "a" else "sil", True)
    def ds_neg(q, a):
        if a == "a":
            return (1 - q, 0)
        return (2, 0 if q == 0 else 10)
    sp_neg = {"s0": 0, "all_states": all_st}
    is_sil_neg = lambda lbl: lbl == "sil"
    w_neg = ["a", "a", "b"]
    tr_neg = run_segment(dm_neg, ds_neg, sp_neg, 0, {0: 1, 1: 1}, w_neg, is_sil_neg, acc_s)
    # Force non-matching phi: pos 1 has phi(0)=1, phi(1)=0; pos 2 has phi(0)=0, phi(1)=1.
    # With g_t on 'a','a','b': pos 1 has g_1(0)=acc, g_1(1)=acc; pos 2 has g_2(0)=acc, g_2(1)=acc!
    v_nophi = shorten_word(w_neg, tr_neg, [1, 3], use_phi=False, use_g=True)
    tr_nophi = run_segment(dm_neg, ds_neg, sp_neg, 0, {0: 1, 1: 1}, v_nophi, is_sil_neg, acc_s)
    assert tr_neg["w_init"][0] == 0
    assert tr_nophi["w_init"][0] == 10  # BROKE Lemma 2(a) when phi_t dropped!
    # With phi_t kept, no deletion happens and weight stays 0!
    v_withphi = shorten_word(w_neg, tr_neg, [1, 3], use_phi=True, use_g=True)
    tr_withphi = run_segment(dm_neg, ds_neg, sp_neg, 0, {0: 1, 1: 1}, v_withphi, is_sil_neg, acc_s)
    assert tr_withphi["w_init"][0] == 0

    # Explicit negative test 2: dropping g_t can INCREASE mu_v(q) above mu_L(q)!
    # Slave: q0 --a,0--> q0; q0 --d,0--> acc; spawn at q0 on 'a'.
    # Master: 1 state, spawns s0 on 'a', silent on 'd'.
    # Word = 'a', 'd', 'a' (length 3): init_mu = {0: 1}.
    # At pos 0: A={0}, mu=1. At pos 1: A={0}, mu=2. At pos 2: A={}, mu=0. At pos 3: A={0}, mu=1.
    # Actually to drop 'd' and increase mu at end: word = 'd', 'a', 'd', 'a' won't keep A_init dead before 'd'.
    # Use 2 states {0, 1}: on 'a' spawn q0, 0->0, 1->1; on 'c' spawn q1, 0->0, 1->1;
    # on 'd' kill q1 (1->acc, 0->0).
    # Word = 'c', 'd', 'a', 'c' with init_mu = {0: 1, 1: 1}:
    # pos 0: A={0,1}, phi(0)=0, phi(1)=1.
    # Actually we need 'd' between two matching (qm, A, phi) positions!
    # Let pos 1 (after 'c') have A={0,1}, mu=(1,2); pos 2 (after 'd') have A={0,1}? If 'd' kills q1 and spawns q1!
    # On 'd': spawn q1, AND existing 1->acc, 0->0!
    # On 'a': spawn q0, 0->0, 1->1. On 'c': spawn q1, 0->0, 1->1.
    # Word = ['c', 'd', 'd'] with init_mu = {0: 1, 1: 1}: keep finish_pos of 1 = 2 (wait: then 'd' at 2 is kept).
    # Take init_mu = {0: 1} (no 1 alive initially!): word = ['c', 'c', 'd', 'c']!
    # Wait: keep pos 0 (no 1), pos 1 after 'c': A={0,1}, mu=(1,1); pos 2 after 'c': A={0,1}, mu=(1,2);
    # pos 3 after 'd': A={0,1}, mu=(1,1) (since 'd' kills old 1's and spawns one new 1)!
    # Without g_t: pos 2 and pos 3 have SAME (qm, A={0,1}, phi(0)=0)!
    # Deleting (2, 3] drops 'd', turning ['c','c','d','c'] into ['c','c','c'] where mu(1) jumps from 2 to 3!!
    dm_g = lambda qm, a: (0, "s1" if a in ("c", "d") else "sil", True)
    def ds_g(q, a):
        if a == "d" and q == 1:
            return (2, 0)
        return (q, 0)
    is_sil_g = lambda lbl: lbl == "sil"
    w_g = ["c", "c", "d", "c"]
    # Keep finish_pos of init state 0? Put finish on 'f' at pos 4!
    def ds_g2(q, a):
        if a == "d" and q == 1:
            return (2, 0)
        if a == "d" and q == 3:
            return (1, 0)
        if a == "f" and q == 0:
            return (2, 0)
        if q == 3:
            return (1, 0)
        return (q, 0)
    def dm_g2(qm, a):
        if a == "c":
            return (0, "s1", True)
        if a == "d":
            return (0, "sd", True)
        return (0, "sil", True)
    sp_g2 = {"s1": 1, "sd": 3, "all_states": (0, 1, 3)}
    w_g2 = ["f", "c", "c", "d", "c"]
    tr_g2 = run_segment(dm_g2, ds_g2, sp_g2, 0, {0: 1}, w_g2, is_sil_g, {2})
    assert tr_g2["mu"][5].get(1, 0) == 2
    assert tr_g2["g"][3][1] == "acc" and tr_g2["g"][4][1] == 1
    v_nog = shorten_word(w_g2, tr_g2, [1, 2, 3, 5], use_phi=True, use_g=False)
    tr_nog = run_segment(dm_g2, ds_g2, sp_g2, 0, {0: 1}, v_nog, is_sil_g, {2})
    assert tr_nog["mu"][len(v_nog)].get(1, 0) == 3  # BROKE Lemma 2(b): 3 > 2!
    v_withg = shorten_word(w_g2, tr_g2, [1, 2, 3, 5], use_phi=True, use_g=True)
    tr_withg = run_segment(dm_g2, ds_g2, sp_g2, 0, {0: 1}, v_withg, is_sil_g, {2})
    assert tr_withg["mu"][len(v_withg)].get(1, 0) <= 2

    print(f"PASS Suite 2: Lemma 2 shortening ({trials} random trials + 2 negative tests)")


def build_and_solve_B(alpha, qm_init, F_m, all_states, acc_sinks, delta_m, delta_s, spawn_map, is_sil, H_cap, T_cap, W_max):
    """Build finite-state B on (qm, h, b) and find min simple non-silent cycle ratio."""
    B_lim = T_cap + W_max

    def state_key(qm, h_d, b_d):
        return (
            qm,
            tuple(h_d.get(q, 0) for q in all_states),
            tuple(b_d.get(q, -1) for q in all_states),  # -1 represents infinity
        )

    start = state_key(qm_init, {}, {})
    adj = collections.defaultdict(list)
    seen = {start}
    queue = collections.deque([start])

    def enumerate_transitions(x):
        qm, h_tup, b_tup = x
        h_d = {all_states[i]: h_tup[i] for i in range(len(all_states)) if h_tup[i] > 0}
        b_d = {all_states[i]: b_tup[i] for i in range(len(all_states)) if b_tup[i] >= 0}
        results = []
        for a in alpha:
            qm_n, lbl, in_F = delta_m(qm, a)
            sil = is_sil(lbl)
            c = 0 if sil else 1
            # Choose which active states deactivate and with what v_q in 0..T_cap-1.
            active_qs = sorted(h_d.keys())
            deact_options = [[]]
            for q in active_qs:
                opts_q = [None] + list(range(T_cap))
                deact_options = [prev + [(q, o)] for prev in deact_options for o in opts_q]
            # Spawn options.
            spawn_opts = [None] if sil else (["act"] + list(range(B_lim + 1)))
            for deacts in deact_options:
                th = dict(h_d)
                tb = dict(b_d)
                s_flush = 0
                for q, o in deacts:
                    if o is not None:
                        s_flush += th[q] * o
                        tb[q] = o if q not in tb else min(tb[q], o)
                        del th[q]
                for sp in spawn_opts:
                    sf = s_flush
                    if sp is not None and sp != "act":
                        sf += sp
                    # Advance all occupied states deterministically.
                    ok = True
                    nh = {}
                    nb = {}
                    s_step = 0
                    occ = set(th.keys()) | set(tb.keys())
                    for q in occ:
                        res = delta_s(q, a)
                        if res is None:
                            ok = False
                            break
                        qn, w = res
                        cnt = th.get(q, 0)
                        s_step += cnt * w
                        if q in tb:
                            rem = tb[q] - w
                            if rem < 0:
                                ok = False
                                break
                        if qn not in acc_sinks:
                            if cnt > 0:
                                nh[qn] = nh.get(qn, 0) + cnt
                            if q in tb:
                                nb[qn] = rem if qn not in nb else min(nb[qn], rem)
                    if not ok:
                        continue
                    if not sil:
                        q0 = spawn_map[lbl]
                        res0 = delta_s(q0, a)
                        if res0 is None:
                            continue
                        qn0, w0 = res0
                        if sp == "act":
                            s_step += w0
                            if qn0 not in acc_sinks:
                                nh[qn0] = nh.get(qn0, 0) + 1
                        else:
                            rem0 = sp - w0
                            if rem0 < 0:
                                continue
                            if qn0 not in acc_sinks:
                                nb[qn0] = rem0 if qn0 not in nb else min(nb[qn0], rem0)
                    if sum(nh.values()) > H_cap:
                        continue
                    xn = state_key(qm_n, nh, nb)
                    results.append((a, xn, sf + s_step, c, in_F))
        return results

    while queue:
        x = queue.popleft()
        for edge in enumerate_transitions(x):
            adj[x].append(edge)
            xn = edge[1]
            if xn not in seen:
                seen.add(xn)
                queue.append(xn)

    # Check draining accepting return from each state x (track D subset of all_states).
    def can_drain_return(x):
        _, h_tup, b_tup = x
        D0 = frozenset(all_states[i] for i in range(len(all_states)) if h_tup[i] > 0 or b_tup[i] >= 0)
        # Require at least 1 step and visit F_m along the return (after step 0 or at end).
        q_bfs = collections.deque()
        vis = set()
        for a, xn, S, c, in_F in adj[x]:
            nD = set()
            for st in D0:
                qn, _ = delta_s(st, a)
                if qn not in acc_sinks:
                    nD.add(qn)
            node = (xn, frozenset(nD), in_F)
            if node not in vis:
                vis.add(node)
                q_bfs.append(node)
        target = (x, frozenset(), True)
        while q_bfs:
            cur = q_bfs.popleft()
            if cur == target:
                return True
            cx, cD, cF = cur
            for a, xn, S, c, in_F in adj[cx]:
                nD = set()
                for st in cD:
                    qn, _ = delta_s(st, a)
                    if qn not in acc_sinks:
                        nD.add(qn)
                node = (xn, frozenset(nD), cF or in_F)
                if node not in vis:
                    vis.add(node)
                    q_bfs.append(node)
        return False

    drain_ok = {x for x in seen if can_drain_return(x)}

    # Exact negative/zero cycle check via Bellman-Ford on integer weights q*S - p*c
    # (plus a check that the cycle has c >= 1, since all-silent cycles have q*S >= 0).
    def has_non_silent_cycle_le(p_num, q_den, strict=False):
        nodes = list(drain_ok)
        if not nodes:
            return False
        # Compute SCCs of drain_ok via Kosaraju to isolate non-trivial SCCs with >=1 non-silent edge.
        fwd = {u: [] for u in nodes}
        rev = {u: [] for u in nodes}
        for u in nodes:
            for a, v, S, c, in_F in adj[u]:
                if v in drain_ok:
                    fwd[u].append((v, q_den * S - p_num * c, c))
                    rev[v].append(u)
        order = []
        vis = set()
        for u in nodes:
            if u in vis:
                continue
            st = [(u, 0)]
            vis.add(u)
            while st:
                cur, idx = st[-1]
                if idx < len(fwd[cur]):
                    st[-1] = (cur, idx + 1)
                    nxt = fwd[cur][idx][0]
                    if nxt not in vis:
                        vis.add(nxt)
                        st.append((nxt, 0))
                else:
                    order.append(cur)
                    st.pop()
        comp_id = {}
        comps = []
        for u in reversed(order):
            if u in comp_id:
                continue
            cid = len(comps)
            comp = []
            st = [u]
            comp_id[u] = cid
            while st:
                cur = st.pop()
                comp.append(cur)
                for prv in rev[cur]:
                    if prv not in comp_id:
                        comp_id[prv] = cid
                        st.append(prv)
            comps.append(comp)
        # In each SCC, if strict=False: look for a non-silent cycle with weight <= 0
        # (equivalently negative cycle in shifted weight w' = 2*w - c, NO: shift only non-silent
        # edges by -1 after scaling by N+1? Exact: scale w by (|C|+1)*2, wait: for strict=True
        # check negative cycle in w = q*S - p*c; since silent cycles have w >= 0, any negative
        # cycle MUST be non-silent! For strict=False, test ratio < p/q + 1/(q*(|C|+1))!).
        for comp in comps:
            cset = set(comp)
            if not any(v in cset and c >= 1 for u in comp for v, w, c in fwd[u]):
                continue
            n = len(comp)
            if strict:
                scale = 1
                shift = 0
            else:
                # Any non-silent simple cycle has c in [1, n];
                # w <= 0  <=>  (n+1)*w - c < 0 (since w >= 1 => (n+1)*w - c >= n+1 - n = 1 > 0,
                # and silent cycle has c=0, w>=0 => (n+1)*w - 0 >= 0!).
                scale = n + 1
                shift = 1
            dist = {u: 0 for u in comp}
            changed = False
            for _ in range(n):
                changed = False
                for u in comp:
                    du = dist[u]
                    for v, w, c in fwd[u]:
                        if v in cset:
                            ew = scale * w - shift * c
                            if du + ew < dist[v]:
                                dist[v] = du + ew
                                changed = True
                if not changed:
                    break
            if changed:
                return True
        return False

    return has_non_silent_cycle_le, len(seen), len(drain_ok)


def eval_nwa_real(word, delta_m, delta_s, spawn_map, is_sil, acc_sinks, qm_init):
    """Evaluate exact real NWA partial averages on finite prefix word (returning Fraction list)."""
    runs = []  # [state, acc_weight, start_non_silent_idx, done]
    qm = qm_init
    ns_idx = 0
    ns_vals = []
    for a in word:
        qm_n, lbl, _ = delta_m(qm, a)
        sil = is_sil(lbl)
        if not sil:
            ns_idx += 1
            runs.append([spawn_map[lbl], 0, ns_idx, False])
        for r in runs:
            if not r[3]:
                qn, w = delta_s(r[0], a)
                r[1] += w
                if qn in acc_sinks:
                    r[3] = True
                else:
                    r[0] = qn
        qm = qm_n
    # Check partial sums at completed blocks (all runs started before K finished).
    return runs, ns_idx


def suite3_end_to_end_examples():
    # Example 1: Chatterjee-Henzinger-Otop Example e:OptimalUnbounded2 (report.tex L2410-2427)!
    # Alphabet {a, b}. On 'a', spawn B_a (accepts a*b, returning k mod 2 on a^k b).
    # On 'b', spawn B_b (accepts b a* b, returning k + 2 on b a^k b).
    # Wait: match exact transition weights:
    # B_a: state a0 (even) --a,0--> a1 (odd); a1 --a,0--> a0; a0 --b,0--> acc; a1 --b,1--> acc.
    # B_b: state b0 --b,1--> b1; b1 --a,1--> b1; b1 --b,1--> acc.
    # Check b a^k b: b (1) + k*a (k) + b (1) = k + 2!
    # Check a^k b: for k=1 ('ab'): a0 --a,0--> a1 --b,1--> acc (1). For k=2 ('aab'): a0->a1->a0->acc (0)!
    # Wait: for a^k b, at start of 'a' it takes transition on 'a' (from a0 to a1, parity 1),
    # then k-1 more 'a's, then 'b' (returns k mod 2)!
    # Infimum is 3/2! (On b a^k b, B_b returns k+2 and the k copies of B_a return floor((k+1)/2),
    # total k+2+floor((k+1)/2) over k+1 non-silent steps -> (3k+4)/(2(k+1)) -> 3/2!)
    all_st = (0, 1, 2, 3)  # 0=a0, 1=a1, 2=b0, 3=b1; acc=4
    acc_s = {4}
    dm = lambda qm, a: (0, "Ba" if a == "a" else "Bb", True)
    def ds(q, a):
        if q == 0:
            return (1, 0) if a == "a" else (4, 0)
        if q == 1:
            return (0, 0) if a == "a" else (4, 1)
        if q == 2:
            return (3, 1) if a == "b" else None
        if q == 3:
            return (3, 1) if a == "a" else (4, 1)
        return None
    sp = {"Ba": 0, "Bb": 2, "all_states": all_st}
    is_sil = lambda lbl: False

    # Solve B with H_cap=1, T_cap=1, W_max=1 (captures exact optimal run b a^k b: B_b stays active, B_a guesses parity 0/1!).
    check_le, n_seen, n_drain = build_and_solve_B(
        ("a", "b"), 0, {0}, all_st, acc_s, dm, ds, sp, is_sil, H_cap=1, T_cap=1, W_max=1
    )
    assert check_le(3, 2, strict=False) is True
    assert check_le(3, 2, strict=True) is False
    best = Fraction(3, 2)

    # Verify real NWA on w = prod_{r=1}^{40} (b a^r) ending with b:
    # (linear block growth gamma_1^r gamma_2, as in Lemma 4!).
    word_lin = []
    for r in range(1, 41):
        word_lin.append("b")
        word_lin.extend(["a"] * r)
    word_lin.append("b")
    runs, total_ns = eval_nwa_real(word_lin, dm, ds, sp, is_sil, acc_s, 0)
    assert all(r[3] for r in runs[:-1])
    # Check partial average at the start of each block b a^r (worst peak for limsup!).
    block_starts = []
    pos = 0
    for r in range(1, 41):
        pos += 1
        block_starts.append(pos)
        pos += r
    prefix_sums = [0] * (total_ns + 1)
    for r in runs[:-1]:
        prefix_sums[r[2]] += r[1]
    for i in range(1, total_ns + 1):
        prefix_sums[i] += prefix_sums[i - 1]
    peak_at_r10 = Fraction(prefix_sums[block_starts[9]], block_starts[9])
    peak_at_r40 = Fraction(prefix_sums[block_starts[39]], block_starts[39])
    end_avg = Fraction(prefix_sums[total_ns - 1], total_ns - 1)
    assert peak_at_r40 < peak_at_r10
    assert Fraction(3, 2) < peak_at_r40 < Fraction(16, 10)  # converges to 3/2!
    assert Fraction(3, 2) < end_avg < Fraction(155, 100)

    # Contrast with exponential blocks b a^{2^k - 1} (report.tex L2752): limsup stays at 5/2!
    word_exp = []
    exp_starts = []
    pos = 0
    for k in range(1, 10):
        pos += 1
        exp_starts.append(pos)
        word_exp.append("b")
        word_exp.extend(["a"] * (int_pow(2, k) - 1))
        pos += int_pow(2, k) - 1
    word_exp.append("b")
    runs_e, total_e = eval_nwa_real(word_exp, dm, ds, sp, is_sil, acc_s, 0)
    assert all(r[3] for r in runs_e[:-1])
    ps_e = [0] * (total_e + 1)
    for r in runs_e[:-1]:
        ps_e[r[2]] += r[1]
    for i in range(1, total_e + 1):
        ps_e[i] += ps_e[i - 1]
    exp_peak = Fraction(ps_e[exp_starts[-1]], exp_starts[-1])
    assert exp_peak > Fraction(24, 10)  # near 5/2, far above 3/2!

    # Example 2: Exact-value automaton B_exact on a deterministic bounded-return NWA with silent transitions!
    # Master: 2 states {0,1}; on 'a' (0->1, spawn s0); on 'b' (1->0, silent); on 'c' (0->0, silent).
    # Slave s0: q0 --a,3--> q1; q1 --b,2--> acc; q1 --c,5--> acc.
    # Every run finishes in 2 steps with exact value 5 (on 'ab') or 8 (on 'ac')! B=8.
    def ds2(q, a):
        if q == 0 and a == "a":
            return (1, 3)
        if q == 1 and a == "b":
            return (2, 2)
        if q == 1 and a == "c":
            return (2, 5)
        return None
    def dm2(qm, a):
        if qm == 0 and a == "a":
            return (1, "s0", False)
        if qm == 1 and a in ("b", "c"):
            return (0, "sil", True)
        return (0, "sil", False)
    test_word = ["a", "b", "a", "c", "a", "b", "a", "c"]
    runs2, ns2 = eval_nwa_real(test_word, dm2, ds2, {"s0": 0}, lambda l: l == "sil", {2}, 0)
    assert [r[1] for r in runs2] == [5, 8, 5, 8]
    # Simulate B_exact step-for-step and verify exact equality of emitted weights!
    b_ex = {}
    qm_ex = 0
    emitted = []
    for i, a in enumerate(test_word):
        qm_n, lbl, _ = dm2(qm_ex, a)
        nb = {}
        for q, bv in b_ex.items():
            qn, w = ds2(q, a)
            rem = bv - w
            assert rem >= 0
            if qn == 2:
                assert rem == 0
            else:
                assert qn not in nb or nb[qn] == rem
                nb[qn] = rem
        if lbl != "sil":
            # Guess exact value v (here matching the next letter).
            v = 5 if test_word[i + 1] == "b" else 8
            emitted.append(v)
            qn0, w0 = ds2(0, a)
            assert qn0 != 2 and v - w0 >= 0
            nb[qn0] = v - w0
        b_ex = nb
        qm_ex = qm_n
    assert emitted == [r[1] for r in runs2]
    assert Fraction(sum(emitted), ns2) == Fraction(26, 4)
    # Check both <= and < threshold comparisons on exact ratio 26/4 = 13/2.
    assert (2 * sum(emitted) - 13 * ns2) == 0
    assert (2 * sum(emitted) - 13 * ns2 <= 0) and not (2 * sum(emitted) - 13 * ns2 < 0)
    assert (2 * sum(emitted) - 13 * ns2 >= 0) and not (2 * sum(emitted) - 13 * ns2 > 0)

    print(
        f"PASS Suite 3: Example e:OptimalUnbounded2 B ratio={best} "
        f"(lin peak@40={float_free_str(peak_at_r40)}, exp peak={float_free_str(exp_peak)}), "
        f"B_exact step-for-step match"
    )


def float_free_str(fr):
    return f"{fr.numerator}/{fr.denominator}"


def suite4_edge_cases_and_ast():
    # Edge case 1: all-silent cycle rejected (must have c(gamma_1) >= 1).
    # Master: 0 --a,sil--> 0 (F={0}); 0 --b,s0--> 0 (slave 0 --b,5--> acc).
    dm_s = lambda qm, a: (0, "sil" if a == "a" else "s0", True)
    ds_s = lambda q, a: (1, 5) if (q == 0 and a == "b") else None
    check_le_s, _, _ = build_and_solve_B(
        ("a", "b"), 0, {0}, (0,), {1}, dm_s, ds_s, {"s0": 0, "all_states": (0,)},
        lambda l: l == "sil", H_cap=1, T_cap=1, W_max=5
    )
    assert check_le_s(5, 1, strict=False) is True
    assert check_le_s(5, 1, strict=True) is False  # silent 0-weight self-loop ignored!

    # Edge case 2: binary rational weight scaling via LCM.
    # Weights 1/3, 5/6, threshold 7/12 -> LCM(3,6) = 6 -> integer weights 2, 5, threshold 7/2.
    raw_ws = [Fraction(1, 3), Fraction(5, 6)]
    raw_lam = Fraction(7, 12)
    lcm = 1
    for w in raw_ws:
        lcm = math.lcm(lcm, w.denominator)
    scaled_ws = [int(w * lcm) for w in raw_ws]
    scaled_lam = raw_lam * lcm
    assert scaled_ws == [2, 5] and scaled_lam == Fraction(7, 2)
    assert (Fraction(2 + 5, 2) <= scaled_lam) == (Fraction(raw_ws[0] + raw_ws[1], 2) <= raw_lam)
    assert (Fraction(2 + 5, 2) < scaled_lam) == (Fraction(raw_ws[0] + raw_ws[1], 2) < raw_lam)

    # Edge case 3: non-silent cycle sum Delta = q*S - p*c sign check.
    # For lambda = 3/2 (p=3, q=2): S=3, c=2 -> Delta=0 (<= ok, < no); S=2, c=2 -> Delta=-2 (both ok); S=4, c=2 -> Delta=2 (neither).
    p, q = 3, 2
    assert (q * 3 - p * 2 <= 0) and not (q * 3 - p * 2 < 0)
    assert (q * 2 - p * 2 <= 0) and (q * 2 - p * 2 < 0)
    assert not (q * 4 - p * 2 <= 0)

    # Edge case 4: W = 0 automaton (all weights 0, lambda = 0 -> YES if accepting run exists).
    dm_z = lambda qm, a: (0, "s0", True)
    ds_z = lambda q, a: (1, 0)
    check_le_z, _, _ = build_and_solve_B(
        ("a",), 0, {0}, (0,), {1}, dm_z, ds_z, {"s0": 0, "all_states": (0,)},
        lambda l: False, H_cap=1, T_cap=1, W_max=1
    )
    assert check_le_z(0, 1, strict=False) is True
    assert check_le_z(0, 1, strict=True) is False

    # Zero-float AST audit on this file itself.
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "f" + "loat":
            bad.append(("bad_const", node.lineno))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow)):
            bad.append(("bad_op", node.lineno, type(node.op).__name__))
        elif isinstance(node, ast.Name) and node.id == "f" + "loat":
            bad.append(("bad_name", node.lineno))
    assert not bad, f"AST_BAD: {bad}"
    print("PASS Suite 4: edge cases (all-silent, LCM scaling, Delta signs, W=0) & AST_BAD: []")


def main():
    suite1_bounds_and_potential()
    suite2_lemma2_shortening()
    suite3_end_to_end_examples()
    suite4_edge_cases_and_ast()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
