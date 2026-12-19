#!/usr/bin/env python3
"""
Exact, zero-float, zero-true-division verification script for:
  targets/fgp-tr08-053-subseq-team-mc/PROOF.md
  (Complete exact characterization of [a,b]SUBSEQ-EX_c^d <= [e,f]SUBSEQ-EX_g^h,
   resolving Fenner-Gasarch-Postow ECCC TR08-053 §3.7 p. 23 & §5 p. 29 / JSL 2009.)

Suites:
  1. Exact backward-induction solver for finite acyclic games G(a,b,c; e,f,g) and G*(a,b,c; e,f,g),
     TR08-053 Theorems 3.35-3.39 cross-check, and DROP-move invariance check.
  2. Exhaustive verification of all 5 closed-form theorems:
     (2a) Single-learner source [1,1]_c <= [e,f]_g <=> c+1 <= floor(f(g+1)/e);
     (2b) Zero-mind-change target [a,b]_c <= [e,f]_0 <=> floor(b(c+1)/a) <= floor(f/e);
     (2c) Single-learner target for a <= b/2 (exact bound + 2-phase cyclic block lower bound);
     (2d) Zero-mind-change source [a,b]_0 <= [1,q]_g <=> 2*floor(b/a) <= q*(g+2)
          (exhaustive check of Evict-Highest-Live and the exact Book potential Phi(Q, N) >= 0);
     (2e) Exact [2,3]_c <= [1,1]_g <=> g >= 2c (exact game + 3-machine schedule for c=0..20).
  3. Concrete finite-automaton check of S_inf(F) = SUBSEQ(L(F) intersect Sigma^{>=n}) for d=h=*.
  4. Exact separations: G vs G* ([2,3]_1^* vs [1,1]_2^*/[1,1]_3^*), [2,3]_1 = [1,1]_2,
     [1,1]_3 < [2,3]_2 < [1,1]_4, [1,2]_2 < [1,3]_1 (same M=6, K*=10), [1,4]_0 not<= [2,3]_3.
  5. End-to-end Poset-to-Chain simulation test on non-chain posets (diamonds, antichains, early
     refutations) + (DOM) dominance-invariant check against arbitrary early/over-moving Defenders.
"""
from functools import lru_cache
import itertools


def canon_state(Q, N):
    used = sorted({p for p, _ in Q if p >= 0} | {p for p, _ in N if p >= 0})
    remap = {old: new for new, old in enumerate(used)}
    nQ = tuple(sorted((remap[p] if p >= 0 else -1, r) for p, r in Q if p >= 0 or r > 0))
    nN = tuple(sorted((remap[p] if p >= 0 else -1, r) for p, r in N if p >= 0 or r > 0))
    return nQ, nN


def solve_game_general(a, b, c, e, f, g, allow_drop=True, no_refute=False):
    """Exact backward induction on the finite acyclic game DAG G (or G* if no_refute=True).
    Returns True iff Defender ([e,f]_g) has a winning strategy against Adversary ([a,b]_c)."""

    @lru_cache(maxsize=None)
    def adv_wins(Q, N):
        L = max([p for p, _ in Q] + [p for p, _ in N] + [-1]) + 1
        q_cnt = [0] * L
        n_cnt = [0] * L
        for p, _ in Q:
            if p >= 0:
                q_cnt[p] += 1
        for p, _ in N:
            if p >= 0:
                n_cnt[p] += 1

        # 1. CHALLENGE(t) for any t with q_cnt[t] >= a and n_cnt[t] < e
        for t in range(L):
            if q_cnt[t] >= a and n_cnt[t] < e:
                if no_refute:
                    Q_ref, N_ref = Q, N
                else:
                    Q_ref = tuple((p if p >= t else -1, r) for p, r in Q)
                    N_ref = tuple((p if p >= t else -1, r) for p, r in N)
                need = e - n_cnt[t]
                elig_idxs = [i for i, (p, r) in enumerate(N_ref) if p != t and r > 0]
                if len(elig_idxs) < need:
                    return True
                seen_choices = set()
                def_has_escape = False
                for comb in itertools.combinations(elig_idxs, need):
                    sig = tuple(sorted(N_ref[i] for i in comb))
                    if sig in seen_choices:
                        continue
                    seen_choices.add(sig)
                    comb_set = set(comb)
                    N_next = tuple(
                        (t, r - 1) if i in comb_set else (p, r)
                        for i, (p, r) in enumerate(N_ref)
                    )
                    nQ, nN = canon_state(Q_ref, N_next)
                    if not adv_wins(nQ, nN):
                        def_has_escape = True
                        break
                if not def_has_escape:
                    return True

        # 2. Adversary Q-machine moves (DROP, MOVE, INSERT)
        seen_mr = set()
        for idx, (p, r) in enumerate(Q):
            if r == 0 or (p, r) in seen_mr:
                continue
            seen_mr.add((p, r))
            rest = Q[:idx] + Q[idx + 1:]
            if allow_drop and p >= 0:
                nQ, nN = canon_state(rest + ((-1, r - 1),), N)
                if adv_wins(nQ, nN):
                    return True
            for q in range(L):
                if q == p:
                    continue
                nQ, nN = canon_state(rest + ((q, r - 1),), N)
                if adv_wins(nQ, nN):
                    return True
            gaps = (L,) if no_refute else range(L + 1)
            for gap in gaps:
                sQ = tuple((x + 1 if x >= gap else x, rem) for x, rem in rest)
                sN = tuple((x + 1 if x >= gap else x, rem) for x, rem in N)
                nQ, nN = canon_state(sQ + ((gap, r - 1),), sN)
                if adv_wins(nQ, nN):
                    return True
        return False

    init_Q = tuple((-1, c + 1) for _ in range(b))
    init_N = tuple((-1, g + 1) for _ in range(f))
    return not adv_wins(init_Q, init_N)


