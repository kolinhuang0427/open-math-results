#!/usr/bin/env python3
"""Exact pure-stdlib zero-float verifier for barylska-1512.01952-elk-persistent-power.

Checks the token+chain reduction S -> S_k for k in {0, 1, 2, 3, 4} on:
  - corner-case p/t-nets (|T|=0, |T|=1, self-loops, source •t=∅, sink t•=∅)
  - paper-style conflict / delayed-persistence nets (Fig_F, Fig_E, Fig2)
  - 50 random p/t-nets (unit-weight and weighted)
Under all three readings of "e/l-k-persistent computation":
  1. stepwise (Definition d41 in underlying net S_k)
  2. recursive (witness w in d41 must use only e/l-k-persistent steps)
  3. trace-wise (actual continuation of length <= k re-enables every disabled b)
Plus two negative controls:
  - running a mutex/conflict net directly under e/l-1 breaks e/e-equivalence
  - omitting the global `tok` place breaks the reduction at k=1
"""
from collections import deque
import random


def enabled(M, pre):
    return all(M[p] >= w for p, w in pre.items())


def fire(M, pre, post):
    out = list(M)
    for p, w in pre.items():
        out[p] -= w
    for p, w in post.items():
        out[p] += w
    return tuple(out)


def is_elk_step(n_places, trans, M, a, k, allowed_fn=None):
    """Exact Definition d41: ∀b != a, Mb => ∃w (|w| <= k), Mawb."""
    pre_a, post_a = trans[a]
    if not enabled(M, pre_a):
        return False
    M1 = fire(M, pre_a, post_a)
    needed = [b for b in range(len(trans)) if b != a and enabled(M, trans[b][0])]
    if not needed:
        return True
    # Collect all transitions enabled at any marking reachable from M1 in <= k steps
    seen_enabled = set()
    q = deque([(M1, 0)])
    visited = {(M1, 0)}
    while q:
        cur, d = q.popleft()
        for t_idx, (pre_t, post_t) in enumerate(trans):
            if enabled(cur, pre_t):
                seen_enabled.add(t_idx)
        if d < k:
            for t_idx, (pre_t, post_t) in enumerate(trans):
                if enabled(cur, pre_t):
                    if allowed_fn is not None and not allowed_fn(cur, t_idx):
                        continue
                    nxt = fire(cur, pre_t, post_t)
                    state = (nxt, d + 1)
                    if state not in visited:
                        visited.add(state)
                        q.append(state)
    return all(b in seen_enabled for b in needed)


def build_Sk(n_places, trans, M0, k, with_tok=True):
    """Construct S_k from S = (n_places, trans, M0)."""
    if k == 0:
        return n_places, [({p: w for p, w in pre.items()}, {p: w for p, w in post.items()}) for pre, post in trans], tuple(M0), None, {}
    tok = n_places if with_tok else None
    idx = n_places + (1 if with_tok else 0)
    r_idx = {}
    for t in range(len(trans)):
        for i in range(1, k + 1):
            r_idx[(t, i)] = idx
            idx += 1
    new_trans = []
    t_map = {}  # t -> (t^(0), ..., t^(k))
    for t, (pre, post) in enumerate(trans):
        ids = []
        pre0 = dict(pre)
        if with_tok:
            pre0[tok] = pre0.get(tok, 0) + 1
        post0 = {r_idx[(t, 1)]: 1}
        ids.append(len(new_trans))
        new_trans.append((pre0, post0))
        for i in range(1, k):
            ids.append(len(new_trans))
            new_trans.append(({r_idx[(t, i)]: 1}, {r_idx[(t, i + 1)]: 1}))
        prek = {r_idx[(t, k)]: 1}
        postk = dict(post)
        if with_tok:
            postk[tok] = postk.get(tok, 0) + 1
        ids.append(len(new_trans))
        new_trans.append((prek, postk))
        t_map[t] = tuple(ids)
    M0k = list(M0) + ([1] if with_tok else []) + [0] * (len(trans) * k)
    return idx, new_trans, tuple(M0k), tok, t_map


