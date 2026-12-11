"""Exact-arithmetic mechanical verification for Sieling (1999) strong LTFBDD
exponential lower bound (targets/sieling-tr99-019-strong-ltfbdd-lb).

Uses only Python stdlib exact arithmetic (int, fractions.Fraction, itertools,
collections). Contains zero floating-point operations, zero complex numbers,
zero `/` division operators, zero `**` or `pow()`, and zero randomness.
"""

from collections import defaultdict
from fractions import Fraction
import itertools


def fdiv(num, den):
    """Exact Fraction division without `/` operator."""
    if isinstance(num, Fraction) and isinstance(den, Fraction):
        if den.numerator == 0:
            raise ZeroDivisionError("fraction division by zero")
        return Fraction(
            num.numerator * den.denominator,
            num.denominator * den.numerator,
        )
    if isinstance(num, int) and isinstance(den, int):
        return Fraction(num, den)
    return fdiv(Fraction(num), Fraction(den))


def gf2_rank(vectors):
    """Exact GF(2)-rank of a list of integer bitmasks."""
    basis = []
    for v in vectors:
        x = v
        for b in basis:
            if (x ^ b) < x:
                x ^= b
        if x:
            basis.append(x)
            basis.sort(reverse=True)
    return len(basis)


def gf2_in_span(vec, vectors):
    """Return True iff integer bitmask vec lies in the GF(2)-span of vectors."""
    return gf2_rank(list(vectors) + [vec]) == gf2_rank(vectors)


def dot_gf2(mask, x):
    return (mask & x).bit_count() & 1


class LinearBP:
    """
    Deterministic linear branching program on F_2^n allowing affine tests
    q_v(x) ^ c_v. Each internal node v maps to (mask, const, child0, child1).
    Each sink node maps to output bit in {0, 1}.
    """

    def __init__(self, n, source, internal, sinks):
        self.n = n
        self.source = source
        self.internal = dict(internal)
        self.sinks = dict(sinks)

    def eval_path(self, x):
        cur = self.source
        path = []
        while cur not in self.sinks:
            mask, const, c0, c1 = self.internal[cur]
            ans = dot_gf2(mask, x) ^ const
            nxt = c1 if ans else c0
            path.append((cur, mask, const, ans, nxt))
            cur = nxt
        return self.sinks[cur], path

    def truth_table(self):
        return [self.eval_path(x)[0] for x in range(1 << self.n)]

    def reachable_subgraph(self):
        vis = set()
        stack = [self.source]
        while stack:
            u = stack.pop()
            if u in vis:
                continue
            vis.add(u)
            if u in self.internal:
                _, _, c0, c1 = self.internal[u]
                stack.append(c0)
                stack.append(c1)
        new_int = {u: self.internal[u] for u in vis if u in self.internal}
        new_sinks = {u: self.sinks[u] for u in vis if u in self.sinks}
        return LinearBP(self.n, self.source, new_int, new_sinks)

    def normalize_homogeneous(self):
        """Eliminate affine constants c_v = 1 by swapping 0- and 1-edges."""
        new_int = {}
        for u, (m, c, c0, c1) in self.internal.items():
            if c == 1:
                new_int[u] = (m, 0, c1, c0)
            else:
                new_int[u] = (m, 0, c0, c1)
        return LinearBP(self.n, self.source, new_int, self.sinks)

    def check_semantic_strong(self):
        """Check linear independence along every computation path (all 2^n inputs)."""
        for x in range(1 << self.n):
            _, path = self.eval_path(x)
            masks = [m for (_, m, _, _, _) in path]
            if any(m == 0 for m in masks):
                return False
            if gf2_rank(masks) != len(masks):
                return False
        return True

    def check_syntactic_strong(self):
        """Check linear independence along EVERY directed path from source."""
        stack = [(self.source, [])]
        while stack:
            u, masks = stack.pop()
            if u in self.sinks:
                continue
            m, _, c0, c1 = self.internal[u]
            if m == 0 or gf2_in_span(m, masks):
                return False
            new_masks = masks + [m]
            stack.append((c0, new_masks))
            stack.append((c1, new_masks))
        return True

    def check_top_and_bottom_read_once(self):
        """Check GPT22 top-read-once (weakly read-once) and bottom-read-once."""
        adj = defaultdict(list)
        radj = defaultdict(list)
        for u, (_, _, c0, c1) in self.internal.items():
            adj[u].append(c0)
            adj[u].append(c1)
            radj[c0].append(u)
            radj[c1].append(u)

        def bfs(start, graph):
            seen = {start}
            q = [start]
            while q:
                x = q.pop()
                for y in graph[x]:
                    if y not in seen:
                        seen.add(y)
                        q.append(y)
            return seen

        top_ro = True
        bot_ro = True
        max_pre_dim = 0
        max_post_dim = 0
        for v, (mv, _, c0, c1) in self.internal.items():
            anc = bfs(v, radj) - {v}
            pre_vecs = [self.internal[u][0] for u in anc if u in self.internal]
            if gf2_in_span(mv, pre_vecs):
                top_ro = False
            d_pre = gf2_rank(pre_vecs)
            if d_pre > max_pre_dim:
                max_pre_dim = d_pre

            for ch in (c0, c1):
                desc = bfs(ch, adj)
                post_vecs = [self.internal[u][0] for u in desc if u in self.internal]
                if gf2_in_span(mv, post_vecs):
                    bot_ro = False
                d_post = gf2_rank(post_vecs)
                if d_post > max_post_dim:
                    max_post_dim = d_post
        return top_ro, bot_ro, max_pre_dim, max_post_dim

    def layer(self):
        """Convert reachable subgraph to layered strong LTFBDD P' with vertices (v, depth)."""
        reach = self.reachable_subgraph()
        new_int = {}
        new_sinks = {}
        start = (reach.source, 0)
        vis = set()
        stack = [start]
        while stack:
            u, d = stack.pop()
            if (u, d) in vis:
                continue
            vis.add((u, d))
            if u in reach.sinks:
                new_sinks[(u, d)] = reach.sinks[u]
            else:
                m, c, c0, c1 = reach.internal[u]
                n0 = (c0, d + 1)
                n1 = (c1, d + 1)
                new_int[(u, d)] = (m, c, n0, n1)
                stack.append(n0)
                stack.append(n1)
        return LinearBP(reach.n, start, new_int, new_sinks)