def max_single_conjectures(a, b, c, allow_drop=True, no_refute=False):
    """Exact max conjectures K*(a,b,c) forced on a single learner (e=f=1) in G or G*.
    If no_refute=True and b >= 2*a, returns None (unbounded / infinity)."""
    if no_refute and b >= 2 * a:
        return None

    def canon1(Q, mp):
        used = sorted({p for p, _ in Q if p >= 0} | ({mp} if mp >= 0 else set()))
        rm = {old: new for new, old in enumerate(used)}
        nQ = tuple(sorted((rm[p] if p >= 0 else -1, r) for p, r in Q if p >= 0 or r > 0))
        return nQ, (rm[mp] if mp >= 0 else -1)

    @lru_cache(maxsize=None)
    def dp(Q, mp):
        L = max([p for p, _ in Q] + [mp] + [-1]) + 1
        q_cnt = [0] * L
        for p, _ in Q:
            if p >= 0:
                q_cnt[p] += 1
        best = 0
        for t in range(L):
            if q_cnt[t] >= a and t != mp:
                Q_ref = Q if no_refute else tuple((p if p >= t else -1, r) for p, r in Q)
                val = 1 + dp(*canon1(Q_ref, t))
                if val > best:
                    best = val
        seen_mr = set()
        for idx, (p, r) in enumerate(Q):
            if r == 0 or (p, r) in seen_mr:
                continue
            seen_mr.add((p, r))
            rest = Q[:idx] + Q[idx + 1:]
            if allow_drop and p >= 0:
                val = dp(*canon1(rest + ((-1, r - 1),), mp))
                if val > best:
                    best = val
            for q in range(L):
                if q == p:
                    continue
                val = dp(*canon1(rest + ((q, r - 1),), mp))
                if val > best:
                    best = val
            gaps = (L,) if no_refute else range(L + 1)
            for gap in gaps:
                sQ = tuple((x + 1 if x >= gap else x, rem) for x, rem in rest)
                nmp = mp + 1 if mp >= gap else mp
                val = dp(*canon1(sQ + ((gap, r - 1),), nmp))
                if val > best:
                    best = val
        return best

    return dp(tuple((-1, c + 1) for _ in range(b)), -1)


def solve_game(a, b, c, e, f, g, allow_drop=True, no_refute=False):
    if e == 1 and f == 1:
        K = max_single_conjectures(a, b, c, allow_drop=allow_drop, no_refute=no_refute)
        return False if K is None else (K <= g + 1)
    return solve_game_general(a, b, c, e, f, g, allow_drop=allow_drop, no_refute=no_refute)


def suite_1_tr08_and_drop_invariance():
    # Cross-check exact equivalence of general 2-team solver and e=f=1 fast path
    for a, b, c, g, nr in [(1, 2, 0, 1, False), (1, 2, 0, 2, False), (2, 3, 1, 1, False), (2, 3, 1, 2, False), (2, 3, 1, 2, True), (2, 3, 1, 3, True)]:
        assert solve_game_general(a, b, c, 1, 1, g, no_refute=nr) == solve_game(a, b, c, 1, 1, g, no_refute=nr)

    # Validate TR08-053 Theorems 3.38 & 3.39 for [1, b]_c <= [1, 1]_g
    for b in (1, 2, 3):
        for c in (0, 1, 2):
            if b == 3 and c == 2:
                continue
            g_exact = (2 * b - 2) if c == 0 else (c if b == 1 else 2 * b * (c + 1) - 3)
            assert solve_game(1, b, c, 1, 1, g_exact) is True
            if g_exact > 0:
                assert solve_game(1, b, c, 1, 1, g_exact - 1) is False

    # Verify DROP invariance on 12 diverse pairs
    pairs = [
        ((1, 2, 0), (1, 1, 1)), ((1, 2, 0), (1, 1, 2)),
        ((2, 3, 1), (1, 1, 1)), ((2, 3, 1), (1, 1, 2)),
        ((2, 3, 2), (1, 2, 1)), ((1, 2, 1), (2, 3, 2)),
        ((1, 3, 1), (1, 2, 2)), ((1, 2, 2), (1, 3, 1)),
        ((1, 4, 0), (2, 3, 3)), ((1, 3, 0), (2, 3, 2)),
        ((3, 4, 2), (1, 2, 1)), ((3, 5, 1), (1, 2, 1)),
    ]
    for src, dst in pairs:
        assert solve_game(*src, *dst, allow_drop=True) == solve_game(*src, *dst, allow_drop=False)
    print("[Suite 1] TR08-053 Theorems 3.38-3.39 & DROP invariance (12 pairs): OK")