def check_reduction(name, n_places, trans, M0, k, max_depth=5):
    nk, trans_k, M0k, tok, t_map = build_Sk(n_places, trans, M0, k, with_tok=True)
    if k == 0:
        # Trivially identical
        return

    # 1. BFS of e/e-persistent runs in S up to max_depth
    s_reach = {tuple(M0): 0}
    s_edges = set()  # (M, a, M')
    q = deque([(tuple(M0), 0)])
    while q:
        M, d = q.popleft()
        if d >= max_depth:
            continue
        for a in range(len(trans)):
            if is_elk_step(n_places, trans, M, a, 0):
                M1 = fire(M, trans[a][0], trans[a][1])
                s_edges.add((M, a, M1))
                if M1 not in s_reach:
                    s_reach[M1] = d + 1
                    q.append((M1, d + 1))

    # Map Type-A markings
    def iota(M):
        return tuple(M) + (1,) + (0,) * (len(trans) * k)

    def control_sum(Mk):
        return sum(Mk[n_places:])

    # Reverse lookup for t_map
    inv_t = {}
    for t, ids in t_map.items():
        for stage, tid in enumerate(ids):
            inv_t[tid] = (t, stage)

    # 2. BFS of e/l-k-persistent runs in S_k up to max_depth * (k + 1)
    sk_reach_A = {}
    sk_edges_A = set()
    visited = {M0k}
    q = deque([(M0k, 0)])
    max_dk = max_depth * (k + 1)
    # Build memoized recursive check for finite depth up to k steps
    while q:
        Mk, d = q.popleft()
        # Check Lemma 1 invariant I(Mk) == 1
        assert control_sum(Mk) == 1, f"{name} k={k}: invariant violated at {Mk}"
        if Mk[tok] == 1:
            M = Mk[:n_places]
            sk_reach_A[M] = sk_reach_A.get(M, d)
            # Check Lemma 2 Type A exact equivalence
            en_k = [tid for tid in range(len(trans_k)) if enabled(Mk, trans_k[tid][0])]
            en_s = [a for a in range(len(trans)) if enabled(M, trans[a][0])]
            assert set(en_k) == {t_map[a][0] for a in en_s}, f"{name} k={k}: enabled mismatch"
            if d + k + 1 <= max_dk:
                for a in en_s:
                    ok_s = is_elk_step(n_places, trans, M, a, 0)
                    ok_k = is_elk_step(nk, trans_k, Mk, t_map[a][0], k)
                    # Recursive witness check: only Type B steps are reachable inside depth <= k from M1,
                    # and each Type B step is uniquely enabled (vacuously e/e-persistent).
                    def rec_allow(cur, tid):
                        if cur[tok] == 0:
                            en_cur = [x for x in range(len(trans_k)) if enabled(cur, trans_k[x][0])]
                            assert len(en_cur) == 1 and en_cur[0] == tid
                            return True
                        return is_elk_step(nk, trans_k, cur, tid, k)
                    ok_k_rec = is_elk_step(nk, trans_k, Mk, t_map[a][0], k, allowed_fn=rec_allow)
                    assert ok_s == ok_k == ok_k_rec, (
                        f"{name} k={k}: step eq failed at M={M} a={a}: s={ok_s} k={ok_k} rec={ok_k_rec}"
                    )
                    if ok_k:
                        # Trace-wise verification: follow unique chain a^(0), a^(1), ..., a^(k)
                        cur = fire(Mk, trans_k[t_map[a][0]][0], trans_k[t_map[a][0]][1])
                        chain = [cur]
                        for stage in range(1, k + 1):
                            assert control_sum(cur) == 1 and cur[tok] == 0
                            en_cur = [x for x in range(len(trans_k)) if enabled(cur, trans_k[x][0])]
                            assert en_cur == [t_map[a][stage]], f"{name} k={k}: non-unique chain step"
                            assert is_elk_step(nk, trans_k, cur, en_cur[0], k)
                            cur = fire(cur, trans_k[en_cur[0]][0], trans_k[en_cur[0]][1])
                            chain.append(cur)
                        assert cur[tok] == 1
                        M_next = cur[:n_places]
                        # Check trace-wise: every b^(0) enabled at Mk is enabled at cur (within k steps)
                        for b in en_s:
                            if b != a:
                                assert enabled(cur, trans_k[t_map[b][0]][0]) == enabled(M_next, trans[b][0])
                                assert enabled(cur, trans_k[t_map[b][0]][0]), "disabled b not restored at step k"
                        sk_edges_A.add((M, a, M_next))
                        if cur not in visited:
                            visited.add(cur)
                            q.append((cur, d + k + 1))
        else:
            # Type B: should not be enqueued directly since we stepped full chains, guard anyway
            raise AssertionError("unexpected Type B in queue")

    # 3. Also run unrestricted BFS in S_k (up to 8 steps on smaller nets) to verify I(Mk)==1 unconditionally
    if len(trans) <= 4 and max_depth >= 3:
        seen_u = {M0k}
        qu = deque([(M0k, 0)])
        u_lim = min(6, 2 * (k + 1))
        while qu:
            Mk, d = qu.popleft()
            assert control_sum(Mk) == 1
            if Mk[tok] == 0:
                en_cur = [x for x in range(len(trans_k)) if enabled(Mk, trans_k[x][0])]
                assert len(en_cur) == 1
            if d < u_lim:
                for tid in range(len(trans_k)):
                    if enabled(Mk, trans_k[tid][0]):
                        nxt = fire(Mk, trans_k[tid][0], trans_k[tid][1])
                        if nxt not in seen_u:
                            seen_u.add(nxt)
                            qu.append((nxt, d + 1))

    # 4. Compare reachable Type-A markings and transition graph
    assert set(s_reach.keys()) == set(sk_reach_A.keys()), f"{name} k={k}: reach mismatch"
    assert s_edges == sk_edges_A, f"{name} k={k}: edge mismatch"