def exact_max_affine_density(n, f_bits, d):
    """
    Exact computation of M_d(S) = max_{affine A, dim A = d} |S cap A|
    and beta_d = Fraction(M_d(S), 2^d) by enumerating all RREF d x n matrices
    over GF(2) and all cosets.
    """
    S_set = [x for x, b in enumerate(f_bits) if b == 1]
    if d == 0:
        m = 1 if S_set else 0
        return m, Fraction(m, 1)
    if d == n:
        return len(S_set), Fraction(len(S_set), 1 << n)

    max_hit = 0
    for pivots in itertools.combinations(range(n), d):
        non_pivots = [j for j in range(n) if j not in pivots]
        free_positions = []
        for i, p in enumerate(pivots):
            for j in non_pivots:
                if j > p:
                    free_positions.append((i, j))
        for vals in itertools.product((0, 1), repeat=len(free_positions)):
            rows = [1 << (n - 1 - p) for p in pivots]
            for (i, j), val in zip(free_positions, vals):
                if val:
                    rows[i] |= (1 << (n - 1 - j))
            counts = defaultdict(int)
            for x in S_set:
                rep = x
                for i, p in enumerate(pivots):
                    if (rep >> (n - 1 - p)) & 1:
                        rep ^= rows[i]
                counts[rep] += 1
            if counts:
                m = max(counts.values())
                if m > max_hit:
                    max_hit = m
    return max_hit, Fraction(max_hit, 1 << d)