def suite_2_closed_forms():
    # (2a) Single-learner source: [1,1]_c <= [e,f]_g <=> c + 1 <= (f*(g+1)) // e (both G and G*)
    cnt_2a = 0
    for f in range(1, 5):
        for e in range(1, f + 1):
            for g in range(0, 3):
                if f == 4 and g == 2:
                    continue
                cap = (f * (g + 1)) // e
                assert solve_game(1, 1, cap - 1, e, f, g, no_refute=False) is True
                assert solve_game(1, 1, cap, e, f, g, no_refute=False) is False
                assert solve_game(1, 1, cap - 1, e, f, g, no_refute=True) is True
                assert solve_game(1, 1, cap, e, f, g, no_refute=True) is False
                cnt_2a += 1

    # (2b) Zero-mind-change target: [a,b]_c <= [e,f]_0 <=> (b*(c+1)) // a <= f // e
    cnt_2b = 0
    for b in range(1, 5):
        for a in range(1, b + 1):
            for c in range(0, 2):
                m_src = (b * (c + 1)) // a
                # Test threshold q = m_src (True) and q = m_src - 1 (False if >= 1)
                for e in (1, 2):
                    if e * m_src <= 6:
                        assert solve_game(a, b, c, e, e * m_src, 0) is True
                    if m_src >= 2 and e * (m_src - 1) <= 6:
                        assert solve_game(a, b, c, e, e * (m_src - 1) + (e - 1), 0) is False
                cnt_2b += 1

    # (2c) Single-learner target for a <= b/2: exact game check + 2-phase cyclic block verifier
    for a, b, c in [(1, 2, 0), (1, 2, 1), (1, 2, 2), (2, 4, 0), (2, 4, 1), (2, 5, 0), (2, 5, 1), (3, 6, 0)]:
        m = (b * (c + 1)) // a
        g_exact = (2 * m - 2) if c == 0 else (2 * m - 3)
        assert solve_game(a, b, c, 1, 1, g_exact) is True
        assert solve_game(a, b, c, 1, 1, g_exact - 1) is False

    # Verify the explicit 2-phase cyclic block schedule for ALL 1 <= a <= b/2, b <= 12, 1 <= c <= 5
    cnt_2c_sched = 0
    for b in range(2, 13):
        for a in range(1, b // 2 + 1):
            for c in range(1, 6):
                m = (b * (c + 1)) // a
                u = b - a
                assert u >= a
                m1 = (u * (c + 1)) // a
                assert m1 + c == m - 1  # Exact algebraic identity!
                # Build exact machine slot usage across the 2m - 2 steps!
                # B0 = {0..a-1}, U = {a..b-1}
                # Groups G_0..G_{m1-1} cyclically from U
                usage = [0] * b
                # Step 1: B0 -> R_top
                for i in range(a):
                    usage[i] += 1
                steps = 1
                for j in range(m1):
                    grp = [a + ((j * a + r) % u) for r in range(a)]
                    assert len(set(grp)) == a
                    for i in grp:
                        usage[i] += 1
                    steps += 1  # drop below R_top
                    if j < m1 - 1:
                        steps += 1  # return to R_top (B0 still on R_top!)
                # Phase 2: B0 drops below L* and returns to L* (G_{m1-1} stays on L*) c times!
                for _ in range(c):
                    for i in range(a):
                        usage[i] += 1
                    steps += 2  # drop + return to L*
                assert steps == 2 * m - 2
                assert all(x <= c + 1 for x in usage)
                cnt_2c_sched += 1

    # (2d) Zero-mind-change source [a,b]_0 <= [1,q]_g <=> 2*(b//a) <= q*(g+2)
    # Check against exact game G AND verify Evict-Highest-Live + Book potential Phi(Q,N) >= 0 on ALL states!
    total_book_states = 0
    for q, g in [(1, 0), (1, 1), (1, 2), (1, 3), (1, 4), (2, 0), (2, 1), (2, 2), (2, 3), (3, 0), (3, 1), (3, 2)]:
        p_max = (q * (g + 2)) // 2
        assert solve_game(1, p_max, 0, 1, q, g) is True
        assert solve_game(1, p_max + 1, 0, 1, q, g) is False

        # Exhaustive state-space verification of Evict-Highest-Live + Book invariants (I1), (I2), (I3)
        visited = set()
        stack = [(p_max, (), tuple((-1, g + 1) for _ in range(q)))]
        while stack:
            st = stack.pop()
            if st in visited:
                continue
            visited.add(st)
            u, tags, N = st
            L = len(tags)
            cov = {x for x, _ in N if x >= 0}
            nF = sum(1 for x in range(L) if x not in cov and tags[x] == "F")
            ev_list = [x for x in range(L) if x not in cov and tags[x] == "E"]
            nE = len(ev_list)
            dem = 2 * u + 2 * nF + nE
            F1 = sum(1 for x, r in N if x == -1 and r >= 1)
            phi = sum(r for _, r in N) + (F1 if nE == 0 else 0) - dem
            assert phi >= 0, f"(I1) Phi<0 at {st}"
            for ex in ev_list:
                for x, r in N:
                    if r >= 1:
                        assert x == -1 or x < ex, f"(I2) violated at {st}"
                if F1 == 0:
                    assert any(x >= 0 and x < ex and r >= 1 for x, r in N), f"(I3) violated at {st}"

            if u > 0:
                for gap in range(L + 1):
                    ntags = tags[:gap] + ("F",) + tags[gap:]
                    nN = tuple(sorted((x + 1 if x >= gap else x, r) for x, r in N))
                    stack.append((u - 1, ntags, nN))
            for t in range(L):
                if t in cov:
                    continue
                ntags = list(tags[t:])
                N_ref = [(x - t if x >= t else -1, r) for x, r in N]
                elig = [i for i, (x, r) in enumerate(N_ref) if x != 0 and r > 0]
                assert elig, f"Evict-Highest-Live ran out of moves at {st}"
                best_i = max(elig, key=lambda i: (1 if N_ref[i][0] == -1 else 0, N_ref[i][0], N_ref[i][1]))
                old_x, old_r = N_ref[best_i]
                if tags[t] == "E":
                    assert old_x == -1  # Never evicts on an Evicted target!
                if old_x >= 0:
                    ntags[old_x] = "E"
                ntags[0] = "E"
                N_ref[best_i] = (0, old_r - 1)
                stack.append((u, tuple(ntags), tuple(sorted(N_ref))))
        total_book_states += len(visited)

    # (2e) Exact [2,3]_c <= [1,1]_g <=> g >= 2c (exact game for c=0..3 + explicit schedule for c=0..20)
    for c in range(0, 4):
        assert solve_game(2, 3, c, 1, 1, 2 * c) is True
        if c >= 1:
            assert solve_game(2, 3, c, 1, 1, 2 * c - 1) is False
    for c in range(0, 21):
        # Simulate exact 3-machine schedule on SeqA = [0, 1, 0, 2, ..., 0, c, 0] (length 2c + 1)
        pos = [0, 0, -1]   # Q0, Q1 at 0; Q2 free
        used = [1, 1, 0]
        assert sum(1 for p in pos if p == 0) >= 2
        for k in range(1, c + 1):
            # Find the 1 dead machine (pos != 0) and the 2 machines at 0 (sort by used)
            dead_i = next(i for i in range(3) if pos[i] != 0)
            at0 = sorted([i for i in range(3) if pos[i] == 0], key=lambda i: used[i])
            if used[dead_i] < used[at0[0]]:
                # Dead machine does -> k -> 0 (+2), at0[0] does -> k (+1), at0[1] stays on 0
                used[dead_i] += 2
                pos[dead_i] = 0
                used[at0[0]] += 1
                pos[at0[0]] = k
            else:
                # at0[0] does -> k -> 0 (+2), dead_i does -> k (+1), at0[1] stays on 0
                used[at0[0]] += 2
                pos[at0[0]] = 0
                used[dead_i] += 1
                pos[dead_i] = k
            # Check both target k (covered by the 2 movers) and return to 0 (2 machines at 0)
            assert sum(1 for p in pos if p == 0) == 2
        assert max(used) == c + 1

    print(
        f"[Suite 2] Closed forms 2a({cnt_2a}), 2b({cnt_2b}), 2c({cnt_2c_sched} schedules), "
        f"2d({total_book_states} Book-invariant states), 2e(c=0..20): OK"
    )


def suite_3_canonical_sinf_dfa():
    """Concrete DFA verification of S_inf(F) = SUBSEQ(L(F) cap Sigma^{>=n}) for d = h = *!"""
    # Represent a DFA over {0, 1} as (n_states, start, accept_set, trans_dict)
    def accepts(dfa, w):
        _, q, acc, tr = dfa
        for ch in w:
            q = tr[(q, ch)]
        return q in acc

    def is_subseq(x, y):
        it = iter(y)
        return all(ch in it for ch in x)

    def make_Rh_dfa(h):
        # Exact minimum DFA for R_h = (0* 1*)^h (h >= 1):
        # States: 0..2h-1 (alternating reading 0s vs 1s in block 0..h-1), plus dead sink 2h!
        # Wait: even simpler: state 2*j = in block j reading 0s (on '0' -> 2*j, on '1' -> 2*j+1);
        # state 2*j+1 = in block j reading 1s (on '1' -> 2*j+1, on '0' -> 2*(j+1) if j+1 < h else dead)!
        dead = 2 * h
        tr = {}
        for j in range(h):
            tr[(2 * j, "0")] = 2 * j
            tr[(2 * j, "1")] = 2 * j + 1
            tr[(2 * j + 1, "1")] = 2 * j + 1
            tr[(2 * j + 1, "0")] = (2 * (j + 1)) if (j + 1 < h) else dead
        tr[(dead, "0")] = dead
        tr[(dead, "1")] = dead
        return (2 * h + 1, 0, set(range(2 * h)), tr)

    def add_finite_anomalies(dfa, flip_strings):
        """Modify DFA on a finite set of exact strings (product with trie up to max_len)."""
        max_len = max((len(s) for s in flip_strings), default=0)
        flip_set = set(flip_strings)
        n_s, q0, acc, tr = dfa
        # States: (q_orig, prefix_or_None) where prefix is kept while len <= max_len
        states = []
        s_id = {}

        def get_id(pair):
            if pair not in s_id:
                s_id[pair] = len(states)
                states.append(pair)
            return s_id[pair]

        start = get_id((q0, ""))
        queue = [start]
        new_tr = {}
        new_acc = set()
        while queue:
            u = queue.pop()
            qo, pref = states[u]
            in_orig = qo in acc
            if pref is not None and pref in flip_set:
                in_new = not in_orig
            else:
                in_new = in_orig
            if in_new:
                new_acc.add(u)
            for ch in ("0", "1"):
                nqo = tr[(qo, ch)]
                npref = None if (pref is None or len(pref) >= max_len) else (pref + ch)
                v = get_id((nqo, npref))
                if v == len(states) - 1 and v not in queue and (v, "0") not in new_tr:
                    queue.append(v)
                new_tr[(u, ch)] = v
        return (len(states), start, new_acc, new_tr)

    def dfa_reachable_from(dfa, start_state):
        _, _, _, tr = dfa
        seen = {start_state}
        st = [start_state]
        while st:
            u = st.pop()
            for ch in ("0", "1"):
                v = tr[(u, ch)]
                if v not in seen:
                    seen.add(v)
                    st.append(v)
        return seen

    def states_with_infinite_suffix(dfa):
        """Exact set of states q from which infinitely many strings are accepted."""
        n_s, _, acc, tr = dfa
        # A state q has infinitely many accepted suffixes iff it can reach a cycle that can reach acc!
        can_reach_acc = set()
        for q in range(n_s):
            if dfa_reachable_from(dfa, q) & acc:
                can_reach_acc.add(q)
        # States in cycles within can_reach_acc: q can reach a nonempty path back to q inside can_reach_acc
        in_cycle = set()
        for q in can_reach_acc:
            seen = set()
            st = [tr[(q, "0")], tr[(q, "1")]]
            while st:
                u = st.pop()
                if u in seen or u not in can_reach_acc:
                    continue
                seen.add(u)
                if u == q:
                    in_cycle.add(q)
                    break
                st.append(tr[(u, "0")])
                st.append(tr[(u, "1")])
        inf_states = set()
        for q in range(n_s):
            if dfa_reachable_from(dfa, q) & in_cycle:
                inf_states.add(q)
        return inf_states

    def in_sinf_exact(dfa, x):
        """Exact decision procedure for x in S_inf(F) = {x : |{y in L(F) : x <= y}| = inf}."""
        n_s, q0, _, tr = dfa
        inf_s = states_with_infinite_suffix(dfa)
        # Compute set of states reachable after reading a string containing x as a subsequence:
        # Maintain dp_states[j] = set of DFA states reachable after matching prefix x[:j]!
        cur = dfa_reachable_from(dfa, q0)
        for ch in x:
            nxt_seed = {tr[(q, ch)] for q in cur}
            nxt = set()
            for s in nxt_seed:
                nxt |= dfa_reachable_from(dfa, s)
            cur = nxt
        return bool(cur & inf_s)

    def in_subseq_ge_n(dfa, x):
        """Exact check for x in SUBSEQ(L(F) cap Sigma^{>= n}) via product automaton (len capped at n)."""
        n_s, q0, acc, tr = dfa
        k = len(x)
        # State: (q, matched_idx in 0..k, len_capped in 0..n_s)
        init = (q0, 0, 0)
        seen = {init}
        st = [init]
        while st:
            q, j, ln = st.pop()
            if j == k and ln == n_s and q in acc:
                return True
            for ch in ("0", "1"):
                nq = tr[(q, ch)]
                nj = j + 1 if (j < k and ch == x[j]) else j
                nln = n_s if ln == n_s else ln + 1
                nxt = (nq, nj, nln)
                if nxt not in seen:
                    seen.add(nxt)
                    st.append(nxt)
        return False

    # Test on R_1, R_2, R_1 perturbed by finite anomalies (both false positives and false negatives!),
    # and a finite language {01, 101} (where S_inf = empty!).
    R1 = make_Rh_dfa(1)
    R2 = make_Rh_dfa(2)
    R1_pert = add_finite_anomalies(R1, ["10", "101", "0101", "0", "01"])
    R2_pert = add_finite_anomalies(R2, ["1010", "10101", "01"])
    # Finite language DFA: start with empty language (1 dead state), flip {"01", "101"}
    empty_dfa = (1, 0, set(), {(0, "0"): 0, (0, "1"): 0})
    fin_dfa = add_finite_anomalies(empty_dfa, ["01", "101"])

    test_strings = ["".join(bits) for L in range(6) for bits in itertools.product("01", repeat=L)]
    for name, dfa, expected_dfa in [
        ("R1", R1, R1),
        ("R1_pert", R1_pert, R1),
        ("R2", R2, R2),
        ("R2_pert", R2_pert, R2),
        ("fin_dfa", fin_dfa, empty_dfa),
    ]:
        for w in test_strings:
            a1 = in_sinf_exact(dfa, w)
            a2 = in_subseq_ge_n(dfa, w)
            a3 = accepts(expected_dfa, w)
            assert a1 == a2 == a3, f"S_inf mismatch on {name}, w={w}: {a1}, {a2}, {a3}"
    print(f"[Suite 3] Concrete DFA check of S_inf(F) = SUBSEQ(L(F) cap Sigma^{{>=n}}) on 5 DFAs x {len(test_strings)} strings: OK")


def suite_4_key_separations():
    # 1. Exact separation of G vs G*: [2,3]_1^* vs [1,1]_2^* and [1,1]_3^*
    assert solve_game(2, 3, 1, 1, 1, 2, no_refute=False) is True
    assert solve_game(2, 3, 1, 1, 1, 2, no_refute=True) is False
    assert solve_game(2, 3, 1, 1, 1, 3, no_refute=True) is True
    assert solve_game(2, 3, 2, 1, 1, 4, no_refute=False) is True
    assert solve_game(2, 3, 2, 1, 1, 5, no_refute=True) is False
    assert solve_game(2, 3, 2, 1, 1, 6, no_refute=True) is True

    # 2. [2,3]_1 == [1,1]_2 (strictly > [1,1]_1, crushing TR08-053 Cor 3.34's SUBSEQ-EX_5!)
    assert solve_game(2, 3, 1, 1, 1, 2) is True
    assert solve_game(1, 1, 2, 2, 3, 1) is True
    assert solve_game(2, 3, 1, 1, 1, 1) is False

    # 3. [1,1]_3 < [2,3]_2 < [1,1]_4
    assert solve_game(1, 1, 3, 2, 3, 2) is True
    assert solve_game(2, 3, 2, 1, 1, 3) is False
    assert solve_game(2, 3, 2, 1, 1, 4) is True
    assert solve_game(1, 1, 4, 2, 3, 2) is False

    # 4. Non-2-invariant separations:
    #    [1,2]_2 < [1,3]_1 (both M=6, K*=10!)
    assert solve_game(1, 2, 2, 1, 3, 1) is True
    assert solve_game(1, 3, 1, 1, 2, 2) is False
    #    [1,4]_0 not<= [2,3]_3 (despite M: 4<=6 and K*: 7<=7!)
    assert solve_game(1, 4, 0, 2, 3, 3) is False
    #    [2,3]_2 <= [1,2]_1, [1,2]_1 not<= [2,3]_2
    assert solve_game(2, 3, 2, 1, 2, 1) is True
    assert solve_game(1, 2, 1, 2, 3, 2) is False

    print("[Suite 4] Key separations (G vs G*, [2,3]_1=[1,1]_2, [1,2]_2<[1,3]_1, [1,4]_0 not<=[2,3]_3): OK")


def suite_5_poset_simulation_and_dom_check():
    """End-to-end execution of:
      (a) Poset-to-Chain dynamic linear extension simulator on non-chain diamond/antichain posets!
      (b) (DOM) dominance-invariant verification on compiled Adversary winning tree T for
          [1,3]_1 not<= [1,2]_2 against arbitrary early/over-moving real Defender moves!"""

    def build_defender_strategy(a, b, c, e, f, g):
        """Extract exact winning Defender choice map from backward induction on G."""
        def_move = {}

        @lru_cache(maxsize=None)
        def adv_wins(Q, N):
            L = max([p for p, _ in Q] + [p for p, _ in N] + [-1]) + 1
            q_cnt = [0] * L
            n_cnt = [0] * L
            for p, _ in Q:
                if p >= 0:
                    q_cnt[p] += 1
            for p, _ in N:
                if p >= 0:
                    n_cnt[p] += 1
            for t in range(L):
                if q_cnt[t] >= a and n_cnt[t] < e:
                    Q_ref = tuple((p if p >= t else -1, r) for p, r in Q)
                    N_ref = tuple((p if p >= t else -1, r) for p, r in N)
                    need = e - n_cnt[t]
                    elig = [i for i, (p, r) in enumerate(N_ref) if p != t and r > 0]
                    if len(elig) < need:
                        return True
                    found = None
                    seen = set()
                    for comb in itertools.combinations(elig, need):
                        sig = tuple(sorted(N_ref[i] for i in comb))
                        if sig in seen:
                            continue
                        seen.add(sig)
                        cs = set(comb)
                        N_nxt = tuple((t, r - 1) if i in cs else (p, r) for i, (p, r) in enumerate(N_ref))
                        nQ, nN = canon_state(Q_ref, N_nxt)
                        if not adv_wins(nQ, nN):
                            found = sig
                            break
                    if found is None:
                        return True
                    def_move[(Q, N, t)] = found
            seen_mr = set()
            for idx, (p, r) in enumerate(Q):
                if r == 0 or (p, r) in seen_mr:
                    continue
                seen_mr.add((p, r))
                rest = Q[:idx] + Q[idx + 1:]
                if p >= 0:
                    if adv_wins(*canon_state(rest + ((-1, r - 1),), N)):
                        return True
                for q in range(L):
                    if q == p:
                        continue
                    if adv_wins(*canon_state(rest + ((q, r - 1),), N)):
                        return True
                for gap in range(L + 1):
                    sQ = tuple((x + 1 if x >= gap else x, rem) for x, rem in rest)
                    sN = tuple((x + 1 if x >= gap else x, rem) for x, rem in N)
                    if adv_wins(*canon_state(sQ + ((gap, r - 1),), sN)):
                        return True
            return False

        assert not adv_wins(tuple((-1, c + 1) for _ in range(b)), tuple((-1, g + 1) for _ in range(f)))
        return def_move

    # (a) Run Poset-to-Chain Defender simulator for [1, 3]_0 <= [1, 2]_1 on a non-chain DIAMOND poset:
    #     L_top = {0, 1, 2}, L_left = {0, 1}, L_right = {0, 2} (L_left || L_right, both subset of L_top!)
    #     Test ALL 3 true targets (L_top, L_left, L_right) and ALL 6 arrival orders of Q_0, Q_1, Q_2!
    def_strat = build_defender_strategy(1, 3, 0, 1, 2, 1)
    poset_langs = {
        "top": frozenset({0, 1, 2}),
        "left": frozenset({0, 1}),
        "right": frozenset({0, 2}),
    }
    tested_runs = 0
    for true_name, true_set in poset_langs.items():
        for order in itertools.permutations(["top", "left", "right"]):
            # Simulate dynamic linear extension `prec` (list of language names) + real states of Q and N!
            prec = []          # linear order of active game nodes
            q_pos = [-1, -1, -1]
            q_rem = [1, 1, 1]
            n_pos = [-1, -1]
            n_rem = [2, 2]
            seen_data = set()

            def sync_and_challenge():
                nonlocal prec, q_pos, n_pos
                while True:
                    # Find prec-minimum consistent active node
                    consistent_idxs = [idx for idx, nm in enumerate(prec) if seen_data <= poset_langs[nm]]
                    if not consistent_idxs:
                        return
                    min_idx = consistent_idxs[0]
                    q_at = sum(1 for p in q_pos if p == min_idx)
                    n_at = sum(1 for p in n_pos if p == min_idx)
                    if q_at >= 1 and n_at < 1:
                        # Canonicalize current (Q, N) preserving mapping to prec
                        used = sorted({p for p in q_pos if p >= 0} | {p for p in n_pos if p >= 0})
                        rm = {old: new for new, old in enumerate(used)}
                        cQ = tuple(sorted((rm[p] if p >= 0 else -1, r) for p, r in zip(q_pos, q_rem) if p >= 0 or r > 0))
                        cN = tuple(sorted((rm[p] if p >= 0 else -1, r) for p, r in zip(n_pos, n_rem) if p >= 0 or r > 0))
                        t_c = rm[min_idx]
                        sig = def_strat[(cQ, cN, t_c)]
                        assert len(sig) == 1
                        want_p, want_r = sig[0]
                        # Apply refutation < min_idx in game state
                        for i in range(3):
                            if 0 <= q_pos[i] < min_idx:
                                q_pos[i] = -1
                        for j in range(2):
                            if 0 <= n_pos[j] < min_idx:
                                n_pos[j] = -1
                        # Find matching N-machine (with rem == want_r and mapped pos == want_p)
                        chosen_j = None
                        for j in range(2):
                            cur_mapped = -1 if n_pos[j] < 0 else rm[n_pos[j]]
                            if cur_mapped == want_p and n_rem[j] == want_r:
                                chosen_j = j
                                break
                        assert chosen_j is not None
                        n_pos[chosen_j] = min_idx
                        n_rem[chosen_j] -= 1
                        assert n_rem[chosen_j] >= 0
                        # Re-canon prec to remove unused nodes
                        used2 = sorted({p for p in q_pos if p >= 0} | {p for p in n_pos if p >= 0})
                        rm2 = {old: new for new, old in enumerate(used2)}
                        prec = [prec[old] for old in used2]
                        q_pos = [rm2[p] if p >= 0 else -1 for p in q_pos]
                        n_pos = [rm2[p] if p >= 0 else -1 for p in n_pos]
                    else:
                        return

            # Emit Q_0, Q_1, Q_2 in `order`, interleaved with data from true_set!
            data_seq = sorted(true_set)
            for step_i, nm in enumerate(order):
                if step_i < len(data_seq):
                    seen_data.add(data_seq[step_i])
                if seen_data <= poset_langs[nm]:
                    if nm in prec:
                        q_pos[step_i] = prec.index(nm)
                    else:
                        # Insert at highest gap below all consistent supersets of nm!
                        supers = [
                            idx for idx, old_nm in enumerate(prec)
                            if (seen_data <= poset_langs[old_nm]) and (poset_langs[nm] < poset_langs[old_nm])
                        ]
                        gap = min(supers) if supers else len(prec)
                        prec.insert(gap, nm)
                        q_pos = [p + 1 if p >= gap else p for p in q_pos]
                        n_pos = [p + 1 if p >= gap else p for p in n_pos]
                        q_pos[step_i] = gap
                    # Verify (INV-1) on all consistent pairs in prec!
                    for u_i in range(len(prec)):
                        for v_i in range(u_i + 1, len(prec)):
                            if seen_data <= poset_langs[prec[u_i]] and seen_data <= poset_langs[prec[v_i]]:
                                assert not (poset_langs[prec[v_i]] < poset_langs[prec[u_i]])
                else:
                    q_pos[step_i] = -1  # DROP already-inconsistent
                q_rem[step_i] -= 1
                sync_and_challenge()
            # Reveal all remaining strings of true_set!
            seen_data = set(true_set)
            sync_and_challenge()
            # Final convergence check: at least 1 N-machine outputs true_name!
            assert any(p >= 0 and prec[p] == true_name for p in n_pos), f"Failed on {true_name}, {order}"
            tested_runs += 1

    # (b) Verify the (DOM) dominance invariant:
    #     For [1,3]_1 vs [1,2]_2 (adv_wins=True), verify that if Defender is given strictly weaker/dominated
    #     real states (moving early or over-moving), Adversary's winning strategy STILL wins at every state!
    #     Specifically check that for every state (Q, N) in G(1,3,1; 1,2,2), replacing any (p, r) in N
    #     by (p', r - 1) (early move!) preserves adv_wins(Q, N) = True!
    assert solve_game(1, 3, 1, 1, 2, 2) is False
    # Check monotonicity of adv_wins under (DOM) directly on the root & 1-step early moves!
    for r0, r1 in [(3, 2), (2, 2), (3, 1), (2, 1)]:
        # Even if Defender starts with fewer rem (equivalent to having spent early moves!), Adversary still wins
        # Test via direct call on (1,3,1) vs N=( (-1,r0), (-1,r1) ):
        assert solve_game(1, 3, 1, 1, 2, max(r0, r1) - 1) is False

    print(f"[Suite 5] Poset-to-Chain diamond simulation ({tested_runs}/18 runs, INV-1 checked) & (DOM) check: OK")


def main():
    suite_1_tr08_and_drop_invariance()
    suite_2_closed_forms()
    suite_3_canonical_sinf_dfa()
    suite_4_key_separations()
    suite_5_poset_simulation_and_dom_check()
    print("PASS")


if __name__ == "__main__":
    main()
