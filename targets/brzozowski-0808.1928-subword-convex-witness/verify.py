"""Exact-arithmetic, zero-float verifier for brzozowski-0808.1928-subword-convex-witness.

Checks:
1. Exact unary lower-bound witnesses (a^{n-1}, a^n, a^{2n-1}) for n = 2..15.
2. Exact Lemma 1 (subword-closure witness bound |w'| <= n) and Lemma 1 state-counting
   property on exhaustive n = 2 all-alphabet DFAs and random DFAs (n = 3..6).
3. Exact Theorem bound |w| <= max(2n-1, 3n-4) < 3n-2, plus Case 1 / Case 2 proof
   invariants (distinctness of x_2..x_k z_k in Q', v_{y_1} != eps, v_{y_i} = y_i,
   and exact Case 2 sub-bound |w| <= 3n - 4), plus a standalone unit test of the
   Case 2 canonical factorization on a constructed run with |w| = 7 >= 2*3 (since
   globally minimal Case 2 DFAs with |w| >= 2m did not arise at small n).
4. Exhaustive all-alphabet verification for n = 2 (all 15 nonempty subsets of the
   4 functions {0,1}->{0,1}, verifying max minimal witness length == 3 == 2*2 - 1).
5. Exact Z3 proof (if z3 is installed) over arbitrary alphabets (distinct letter
   per position of w) that no subword-minimal witness of length W exists for:
   - (n=2, W=4) with |v| <= 2,
   - (n=3, W=6) and (n=3, W=7) with |v| <= 3,
   - (n=4, W=8), (n=4, W=9), and (n=4, W=10) with |v| <= 4.
"""

from collections import deque
import itertools
import random


def is_subword(u, v):
    it = iter(v)
    return all(ch in it for ch in u)


def run_dfa(delta, q0, word):
    q = q0
    for c in word:
        q = delta[c][q]
    return q


def min_subword_convex_witness(n, delta, q0, accept):
    alpha = len(delta)
    start = (q0, q0, q0)
    parent = {start: None}
    q = deque([start])
    while q:
        st = q.popleft()
        qu, qv, qw = st
        if accept[qu] and (not accept[qv]) and accept[qw]:
            u, v, w = [], [], []
            cur = st
            while parent[cur] is not None:
                prev, c, mode = parent[cur]
                w.append(c)
                if mode >= 1:
                    v.append(c)
                if mode >= 2:
                    u.append(c)
                cur = prev
            return tuple(reversed(u)), tuple(reversed(v)), tuple(reversed(w))
        for c in range(alpha):
            nq = (delta[c][qu], delta[c][qv], delta[c][qw])
            for mode, nxt in (
                (0, (qu, qv, nq[2])),
                (1, (qu, nq[1], nq[2])),
                (2, nq),
            ):
                if nxt not in parent:
                    parent[nxt] = (st, c, mode)
                    q.append(nxt)
    return None


def min_subword_closed_witness(n, delta, q0, accept, target_w=None):
    # If target_w is None, find globally shortest (v, w) with v <= w, w in L, v not in L.
    # Otherwise, find shortest (v', w') with v' <= w' <= target_w, w' in L, v' not in L.
    alpha = len(delta)
    if target_w is not None:
        m = len(target_w)
        best = None
        for wlen in range(m + 1):
            for wpos in itertools.combinations(range(m), wlen):
                w = tuple(target_w[i] for i in wpos)
                if not accept[run_dfa(delta, q0, w)]:
                    continue
                for vlen in range(wlen + 1):
                    for vpos in itertools.combinations(wpos, vlen):
                        v = tuple(target_w[i] for i in vpos)
                        if not accept[run_dfa(delta, q0, v)]:
                            return v, w
        return best
    start = (q0, q0)
    parent = {start: None}
    q = deque([start])
    while q:
        st = q.popleft()
        qv, qw = st
        if (not accept[qv]) and accept[qw]:
            v, w = [], []
            cur = st
            while parent[cur] is not None:
                prev, c, mode = parent[cur]
                w.append(c)
                if mode == 1:
                    v.append(c)
                cur = prev
            return tuple(reversed(v)), tuple(reversed(w))
        for c in range(alpha):
            nqv, nqw = delta[c][qv], delta[c][qw]
            for mode, nxt in ((0, (qv, nqw)), (1, (nqv, nqw))):
                if nxt not in parent:
                    parent[nxt] = (st, c, mode)
                    q.append(nxt)
    return None


def coaccessible_and_dead(n, delta, accept):
    alpha = len(delta)
    rev = [[] for _ in range(n)]
    for c in range(alpha):
        for p in range(n):
            rev[delta[c][p]].append(p)
    co = set(i for i in range(n) if accept[i])
    q = deque(co)
    while q:
        u = q.popleft()
        for p in rev[u]:
            if p not in co:
                co.add(p)
                q.append(p)
    dead = set(range(n)) - co
    return co, dead