def verify_proof_on_program(name, P, target_f=None, check_subspaces=True, expect_non_ro=False):
    """Verify Lemmas 1-3, Theorem 1(1)-(2), and Proposition 1 (r=3) in exact arithmetic."""
    n = P.n
    N = 1 << n
    reach = P.reachable_subgraph()

    # Check affine-to-homogeneous normalization preserves function and size
    P_hom = reach.normalize_homogeneous()
    assert P_hom.truth_table() == P.truth_table()
    assert len(P_hom.internal) == len(reach.internal)

    # Lemma 1: Syntactic <-> Semantic equivalence
    sem = reach.check_semantic_strong()
    syn = reach.check_syntactic_strong()
    assert sem == syn, f"{name}: Lemma 1 failed (sem={sem}, syn={syn})"
    assert syn, f"{name}: expected valid strong LTFBDD"

    top_ro, bot_ro, max_pre, max_post = reach.check_top_and_bottom_read_once()
    if expect_non_ro:
        assert (not top_ro) and (not bot_ro), (
            f"{name}: expected violation of BOTH top-RO and bot-RO, got top_ro={top_ro}, bot_ro={bot_ro}"
        )

    # Lemma 2: Layering
    P_lay = reach.layer()
    assert P_lay.check_syntactic_strong(), f"{name}: layered program not strong LTFBDD"
    P_tt = P.truth_table()
    assert P_tt == P_lay.truth_table(), f"{name}: layering altered truth table"

    f_bits = P_tt if target_f is None else target_f
    S_int = len(reach.internal)
    alpha = Fraction(sum(f_bits), N)
    gamma_pos = Fraction(sum(1 for x in range(N) if P_tt[x] == 1 and f_bits[x] == 0), N)
    gamma_neg = Fraction(sum(1 for x in range(N) if P_tt[x] == 0 and f_bits[x] == 1), N)

    betas = {}
    Ms = {}
    if check_subspaces:
        for d in range(1, n):
            Ms[d], betas[d] = exact_max_affine_density(n, f_bits, d)

    # Verify across ALL cut layers k = 1 .. n - 1
    for k in range(1, n):
        Vk = [v for v in P_lay.internal if v[1] == k]
        assert len(Vk) <= S_int, f"{name}: |V_{k}|={len(Vk)} > S_int={S_int}"

        R_v = defaultdict(list)
        short_acc = []
        for x in range(N):
            out, path = P_lay.eval_path(x)
            if len(path) <= k:
                if out == 1:
                    short_acc.append(x)
            else:
                v_at_k = path[k][0]
                assert v_at_k in Vk
                R_v[v_at_k].append((x, out))

        sum_tv = Fraction(0)
        sum_gv = Fraction(0)
        for v in Vk:
            pv = Fraction(len(R_v[v]), N)
            sub_P = LinearBP(n, v, P_lay.internal, P_lay.sinks)
            sub_tt = sub_P.truth_table()
            qv = Fraction(sum(sub_tt), N)

            acc_through_v = Fraction(sum(1 for (_, out) in R_v[v] if out == 1), N)
            # Lemma 3(3): Exact product identity Pr[x in R_v and P'(x)=1] = p_v * q_v
            assert acc_through_v == pv * qv, (
                f"{name} k={k} v={v}: exact product identity failed ({acc_through_v} != {pv * qv})"
            )

            tv = Fraction(sum(1 for (x, out) in R_v[v] if out == 1 and f_bits[x] == 1), N)
            gv = Fraction(sum(1 for (x, out) in R_v[v] if out == 1 and f_bits[x] == 0), N)
            assert tv + gv == pv * qv
            sum_tv += tv
            sum_gv += gv

            if check_subspaces:
                bk = betas[k]
                bnk = betas[n - k]
                # Exact node-level inequalities from Theorem 1 proof
                assert tv <= bnk * pv
                assert tv <= bk * qv
                assert tv * tv <= bk * bnk * (tv + gv)
                if gamma_pos == 0 and gamma_neg == 0 and qv > 0:
                    assert pv <= bk
                    assert qv <= bnk

        if check_subspaces:
            bk = betas[k]
            bnk = betas[n - k]
            # Exact worst-case Theorem 1(1)
            if gamma_pos == 0 and gamma_neg == 0 and bnk < 1 and alpha > 0:
                assert len(short_acc) == 0
                B = bk * bnk
                assert Fraction(len(Vk)) * B >= alpha
                assert Fraction(S_int) * B >= alpha
                # Integer cardinality form: S * M_k * M_{n-k} >= |S_f|
                assert S_int * Ms[k] * Ms[n - k] >= sum(f_bits)

            # Two-sided error Theorem 1(2)
            if bnk < 1:
                t_short = Fraction(sum(1 for x in short_acc if f_bits[x] == 1), N)
                g_short = Fraction(sum(1 for x in short_acc if f_bits[x] == 0), N)
                assert t_short * (1 - bnk) <= bnk * g_short
                alpha_eff = alpha - gamma_neg - fdiv(bnk * gamma_pos, 1 - bnk)
                assert sum_tv >= alpha_eff
                B = bk * bnk
                # Check exact squared form of (sum_tv <= S*B + sqrt(S*B*gamma_pos)):
                if sum_tv > Fraction(S_int) * B:
                    diff = sum_tv - Fraction(S_int) * B
                    assert diff * diff <= Fraction(S_int) * B * gamma_pos
                # Check clean closed-form lower bound when alpha_eff > 0:
                if alpha_eff > 0:
                    assert Fraction(S_int) * B * (2 * alpha_eff + gamma_pos) >= alpha_eff * alpha_eff

    # Proposition 1: Exact 3-layer (r=3) product identity for n >= 6
    if n >= 6:
        k1 = n // 3
        k2 = (2 * n) // 3
        d1, d2, d3 = k1, k2 - k1, n - k2
        tuples_seen = defaultdict(list)
        for x in range(N):
            out, path = P_lay.eval_path(x)
            if len(path) > k2:
                v1, v2 = path[k1][0], path[k2][0]
                tuples_seen[(v1, v2)].append((x, out))
        for (v1, v2), xs in tuples_seen.items():
            p1 = Fraction(
                sum(1 for x in range(N)
                    if len(P_lay.eval_path(x)[1]) > k1 and P_lay.eval_path(x)[1][k1][0] == v1),
                N,
            )
            sub1 = LinearBP(n, v1, P_lay.internal, P_lay.sinks)
            p2 = Fraction(
                sum(1 for x in range(N)
                    if len(sub1.eval_path(x)[1]) > d2 and sub1.eval_path(x)[1][d2][0] == v2),
                N,
            )
            sub2 = LinearBP(n, v2, P_lay.internal, P_lay.sinks)
            p3 = Fraction(sum(sub2.truth_table()), N)
            acc = Fraction(sum(1 for (_, out) in xs if out == 1), N)
            assert acc == p1 * p2 * p3, f"{name}: 3-layer product identity failed"
            if check_subspaces and gamma_pos == 0 and gamma_neg == 0 and acc > 0:
                assert p1 <= betas[d1]
                assert p2 <= betas[d2]
                assert p3 <= betas[d3]
        if check_subspaces and gamma_pos == 0 and gamma_neg == 0 and betas[d3] < 1 and alpha > 0:
            assert S_int * S_int * Ms[d1] * Ms[d2] * Ms[d3] >= sum(f_bits)

    print(
        f"[OK] {name}: n={n}, |V_int|={S_int}, top_RO={top_ro}, bot_RO={bot_ro}, "
        f"maxPre={max_pre}, maxPost={max_post}, alpha={alpha}, fp={gamma_pos}, fn={gamma_neg}"
    )