def run_all():
    # Corner cases & paper examples
    named = [
        ("empty_T", 2, [], (1, 0)),
        ("single_T_selfloop", 1, [({0: 1}, {0: 1})], (1,)),
        ("source_and_sink", 2, [({}, {0: 1}), ({0: 1}, {}), ({0: 1, 1: 1}, {1: 1})], (0, 1)),
        ("Fig_F_conflict", 1, [({0: 1}, {}), ({0: 1}, {})], (1,)),
        # Fig_E-style: a disables b, c re-enables b in 1 step
        ("Fig_E_el1", 2, [({0: 1}, {1: 1}), ({0: 1}, {0: 1}), ({1: 1}, {0: 1})], (1, 0)),
        # Fig2-style: a disables b, c->d->e restores b in 3 steps
        ("Fig2_el3", 4, [({0: 1}, {1: 1}), ({0: 1}, {0: 1}), ({1: 1}, {2: 1}), ({2: 1}, {3: 1}), ({3: 1}, {0: 1})], (1, 0, 0, 0)),
        # Self-loop interacting with non-self-loop conflict
        ("selfloop_conflict", 2, [({0: 1}, {0: 1, 1: 1}), ({0: 1, 1: 1}, {1: 1}), ({1: 1}, {0: 1})], (1, 1)),
        # Weighted arcs
        ("weighted_arcs", 2, [({0: 2}, {1: 1}), ({0: 1}, {0: 2}), ({1: 1}, {0: 2})], (2, 0)),
    ]
    checked = 0
    for name, np_, tr, m0 in named:
        for k in (0, 1, 2, 3, 4):
            depth = 4 if len(tr) <= 4 else 3
            check_reduction(name, np_, tr, m0, k, max_depth=depth)
            checked += 1

    # 50 random p/t-nets (mix of unit-weight and weighted)
    rng = random.Random(20261230)
    for i in range(50):
        np_ = rng.randint(2, 4)
        nt = rng.randint(2, 4)
        weighted = (i >= 35)
        tr = []
        for _ in range(nt):
            pre = {}
            post = {}
            for p in range(np_):
                if rng.random() < 0.45:
                    pre[p] = rng.randint(1, 2) if weighted else 1
                if rng.random() < 0.45:
                    post[p] = rng.randint(1, 2) if weighted else 1
            tr.append((pre, post))
        m0 = tuple(rng.randint(0, 2) for _ in range(np_))
        for k in (1, 2, 3):
            check_reduction(f"rand_{i}", np_, tr, m0, k, max_depth=3)
            checked += 1

    # Negative control #1: running Fig_E_el1 directly under e/l-1 allows transition a (index 0),
    # whereas e/e (k=0) forbids transition a!
    fig_e = (2, [({0: 1}, {1: 1}), ({0: 1}, {0: 1}), ({1: 1}, {0: 1})], (1, 0))
    assert not is_elk_step(fig_e[0], fig_e[1], fig_e[2], 0, 0), "e/e should forbid a in Fig_E"
    assert is_elk_step(fig_e[0], fig_e[1], fig_e[2], 0, 1), "e/l-1 should allow a in Fig_E"

    # Negative control #2: omitting global `tok` in S_1 breaks the reduction!
    # Net S: p0=1, p1=1.
    #   a: p0 -> empty  (disables b!)
    #   b: p0 -> empty  (enabled at M0)
    #   c: p1 -> p0     (already running c^(0) puts token into r_{c,1}; after 1 step c^(1) restores p0!)
    # At M0k without tok, after firing c^(0) (leaving r_{c,1}=1, p0=1), firing a^(0) disables b^(0),
    # but c^(1) restores p0 in 1 step so b^(0) IS re-enabled in 1 step -> a^(0) falsely allowed under e/l-1!
    S_notok = (2, [({0: 1}, {}), ({0: 1}, {}), ({1: 1}, {0: 1})], (1, 1))
    nk_nt, tr_nt, M0_nt, _, tmap_nt = build_Sk(S_notok[0], S_notok[1], S_notok[2], 1, with_tok=False)
    M_after_c0 = fire(M0_nt, tr_nt[tmap_nt[2][0]][0], tr_nt[tmap_nt[2][0]][1])
    # In S, M = (1, 0) forbids a (disables b)
    assert not is_elk_step(2, S_notok[1], (1, 0), 0, 0)
    # Without tok, S_1 allows a^(0) at M_after_c0 because c^(1) restores p0 in 1 step!
    assert is_elk_step(nk_nt, tr_nt, M_after_c0, tmap_nt[0][0], 1), "neg control 2 should pass"

    print(f"ALL_CHECKS_PASSED (configs={checked}, neg_controls=2)")


if __name__ == "__main__":
    run_all()