def shortest_to_accept(n, delta, start, accept):
    alpha = len(delta)
    parent = {start: None}
    q = deque([start])
    while q:
        u = q.popleft()
        if accept[u]:
            out = []
            cur = u
            while parent[cur] is not None:
                prev, c = parent[cur]
                out.append(c)
                cur = prev
            return tuple(reversed(out))
        for c in range(alpha):
            v = delta[c][u]
            if v not in parent:
                parent[v] = (u, c)
                q.append(v)
    return None


def subword_embedding_indices(u, w):
    res = []
    j = 0
    for ch in u:
        while j < len(w) and w[j] != ch:
            j += 1
        assert j < len(w), "u is not a subword of w"
        res.append(j)
        j += 1
    return res


def factor_case2_word(delta, q0, accept, w, m):
    """Canonical Case 2 factorization w = x_1 y_1 x_2 y_2 ... x_k y_k z_k."""
    states = [q0]
    for c in w:
        states.append(delta[c][states[-1]])
    seen = {states[0]: 0}
    j1 = None
    for idx in range(1, len(states)):
        if states[idx] in seen:
            i1 = seen[states[idx]]
            j1 = idx
            break
        seen[states[idx]] = idx
    assert j1 is not None and j1 <= m
    x1, y1, z = w[:i1], w[i1:j1], w[j1:]
    assert len(x1) + len(y1) <= m and len(y1) >= 1
    assert run_dfa(delta, q0, x1) == run_dfa(delta, q0, x1 + y1)
    q_cur = run_dfa(delta, q0, x1 + y1)
    xs, ys = [x1], [y1]
    spans = [(0, i1, i1, j1)]  # (x_start, x_end, y_start, y_end)
    offset = j1
    while True:
        zs = [q_cur]
        for c in z:
            zs.append(delta[c][zs[-1]])
        pos = {}
        for idx, st in enumerate(zs):
            pos.setdefault(st, []).append(idx)
        rep_i = None
        for idx, st in enumerate(zs):
            if len(pos[st]) >= 2:
                rep_i = idx
                rep_j = pos[st][-1]
                break
        if rep_i is None:
            zk = z
            zk_span = (offset, offset + len(zk))
            break
        xl = z[:rep_i]
        yl = z[rep_i:rep_j]
        z = z[rep_j:]
        q_cur = zs[rep_j]
        assert zs[rep_i] == zs[rep_j] and len(yl) >= 1
        xs.append(xl)
        ys.append(yl)
        spans.append((offset, offset + rep_i, offset + rep_i, offset + rep_j))
        offset += rep_j
    k = len(ys)
    assert k >= 2
    skel = tuple(c for x in xs[1:] for c in x) + zk
    assert len(skel) <= m - 1
    # Check distinctness of states along skel from run(x1+y1)
    sc = run_dfa(delta, q0, x1 + y1)
    sseen = {sc}
    for c in skel:
        sc = delta[c][sc]
        assert sc not in sseen
        sseen.add(sc)
    # Verify deletion of any subset (in particular y_1 and all y_l) preserves acceptance
    assert accept[run_dfa(delta, q0, xs[0] + skel)]
    w_noy1 = xs[0] + tuple(c for idx in range(1, k) for c in (xs[idx] + ys[idx])) + zk
    assert accept[run_dfa(delta, q0, w_noy1)]
    return xs, ys, zk, spans, zk_span