def build_double_violation_gadget(m):
    """m copies of 4-variable gadget (n = 4m), width 2, violating BOTH top-RO and bot-RO."""
    n = 4 * m
    internal = {}
    sinks = {'S0': 0, 'S1': 1}
    for i in range(m):
        b = 4 * i
        x1, x2, x3 = 1 << b, 1 << (b + 1), 1 << (b + 2)
        states = [0] if i == 0 else [0, 1]
        for s in states:
            nxt_l = ('top', i, s, 0)
            nxt_r = ('top', i, s, 1)
            internal[('top', i, s)] = (x1, 0, nxt_l, nxt_r)
            target0 = ('mid', 0) if i == m - 1 else ('top', i + 1, s)
            target1 = ('mid', 1) if i == m - 1 else ('top', i + 1, s ^ 1)
            internal[nxt_l] = (x2, 0, target0, target1)
            internal[nxt_r] = (x3, 0, target1, target0)

    for i in range(m):
        b = 4 * i
        x2, x3, x4 = 1 << (b + 1), 1 << (b + 2), 1 << (b + 3)
        for s in (0, 1):
            node = ('mid', s) if i == 0 else ('bot', i, s)
            bl = ('bot', i, s, 0)
            br = ('bot', i, s, 1)
            internal[node] = (x2 ^ x3, 0, bl, br)
            t0 = 'S0' if (i == m - 1 and s == 0) else ('S1' if i == m - 1 else ('bot', i + 1, s))
            t1 = 'S1' if (i == m - 1 and s == 0) else ('S0' if i == m - 1 else ('bot', i + 1, s ^ 1))
            internal[bl] = (x4, 0, t0, t1)
            internal[br] = (x2 ^ x4, 0, t1, t0)
    return LinearBP(n, ('top', 0, 0), internal, sinks)