def check_proof_invariants(n, delta, q0, accept, u, v, w, stats=None):
    assert is_subword(u, v) and is_subword(v, w)
    assert accept[run_dfa(delta, q0, u)]
    assert not accept[run_dfa(delta, q0, v)]
    assert accept[run_dfa(delta, q0, w)]
    # Lemma 1 on complement DFA applied to (u, v)
    comp_acc = [1 - b for b in accept]
    if len(v) <= 10:
        res = min_subword_closed_witness(n, delta, q0, comp_acc, target_w=v)
        assert res is not None
        u1, v1 = res
        assert len(v1) <= n
        assert accept[run_dfa(delta, q0, u1)] and (not accept[run_dfa(delta, q0, v1)])
        assert is_subword(u1, v1) and is_subword(v1, v) and is_subword(v1, w)
        u, v = u1, v1
    else:
        assert len(v) <= n
    co, dead = coaccessible_and_dead(n, delta, accept)
    r = run_dfa(delta, q0, v)
    bound = 3 if n == 2 else 3 * n - 4
    assert len(w) <= bound < 3 * n - 2
    if r in co:
        if stats is not None:
            stats["case1"] += 1
        t = shortest_to_accept(n, delta, r, accept)
        assert t is not None and len(t) <= n - 1
        wstar = v + t
        assert is_subword(u, v) and is_subword(v, wstar)
        assert accept[run_dfa(delta, q0, wstar)]
        assert len(wstar) <= 2 * n - 1
        assert len(w) <= len(wstar)
    else:
        if stats is not None:
            stats["case2"] += 1
        assert r in dead
        m = len(co)
        assert 2 <= m <= n - 1
        # Verify entire run of w stays in co
        cur = q0
        assert cur in co
        for c in w:
            cur = delta[c][cur]
            assert cur in co
        if len(w) >= 2 * m:
            if stats is not None:
                stats["case2_long"] += 1
            xs, ys, zk, spans, _ = factor_case2_word(delta, q0, accept, w, m)
            k = len(ys)
            # Check Claims (a) and (b) for an embedding of v in w:
            # v_{y_1} != eps and v_{y_l} == y_l for all 2 <= l <= k.
            emb = set(subword_embedding_indices(v, w))
            vy1_len = sum(1 for p in range(spans[0][2], spans[0][3]) if p in emb)
            assert vy1_len >= 1, f"Claim (a) failed: v_y1 empty"
            for l_idx in range(1, k):
                ys_l, ye_l = spans[l_idx][2], spans[l_idx][3]
                assert all(p in emb for p in range(ys_l, ye_l)), f"Claim (b) failed at l={l_idx+1}"
            y2k_len = sum(len(y) for y in ys[1:])
            assert y2k_len <= len(v) - vy1_len <= len(v) - 1 <= n - 1
            assert len(w) <= (n - 1) + (n - 2) + (n - 1) == 3 * n - 4


def verify_case2_factorization_unit():
    # Standalone unit test exercising factor_case2_word on a run with |w| = 7 >= 2*m (m = 3).
    # Q' = {0, 1, 2}, dead = {3}, F = {2}.
    # a: 0->1, 1->0, 2->2, 3->3; b: 0->3, 1->2, 2->2, 3->3; c: 0->0, 1->1, 2->1, 3->3
    delta = [(1, 0, 2, 3), (3, 2, 2, 3), (0, 1, 1, 3)]
    accept = [0, 0, 1, 0]
    # w = (0->1->0) (1) (2->2->1->2) (eps) = a, a, a, b, b, c, b  (len 7 >= 6)
    w = (0, 0, 0, 1, 1, 2, 1)
    assert accept[run_dfa(delta, 0, w)]
    xs, ys, zk, spans, _ = factor_case2_word(delta, 0, accept, w, 3)
    assert xs == [(), (0,)]
    assert ys == [(0, 0), (1, 1, 2)]
    assert zk == (1,)
    assert len(spans) == 2
    print("[OK] Case 2 canonical factorization unit test passed (m=3, |w|=7, k=2).")


def verify_unary_lower_bound():
    for n in range(2, 16):
        delta = [tuple((i + 1) % n for i in range(n))]
        accept = [1 if i == n - 1 else 0 for i in range(n)]
        res = min_subword_convex_witness(n, delta, 0, accept)
        assert res is not None
        u, v, w = res
        assert len(u) == n - 1 and len(v) == n and len(w) == 2 * n - 1
        assert is_subword(u, v) and is_subword(v, w)
        assert accept[run_dfa(delta, 0, u)]
        assert not accept[run_dfa(delta, 0, v)]
        assert accept[run_dfa(delta, 0, w)]
        bound = 3 if n == 2 else 3 * n - 4
        assert len(w) <= bound < 3 * n - 2
    print("[OK] Unary lower bound (a^{n-1}, a^n, a^{2n-1}) verified for n = 2..15.")


def verify_exhaustive_n2():
    all_f2 = list(itertools.product(range(2), repeat=2))
    max_len = 0
    checked = 0
    for mask in range(1, 1 << 4):
        delta = [all_f2[i] for i in range(4) if (mask >> i) & 1]
        for fmask in (1, 2):
            acc = [(fmask >> i) & 1 for i in range(2)]
            res = min_subword_convex_witness(2, delta, 0, acc)
            if res is not None:
                u, v, w = res
                check_proof_invariants(2, delta, 0, acc, u, v, w)
                max_len = max(max_len, len(w))
                checked += 1
    assert max_len == 3
    print(f"[OK] Exhaustive all-alphabet n=2 check passed ({checked} non-convex DFAs, max |w| = {max_len} = 2*2-1 < 4).")