def build_lower_triangular(k):
    """
    Width-2 lower-triangular strong LTFBDD on n = 2k variables with
    |U_v| = 2^{k-1}, |W_v| = 2^{k-1}, dim Pre(v) = n - 1, dim Post(v) = n - 1.
    """
    n = 2 * k
    internal = {}
    sinks = {'S0': 0, 'S1': 1}
    for i in range(k):
        z_i = 1 << (2 * i)
        b_i = 1 << (2 * i + 1)
        if i == 0:
            nxt0 = ('mid', 0) if k == 1 else ('top', 1, 0)
            nxt1 = ('mid', 1) if k == 1 else ('top', 1, 1)
            internal[('top', 0, 0)] = (b_i, 0, nxt0, nxt1)
        else:
            for s in (0, 1):
                q = b_i if s == 0 else (b_i ^ z_i)
                nxt0 = ('mid', 0) if i == k - 1 else ('top', i + 1, 0)
                nxt1 = ('mid', 1) if i == k - 1 else ('top', i + 1, 1)
                internal[('top', i, s)] = (q, 0, nxt0, nxt1)

    for top_bit in (0, 1):
        for i in range(k):
            z_i = 1 << (2 * i)
            if i == 0:
                node = ('mid', top_bit)
                nxt0 = ('S0' if top_bit == 0 else 'S1') if k == 1 else ('bot', top_bit, 1, 0)
                nxt1 = ('S1' if top_bit == 0 else 'S0') if k == 1 else ('bot', top_bit, 1, 1)
                internal[node] = (z_i, 0, nxt0, nxt1)
            else:
                b_prev = 1 << (2 * (i - 1) + 1)
                for s in (0, 1):
                    q = z_i if s == 0 else (z_i ^ b_prev)
                    nxt0 = ('S0' if (top_bit ^ s) == 0 else 'S1') if i == k - 1 else ('bot', top_bit, i + 1, 0)
                    nxt1 = ('S1' if (top_bit ^ s) == 0 else 'S0') if i == k - 1 else ('bot', top_bit, i + 1, 1)
                    internal[('bot', top_bit, i, s)] = (q, 0, nxt0, nxt1)
    return LinearBP(n, ('top', 0, 0), internal, sinks)


def build_spread_chain(m):
    """
    Width-2 Desarguesian spread-chain strong LTFBDD on n = 4m bits (m blocks of F_4^2).
    """
    S = [
        (0b1000, 0b0100),  # S1
        (0b1010, 0b0101),  # S2
        (0b1001, 0b0111),  # S3
        (0b1011, 0b0110),  # S4
    ]
    for a in range(4):
        for b in range(a + 1, 4):
            assert gf2_rank([S[a][0], S[a][1], S[b][0], S[b][1]]) == 4

    n = 4 * m
    internal = {}
    sinks = {'S0': 0, 'S1': 1}
    for i in range(m):
        shift = 4 * i
        states = [0] if i == 0 else [0, 1]
        for s in states:
            q1, q2 = S[s][0] << shift, S[s][1] << shift
            n0 = ('top', i, s, 0)
            n1 = ('top', i, s, 1)
            internal[('top', i, s)] = (q1, 0, n0, n1)
            t0 = ('mid', 0) if i == m - 1 else ('top', i + 1, s)
            t1 = ('mid', 1) if i == m - 1 else ('top', i + 1, s ^ 1)
            internal[n0] = (q2, 0, t0, t1)
            internal[n1] = (q2, 0, t1, t0)

    for i in range(m):
        shift = 4 * i
        for s in (0, 1):
            node = ('mid', s) if i == 0 else ('bot', i, s)
            q1, q2 = S[2 + s][0] << shift, S[2 + s][1] << shift
            n0 = ('bot', i, s, 0)
            n1 = ('bot', i, s, 1)
            internal[node] = (q1, 0, n0, n1)
            t0 = 'S0' if i == m - 1 else ('bot', i + 1, s)
            t1 = 'S1' if i == m - 1 else ('bot', i + 1, s ^ 1)
            internal[n0] = (q2, 0, t0, t1)
            internal[n1] = (q2, 0, t1, t0)
    return LinearBP(n, ('top', 0, 0), internal, sinks)