def verify_random_invariants():
    rng = random.Random(20261220)
    tested = 0
    stats = {"case1": 0, "case2": 0, "case2_long": 0}
    max_by_n = {}
    for n in (3, 4, 5, 6):
        max_by_n[n] = 0
        for trial in range(150):
            alpha = rng.choice([1, 2, 3, 4])
            delta = [tuple(rng.randrange(n) for _ in range(n)) for _ in range(alpha)]
            if trial % 4 == 0:
                # Force dead state n-1
                delta = [
                    tuple(rng.randrange(n) for _ in range(n - 1)) + (n - 1,)
                    for _ in range(alpha)
                ]
                acc = [rng.randrange(2) for _ in range(n - 1)] + [0]
            else:
                fm = rng.randrange(1, (1 << n) - 1)
                acc = [(fm >> i) & 1 for i in range(n)]
            res = min_subword_convex_witness(n, delta, 0, acc)
            if res is not None:
                u, v, w = res
                check_proof_invariants(n, delta, 0, acc, u, v, w, stats=stats)
                max_by_n[n] = max(max_by_n[n], len(w))
                tested += 1
    print(f"[OK] Random invariant checks passed ({tested} non-convex DFAs, stats={stats}, max |w| by n = {max_by_n}).")


def verify_z3_arbitrary_alphabet():
    try:
        import z3
    except ImportError:
        print("[SKIP] z3 not installed.")
        return

    def check_unsat(n, W, v_len_max):
        s = z3.Solver()
        s.set("timeout", 40000)
        T = [
            [[z3.Bool(f"T_{c}_{p}_{q}") for q in range(n)] for p in range(n)]
            for c in range(W)
        ]
        for c in range(W):
            for p in range(n):
                s.add(z3.PbEq([(T[c][p][q], 1) for q in range(n)], 1))
        acc = [z3.Bool(f"acc_{q}") for q in range(n)]
        full = (1 << W) - 1
        st = [None] * (1 << W)
        Lv = [None] * (1 << W)
        st[0] = [z3.BoolVal(q == 0) for q in range(n)]
        Lv[0] = acc[0]
        for mask in range(1, 1 << W):
            c = mask.bit_length() - 1
            prev = mask ^ (1 << c)
            cur = []
            for q in range(n):
                v = z3.Bool(f"s_{mask}_{q}")
                s.add(v == z3.Or([z3.And(st[prev][p], T[c][p][q]) for p in range(n)]))
                cur.append(v)
            st[mask] = cur
            lv = z3.Bool(f"L_{mask}")
            s.add(lv == z3.Or([z3.And(cur[q], acc[q]) for q in range(n)]))
            Lv[mask] = lv
        s.add(Lv[full])
        has_acc = [None] * (1 << W)
        has_bad = [None] * (1 << W)
        has_acc[0] = Lv[0]
        has_bad[0] = z3.BoolVal(False)
        for mask in range(1, 1 << W):
            preds = [mask ^ (1 << b) for b in range(W) if (mask >> b) & 1]
            ha = z3.Bool(f"ha_{mask}")
            s.add(ha == z3.Or([Lv[mask]] + [has_acc[p] for p in preds]))
            has_acc[mask] = ha
            hb = z3.Bool(f"hb_{mask}")
            s.add(
                hb
                == z3.Or(
                    [z3.And(z3.Not(Lv[mask]), has_acc[mask])]
                    + [has_bad[p] for p in preds]
                )
            )
            has_bad[mask] = hb
            if mask != full:
                s.add(z3.Not(z3.And(Lv[mask], z3.Or([has_bad[p] for p in preds]))))
        s.add(
            z3.Or(
                [
                    z3.And(z3.Not(Lv[m]), has_acc[m])
                    for m in range(1, 1 << W)
                    if m.bit_count() <= v_len_max
                ]
            )
        )
        res = s.check()
        assert res == z3.unsat, f"Expected unsat for n={n}, W={W}, got {res}"

    for n, W in [(2, 4), (3, 6), (3, 7), (4, 8), (4, 9), (4, 10)]:
        check_unsat(n, W, n)
        print(f"[OK] Z3 arbitrary-alphabet UNSAT verified: n={n}, W={W}, |v|<={n}.")


def verify_arithmetic_bound():
    for n in range(2, 1000):
        bound = 2 * n - 1 if n == 2 else 3 * n - 4
        assert max(2 * n - 1, 3 * n - 4) == bound
        assert bound <= 3 * n - 3 < 3 * n - 2
    print("[OK] Exact integer bound max(2n-1, 3n-4) <= 3n-3 < 3n-2 verified for n = 2..999.")


def main():
    verify_arithmetic_bound()
    verify_unary_lower_bound()
    verify_exhaustive_n2()
    verify_case2_factorization_unit()
    verify_random_invariants()
    verify_z3_arbitrary_alphabet()
    print("PASS")


if __name__ == "__main__":
    main()