def build_unlayered_pathological():
    """
    Unlayered strong LTFBDD on n=6 featuring:
      - same node 'v' reached at depths 2 AND 3
      - early 0-sink termination at depth 2
      - parallel 0/1 edges to the same child ('c' -> 'v')
      - affine tests (const = 1)
      - unreachable dead node with zero mask (pruned)
    """
    n = 6
    x = [1 << i for i in range(n)]
    internal = {
        'start': (x[0], 1, 'a', 'b'),
        'a': (x[1], 0, 'S0', 'v'),
        'b': (x[1] ^ x[2], 0, 'v', 'c'),
        'c': (x[2], 1, 'v', 'v'),
        'v': (x[3], 0, 'w0', 'w1'),
        'w0': (x[4], 1, 'z', 'S0'),
        'w1': (x[4] ^ x[1], 0, 'S0', 'z'),
        'z': (x[5] ^ x[2], 0, 'S0', 'S1'),
        'dead': (0, 0, 'S0', 'S1'),
    }
    sinks = {'S0': 0, 'S1': 1}
    return LinearBP(n, 'start', internal, sinks)


def verify_semantic_vs_syntactic_failure_case():
    """Negative test: verify that a dependent query IS caught by both semantic and syntactic checks."""
    n = 4
    x = [1 << i for i in range(n)]
    bad = LinearBP(
        n,
        's',
        {
            's': (x[0], 0, 'a', 'b'),
            'a': (x[1], 0, 'v', 'v'),
            'b': (x[2], 0, 'v', 'v'),
            'v': (x[0] ^ x[1], 0, 'S0', 'S1'),  # dependent on path s->a->v!
        },
        {'S0': 0, 'S1': 1},
    )
    assert not bad.check_semantic_strong()
    assert not bad.check_syntactic_strong()
    print("[OK] Negative test: dependent pathwise query rejected by both semantic and syntactic checks")


def verify_data_processing_and_sanity_checks():
    """
    Exact Fraction verification of:
      (a) Data-processing inequality for total variation distance under
          m -> t prefix truncation (used in Theorem 2).
      (b) Tightness sanity checks on functions with small strong LTFBDDs:
          - Linear code indicator Hx = 0 (n=6, codim 3): size 3, beta_3 = 1
          - Inner product IP_6 (n=6, bent): size O(n), alpha = 7/16 or 1/2, beta_3 = 1/2 or 1
    """
    # (a) Exact TV distance under truncation F_2^4 -> F_2^2 on a non-uniform distribution Y
    # Weights summing to 160 (non-uniform across 2-bit prefixes so 0 < tv_2 < tv_4)
    weights = [15, 11, 13, 9, 8, 6, 12, 10, 5, 13, 8, 10, 9, 11, 13, 7]
    assert len(weights) == 16 and sum(weights) == 160
    total = sum(weights)
    # TV(Y, U_4) = (1/2) * sum_y |Pr[Y=y] - 1/16|
    tv_4 = fdiv(
        sum(abs(Fraction(w, total) - Fraction(1, 16)) for w in weights),
        2,
    )
    # Prefix projection pi: F_2^4 -> F_2^2 via (y >> 2)
    proj_weights = [0, 0, 0, 0]
    for y, w in enumerate(weights):
        proj_weights[y >> 2] += w
    tv_2 = fdiv(
        sum(abs(Fraction(w, total) - Fraction(1, 4)) for w in proj_weights),
        2,
    )
    assert Fraction(0) < tv_2 < tv_4
    # Point probability bound for 0^2: |Pr[pi(Y) = 0] - 1/4| <= tv_2 <= tv_4
    p0 = Fraction(proj_weights[0], total)
    assert abs(p0 - Fraction(1, 4)) <= tv_2 <= tv_4

    # (b) Linear code indicator on n=6: x0=0, x1^x2=0, x3^x4^x5=0 (strong LTFBDD size 3!)
    x = [1 << i for i in range(6)]
    P_code = LinearBP(
        6,
        'c0',
        {
            'c0': (x[0], 0, 'c1', 'S0'),
            'c1': (x[1] ^ x[2], 0, 'c2', 'S0'),
            'c2': (x[3] ^ x[4] ^ x[5], 0, 'S1', 'S0'),
        },
        {'S0': 0, 'S1': 1},
    )
    verify_proof_on_program("Linear code indicator (n=6, size=3)", P_code, check_subspaces=True)
    M3_code, beta3_code = exact_max_affine_density(6, P_code.truth_table(), 3)
    assert M3_code == 8 and beta3_code == Fraction(1, 1)

    # (c) Inner product IP_6 = x0*x1 ^ x2*x3 ^ x4*x5 (OBDD / strong LTFBDD size 10)
    P_ip = LinearBP(
        6,
        'u0',
        {
            'u0': (x[0], 0, 'u2_0', 'u1_0'),
            'u1_0': (x[1], 0, 'u2_0', 'u2_1'),
            'u2_0': (x[2], 0, 'u4_0', 'u3_0'),
            'u2_1': (x[2], 0, 'u4_1', 'u3_1'),
            'u3_0': (x[3], 0, 'u4_0', 'u4_1'),
            'u3_1': (x[3], 0, 'u4_1', 'u4_0'),
            'u4_0': (x[4], 0, 'S0', 'u5_0'),
            'u4_1': (x[4], 0, 'S1', 'u5_1'),
            'u5_0': (x[5], 0, 'S0', 'S1'),
            'u5_1': (x[5], 0, 'S1', 'S0'),
        },
        {'S0': 0, 'S1': 1},
    )
    ip_tt = P_ip.truth_table()
    for inp in range(64):
        expected = (((inp >> 0) & 1) & ((inp >> 1) & 1)) ^ (((inp >> 2) & 1) & ((inp >> 3) & 1)) ^ (((inp >> 4) & 1) & ((inp >> 5) & 1))
        assert ip_tt[inp] == expected
    verify_proof_on_program("Inner product IP_6 (n=6, bent, OBDD size=10)", P_ip, check_subspaces=True)
    M3_ip, beta3_ip = exact_max_affine_density(6, ip_tt, 3)
    assert M3_ip == 6 and beta3_ip == Fraction(3, 4)

    # (d) Verify Proposition 2(1) exact middle-node invariants on lower-triangular (k=3, 4)
    def canonical_rref_basis(vectors):
        """Canonical GF(2) RREF basis tuple uniquely identifying span(vectors)."""
        basis = []
        for v in vectors:
            val = v
            for b in basis:
                if (val ^ b) < val:
                    val ^= b
            if val:
                # Reduce existing basis vectors by val's highest bit
                hb = 1 << (val.bit_length() - 1)
                basis = [b ^ val if (b & hb) else b for b in basis]
                basis.append(val)
                basis.sort(reverse=True)
        return tuple(basis)

    for k_lt in (3, 4):
        P_lt = build_lower_triangular(k_lt)
        n_lt = 2 * k_lt
        mid = ('mid', 0)
        pre_spans = set()
        post_spans = set()
        pre_union = []
        post_union = []
        for inp in range(1 << n_lt):
            _, path = P_lt.eval_path(inp)
            if path[k_lt][0] == mid:
                u_vecs = [m for (_, m, _, _, _) in path[:k_lt]]
                w_vecs = [m for (_, m, _, _, _) in path[k_lt:]]
                pre_spans.add(canonical_rref_basis(u_vecs))
                post_spans.add(canonical_rref_basis(w_vecs))
                pre_union.extend(u_vecs)
                post_union.extend(w_vecs)
        assert len(pre_spans) == (1 << (k_lt - 1))
        assert len(post_spans) == (1 << (k_lt - 1))
        assert gf2_rank(pre_union) == n_lt - 1
        assert gf2_rank(post_union) == n_lt - 1

    print(
        f"[OK] Data-processing (0 < tv_2={tv_2} < tv_4={tv_4}), code/IP_6 (beta_3={beta3_ip}), "
        f"and Proposition 2(1) middle-node invariants verified"
    )


def verify_theorem2_exact_arithmetic():
    """Verify exact rational/integer inequalities in Theorem 2 (exact & two-sided)."""
    # For any t >= 1, eps <= 1 / 2^{t+1}:
    # alpha >= 2^{-t} - 2^{-t-1} = 2^{-t-1}
    # beta  <= 2^{-t} + 2^{-t-1} = 3 * 2^{-t-1}
    for t in range(1, 40):
        alpha = Fraction(1, 1 << (t + 1))
        beta = Fraction(3, 1 << (t + 1))
        assert beta < 1
        exact_lb = fdiv(alpha, beta * beta)
        assert exact_lb == Fraction(2 * (1 << t), 9)

        # Two-sided error corollary for t >= 2 with gamma_neg <= alpha/4, gamma_pos <= alpha/4:
        if t >= 2:
            assert beta <= Fraction(3, 8)
            assert fdiv(beta, 1 - beta) <= Fraction(3, 5)
            gn = fdiv(alpha, 4)
            gp = fdiv(alpha, 4)
            alpha_eff = alpha - gn - fdiv(beta * gp, 1 - beta)
            assert alpha_eff >= Fraction(3, 5) * alpha
            assert alpha_eff > fdiv(alpha, 2)
            # Closed-form lower bound: S >= alpha_eff^2 / ((2*alpha_eff + gp) * beta^2)
            ts_lb = fdiv(alpha_eff * alpha_eff, (2 * alpha_eff + gp) * beta * beta)
            # Check >= (2/81) * 2^t
            assert ts_lb >= Fraction(2 * (1 << t), 81)
    # Check odd/even n threshold: for all n >= 3, floor(n/2) >= n/3
    for n in range(3, 200):
        assert 3 * (n // 2) >= n
    print("[OK] Theorem 2 exact rational inequalities verified for t=1..39 and odd/even n=3..199")


def main():
    verify_semantic_vs_syntactic_failure_case()
    verify_theorem2_exact_arithmetic()
    verify_data_processing_and_sanity_checks()

    # Exact verification (with full subspace enumeration on n <= 6)
    verify_proof_on_program(
        "4-var double-violation gadget (m=1, n=4)",
        build_double_violation_gadget(1),
        check_subspaces=True,
        expect_non_ro=True,
    )
    verify_proof_on_program(
        "Lower-triangular width-2 (n=6)",
        build_lower_triangular(3),
        check_subspaces=True,
        expect_non_ro=True,
    )
    verify_proof_on_program(
        "Unlayered pathological (n=6: multi-depth, parallel edges, early 0-sink, affine tests, dead node)",
        build_unlayered_pathological(),
        check_subspaces=True,
        expect_non_ro=False,
    )

    # Larger pathological strong LTFBDDs (n=8): verify Lemmas 1-3 & r=3 exact identities
    verify_proof_on_program(
        "8-var double-violation gadget (m=2, n=8)",
        build_double_violation_gadget(2),
        check_subspaces=False,
        expect_non_ro=True,
    )
    verify_proof_on_program(
        "Lower-triangular width-2 (n=8)",
        build_lower_triangular(4),
        check_subspaces=False,
        expect_non_ro=True,
    )
    verify_proof_on_program(
        "Spread-chain F_4^2 width-2 (n=8)",
        build_spread_chain(2),
        check_subspaces=False,
        expect_non_ro=True,
    )

    # Deterministic two-sided error stress tests on n=6 (full subspace enumeration!)
    P_lt = build_lower_triangular(3)
    P_tt = P_lt.truth_table()
    # Deterministic perturbations (zero randomness):
    # 1. Flip inputs where (x % 5 == 0)
    f_pert1 = [b ^ (1 if (x % 5 == 0) else 0) for x, b in enumerate(P_tt)]
    verify_proof_on_program("Two-sided error deterministic perturbation 1 (n=6)", P_lt, target_f=f_pert1, check_subspaces=True)

    # 2. Sparse target (inputs with popcount(x) == 3 and x % 3 == 0)
    f_pert2 = [1 if (x.bit_count() == 3 and x % 3 == 0) else 0 for x in range(64)]
    verify_proof_on_program("Two-sided error deterministic sparse target (n=6)", P_lt, target_f=f_pert2, check_subspaces=True)

    # 3. Unlayered program against deterministic perturbed target
    P_un = build_unlayered_pathological()
    P_un_tt = P_un.truth_table()
    f_pert3 = [b ^ (1 if ((x * 7 + 3) % 9 == 0) else 0) for x, b in enumerate(P_un_tt)]
    verify_proof_on_program("Unlayered two-sided deterministic perturbation (n=6)", P_un, target_f=f_pert3, check_subspaces=True)

    print("PASS")


if __name__ == "__main__":
    main()
