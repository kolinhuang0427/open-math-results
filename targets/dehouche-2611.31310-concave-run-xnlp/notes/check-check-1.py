"""Independent exact verifier for targets/dehouche-2611.31310-concave-run-xnlp."""

from __future__ import annotations

import pathlib
import tarfile
from collections import deque
from fractions import Fraction


# ---------------------------------------------------------------------------
# Exact rational tariffs F and G_alpha (no floats!)
# ---------------------------------------------------------------------------

def highest_pow2_le(j: int) -> int:
    return 1 << (j.bit_length() - 1)


def is_kth_root_ceil(j: int, alpha: int) -> int:
    """Exact ceil(j ** (1 / alpha)) using integer binary search."""
    if j <= 1:
        return j
    lo, hi = 1, j
    while lo < hi:
        mid = (lo + hi) // 2
        if pow(mid, alpha) >= j:
            hi = mid
        else:
            lo = mid + 1
    return lo


def marginal_F(j: int) -> Fraction:
    u = highest_pow2_le(j)
    return Fraction(3 * u - j, 2 * u * u)


def marginal_G_alpha(j: int, alpha: int) -> Fraction:
    return marginal_F(is_kth_root_ceil(j, alpha))


def tariff_values(marginal_fn, max_t: int) -> list[Fraction]:
    vals = [Fraction(0)]
    for j in range(1, max_t + 1):
        vals.append(vals[-1] + marginal_fn(j))
    return vals


def harmonic_values(max_t: int) -> list[Fraction]:
    vals = [Fraction(0)]
    for j in range(1, max_t + 1):
        vals.append(vals[-1] + Fraction(1, j))
    return vals


def verify_tariffs_and_codes() -> None:
    # Check F (T <= 40), G_2 (T <= 80), G_3 (T <= 100), and harmonic H (T <= 40)
    f_vals = tariff_values(marginal_F, 40)
    d_f = 1
    for t in range(1, 41):
        d_f = (d_f * f_vals[t].denominator) // __import__("math").gcd(d_f, f_vals[t].denominator)
    assert d_f <= 2 * 40 * 40
    # 2-strict code r_x = x for F
    for x in range(1, 15):
        for y in range(x, 15):
            gam = 2 * f_vals[x + y] - f_vals[2 * x] - f_vals[2 * y]
            assert (gam == 0) == (x == y) and gam >= 0

    for alpha in (2, 3):
        t_max = 100
        g_vals = tariff_values(lambda j: marginal_G_alpha(j, alpha), t_max)
        # Check drops are exact alpha-th powers
        for j in range(1, t_max):
            mj = g_vals[j] - g_vals[j - 1]
            mjn = g_vals[j + 1] - g_vals[j]
            is_drop = mj > mjn
            root = is_kth_root_ceil(j, alpha)
            assert is_drop == (pow(root, alpha) == j)
        # Check 2-strictness of r_x = x^alpha for x=1..3 (since 2*3^3 = 54 <= 100)
        z_lim = 4 if alpha == 2 else 3
        for x in range(1, z_lim):
            lo, hi = 2 * pow(x, alpha), 2 * pow(x + 1, alpha)
            assert any(pow(m, alpha) > lo and pow(m, alpha) < hi for m in range(1, 20))
        for x in range(1, z_lim + 1):
            for y in range(x, z_lim + 1):
                rx, ry = pow(x, alpha), pow(y, alpha)
                gam = 2 * g_vals[rx + ry] - g_vals[2 * rx] - g_vals[2 * ry]
                assert (gam == 0) == (x == y) and gam >= 0

    # Harmonic tariff with r_x = x (every t is a drop)
    h_vals = harmonic_values(30)
    for x in range(1, 10):
        for y in range(x, 10):
            gam = 2 * h_vals[x + y] - h_vals[2 * x] - h_vals[2 * y]
            assert (gam == 0) == (x == y) and gam >= 0

    print("TARIFFS_AND_CODES: F, G_2, G_3, Harmonic 2-strict codes & Jensen gaps verified (exact Fraction)")


# ---------------------------------------------------------------------------
# CMC reduction builder (Theorem 1) & width/DP verification
# ---------------------------------------------------------------------------

def blk_word(label: int, r: int, U: int, fresh_gen) -> list[int]:
    """lem:block word of length 2U with r runs of `label` and U fresh labels, ending in fresh."""
    assert 1 <= r <= U
    w: list[int] = [label] * (U - r + 1)
    for _ in range(r - 1):
        w.append(fresh_gen())
        w.append(label)
    w.extend(fresh_gen() for _ in range(U - r + 1))
    assert len(w) == 2 * U
    return w


def build_cmc_dag(
    m: int,
    k: int,
    z_sizes: list[list[int]],
    intra_edges: dict[tuple[int, int, int], list[tuple[int, int]]],
    inter_edges: dict[tuple[int, int, int], list[tuple[int, int]]],
    codes: list[int],
    f_vals: list[Fraction],
):
    """Build exact DAG of PROOF.md Theorem 1 and compute B_0."""
    z = max([2] + [z_sizes[t][i] for t in range(m) for i in range(k)])
    U = codes[z - 1]
    next_label = 0
    fresh_labels: set[int] = set()
    private_labels: set[int] = set()
    check_labels: dict[tuple[int, int, int], tuple[int, int]] = {}

    def new_fresh() -> int:
        nonlocal next_label
        lbl = next_label
        next_label += 1
        fresh_labels.add(lbl)
        return lbl

    def new_private() -> int:
        nonlocal next_label
        lbl = next_label
        next_label += 1
        private_labels.add(lbl)
        return lbl

    # Order gadgets cleanly as in PROOF.md L31
    gadgets_spec = []
    for t in range(m):
        for i in range(k):
            gadgets_spec.append(("V", t, i))
        for i in range(k):
            for j in range(i + 1, k):
                gadgets_spec.append(("E_intra", t, i, j))
        if t + 1 < m:
            for i in range(k):
                for j in range(k):
                    gadgets_spec.append(("E_inter", t, i, j))

    # Map each (t, i) to ordered involved gadget indices
    involved: dict[tuple[int, int], list[int]] = {(t, i): [] for t in range(m) for i in range(k)}
    for g_idx, spec in enumerate(gadgets_spec):
        if spec[0] == "V":
            _, t, i = spec
            involved[(t, i)].append(g_idx)
        elif spec[0] == "E_intra":
            _, t, i, j = spec
            involved[(t, i)].append(g_idx)
            involved[(t, j)].append(g_idx)
        else:
            _, t, i, j = spec
            involved[(t, i)].append(g_idx)
            involved[(t + 1, j)].append(g_idx)

    pos_map: dict[tuple[int, int, int], int] = {}
    p_count: dict[tuple[int, int], int] = {}
    for (t, i), lst in involved.items():
        p_count[(t, i)] = len(lst)
        for idx, g_idx in enumerate(lst):
            pos_map[(t, i, g_idx)] = idx + 1  # 1-indexed
        for s in range(1, len(lst)):
            a1 = next_label
            a2 = next_label + 1
            next_label += 2
            check_labels[(t, i, s)] = (a1, a2)

    def make_part(t: int, i: int, s: int, x_1idx: int) -> list[int]:
        if s <= 0 or s >= p_count[(t, i)]:
            return []
        a1, a2 = check_labels[(t, i, s)]
        r_x = codes[x_1idx - 1]
        w = blk_word(a1, r_x, U, new_fresh) + blk_word(a2, r_x, U, new_fresh)
        for y in range(1, z + 1):
            p_y = new_private()
            rho_y = 1 if y == x_1idx else 2 * codes[y - 1]
            w.extend(blk_word(p_y, rho_y, 2 * U, new_fresh))
        assert len(w) == 4 * U * (z + 1)
        return w

    def make_module(t: int, i: int, s: int, x_1idx: int) -> list[int]:
        return make_part(t, i, s - 1, x_1idx) + make_part(t, i, s, x_1idx)

    # Check non-empty
    for t in range(m):
        for i in range(k):
            if z_sizes[t][i] == 0:
                return None
        for i in range(k):
            for j in range(i + 1, k):
                if not intra_edges[(t, i, j)]:
                    return None
        if t + 1 < m:
            for i in range(k):
                for j in range(k):
                    if not inter_edges[(t, i, j)]:
                        return None

    # Build graph nodes & edges using lem:select
    adj: list[list[tuple[int, int]]] = []

    def new_v() -> int:
        adj.append([])
        return len(adj) - 1

    def add_e(u: int, v: int, lbl: int) -> None:
        adj[u].append((v, lbl))

    def build_select(words: list[list[int]]) -> tuple[int, int, int]:
        n_w = len(words)
        assert n_w >= 1
        d = 0
        while (1 << d) < n_w:
            d += 1
        padded = words + [words[-1]] * ((1 << d) - n_w)
        # Note: fresh labels must be new in repeated copies; only words[-1] copies share?
        # Wait: PROOF.md L478 says private/fresh labels are new in every word including repeated copies!
        # Let's build helper from raw word generator if needed; here distinct paths never touch two copies,
        # wait -- private/fresh labels MUST be unique per edge/copy so check no accidental sharing!
        # Since words in padded[-1] are structurally identical if repeated, wait: in DAG only ONE copy
        # is traversed on any path, EXCEPT live-width check! If a word is repeated verbatim, its private
        # labels would appear on TWO parallel branches (still disjoint? No, each branch has its own vertices,
        # and private label is confined to a single payload branch so still <= 1 live at any vertex!).
        # To match L478 literally, we can build fresh private labels per leaf anyway; here our sizes are powers of 2
        # or small, and for clean DAG check let's clone private/fresh for padded leaves.
        if d == 0:
            a = new_v()
            cur = a
            for lbl in padded[0]:
                nxt = new_v()
                add_e(cur, nxt, lbl)
                cur = nxt
            return a, cur, 0

        def rec(lo: int, hi: int) -> tuple[int, int]:
            if hi - lo == 1:
                a = new_v()
                cur = a
                for lbl in padded[lo]:
                    nxt = new_v()
                    add_e(cur, nxt, lbl)
                    cur = nxt
                return a, cur
            mid = (lo + hi) // 2
            a1, b1 = rec(lo, mid)
            a2, b2 = rec(mid, hi)
            a = new_v()
            b = new_v()
            add_e(a, a1, new_fresh())
            add_e(a, a2, new_fresh())
            add_e(b1, b, new_fresh())
            add_e(b2, b, new_fresh())
            return a, b

        a, b = rec(0, len(padded))
        return a, b, 2 * d

    s_node = None
    prev_end = None
    total_fresh_sel_bridge = 0

    for g_idx, spec in enumerate(gadgets_spec):
        words: list[list[int]] = []
        if spec[0] == "V":
            _, t, i = spec
            s_pos = pos_map[(t, i, g_idx)]
            for x in range(1, z_sizes[t][i] + 1):
                words.append(make_module(t, i, s_pos, x))
        elif spec[0] == "E_intra":
            _, t, i, j = spec
            si = pos_map[(t, i, g_idx)]
            sj = pos_map[(t, j, g_idx)]
            for x, y in intra_edges[(t, i, j)]:
                words.append(make_module(t, i, si, x) + make_module(t, j, sj, y))
        else:
            _, t, i, j = spec
            si = pos_map[(t, i, g_idx)]
            sj = pos_map[(t + 1, j, g_idx)]
            for x, y in inter_edges[(t, i, j)]:
                words.append(make_module(t, i, si, x) + make_module(t + 1, j, sj, y))

        # Pad words cleanly with fresh/private copies if not power of 2
        d = 0
        while (1 << d) < len(words):
            d += 1
        while len(words) < (1 << d):
            # Re-clone last word with fresh/private labels so every leaf is disjoint
            last_w = words[-1]
            remap: dict[int, int] = {}
            cloned = []
            for lbl in last_w:
                if lbl in fresh_labels:
                    cloned.append(new_fresh())
                elif lbl in private_labels:
                    if lbl not in remap:
                        remap[lbl] = new_private()
                    cloned.append(remap[lbl])
                else:
                    cloned.append(lbl)
            words.append(cloned)

        ga, gb, sel_f = build_select(words)
        total_fresh_sel_bridge += sel_f
        if s_node is None:
            s_node = ga
        else:
            add_e(prev_end, ga, new_fresh())
            total_fresh_sel_bridge += 1
        prev_end = gb

    t_node = prev_end
    p_tot = sum(p_count[(t, i)] - 1 for t in range(m) for i in range(k))
    A_val = sum(f_vals[2 * codes[y - 1]] for y in range(1, z + 1)) + (2 * U * (z + 1) + 1) * f_vals[1]
    B_0 = 2 * p_tot * A_val + total_fresh_sel_bridge * f_vals[1]
    return adj, s_node, t_node, next_label, B_0, fresh_labels


def compute_widths_and_check_dag(
    adj: list[list[tuple[int, int]]], s_node: int, t_node: int, num_labels: int, check_deg3: bool = True
) -> tuple[int, int, int, list[set[int]], list[int]]:
    """Verify DAG, uniform path length, optional max degree <= 3, and compute exact (wl, wr, path_len)."""
    num_v = len(adj)
    indeg = [0] * num_v
    outdeg = [0] * num_v
    rev: list[list[tuple[int, int]]] = [[] for _ in range(num_v)]
    for u in range(num_v):
        outdeg[u] = len(adj[u])
        for v, lbl in adj[u]:
            indeg[v] += 1
            rev[v].append((u, lbl))
    if check_deg3:
        for u in range(num_v):
            assert indeg[u] + outdeg[u] <= 3, f"Vertex {u} has total degree {indeg[u]+outdeg[u]} > 3"

    # Topological order & path lengths
    q = deque([u for u in range(num_v) if indeg[u] == 0])
    topo: list[int] = []
    ind = list(indeg)
    while q:
        u = q.popleft()
        topo.append(u)
        for v, _ in adj[u]:
            ind[v] -= 1
            if ind[v] == 0:
                q.append(v)
    assert len(topo) == num_v, "Graph is not a DAG!"

    # Check uniform path length
    lens_min = [10**9] * num_v
    lens_max = [-1] * num_v
    lens_min[s_node] = lens_max[s_node] = 0
    for u in topo:
        for v, _ in adj[u]:
            if lens_min[u] + 1 < lens_min[v]:
                lens_min[v] = lens_min[u] + 1
            if lens_max[u] + 1 > lens_max[v]:
                lens_max[v] = lens_max[u] + 1
    assert lens_min[t_node] == lens_max[t_node], "Path lengths are not uniform!"
    T_len = lens_min[t_node]

    # Exact Pi(v), Gamma(v), and L_r(v) via Lemma 2.3(ii) (lem:restart, bitmasks in Python!)
    pi = [0] * num_v
    a_mask = [0] * num_v  # A_c(v): prefix contains c and ends with label != c
    # Also track per-vertex set of possible last labels of prefixes at v
    last_labels = [set() for _ in range(num_v)]
    for u in topo:
        for v, lbl in adj[u]:
            pi[v] |= pi[u] | (1 << lbl)
            last_labels[v].add(lbl)
            # Any c in pi[u] with c != lbl now has a prefix at v containing c and ending in lbl != c!
            a_mask[v] |= pi[u] & ~(1 << lbl)
            # Wait: what if a prefix at u ends with d != c and we take lbl? That's also covered by pi[u] & ~(1<<lbl),
            # EXCEPT when lbl == c, we don't set c in a_mask[v] from that edge, while a_mask[u] wasn't propagated?
            # Wait: A_c(v) means SOME prefix at v contains c and ends with label != c!
            # Once lbl != c, ANY earlier occurrence gives c in pi[u], so pi[u] & ~(1<<lbl) IS sufficient?
            # Careful! What if a prefix at u had A_c(u), and edge (u, v) HAS label c?
            # On that path, the prefix at v ends with label c, NOT != c! So A_c(v) ONLY holds along an edge (u,v) if lbl != c and c in pi[u]!
            # Let's double check: ANY prefix at v ends at some incoming edge (u, v) of label lbl; it ends in != c iff lbl != c, and contains c iff c in pi[u] (since lbl != c)!
            # YES! a_mask[v] = OR_{(u,v,lbl)} (pi[u] & ~(1 << lbl)) is 100% EXACT!

    gamma = [0] * num_v
    z_mask = [0] * num_v  # Z_c(v): continuation contains c-edge immediately preceded within continuation by != c
    for u in reversed(topo):
        for v, lbl in adj[u]:
            gamma[u] |= gamma[v] | (1 << lbl)
            # Inside continuation starting with edge e=(u,v) of label lbl followed by Q at v:
            # Z_c holds if either Z_c(v) holds, OR lbl != c and c in gamma[v]!
            # Wait: if lbl != c and c in gamma[v], then Q has a c-edge, and its FIRST c-edge in Q is preceded
            # by either e (label lbl != c) or an earlier edge in Q (label != c)!
            z_mask[u] |= z_mask[v] | (gamma[v] & ~(1 << lbl))

    wl = 0
    wr = 0
    lr_sets: list[set[int]] = []
    for v in range(num_v):
        lam = pi[v] & gamma[v]
        lr = (a_mask[v] & gamma[v]) | (pi[v] & z_mask[v])
        wl = max(wl, lam.bit_count())
        wr = max(wr, lr.bit_count())
        # Decode lr bitmask into set
        s_lr = set()
        m_lr = lr
        while m_lr:
            lsb = m_lr & -m_lr
            s_lr.add(lsb.bit_length() - 1)
            m_lr ^= lsb
        lr_sets.append(s_lr)

    return wl, wr, T_len, lr_sets, topo


def xnlp_plan_dp(
    adj: list[list[tuple[int, int]]],
    s_node: int,
    t_node: int,
    lr_sets: list[set[int]],
    topo: list[int],
    f_vals: list[Fraction],
    T_len: int,
) -> Fraction:
    """
    Exact Theorem 2 / Theorem 3.2 delayed-commitment DP over projected keys (v, last, sigma|_Lr(v))
    with integer scaled arithmetic.
    """
    import math
    # Compute common denominator D of f_vals[0..T_len]
    D = 1
    for x in f_vals[: T_len + 1]:
        D = (D * x.denominator) // math.gcd(D, x.denominator)
    # Build canonical distinct plans (beta_scaled, lam_scaled) for 1 <= j <= T_len
    plans = []
    seen = set()
    for j in range(1, T_len + 1):
        delta = f_vals[j] - f_vals[j - 1]
        beta = f_vals[j] - j * delta
        b_s = int(beta * D)
        l_s = int(delta * D)
        if (b_s, l_s) not in seen:
            seen.add((b_s, l_s))
            plans.append((b_s, l_s))
    default_rate = int(f_vals[1] * D)

    # Key: (v, last_lbl, tuple((c, state_id) for c in sorted(lr_sets[v])))
    # state_id = -1 means default (bot), >= 0 is plan index in `plans`
    init_sig = tuple((c, -1) for c in sorted(lr_sets[s_node]))
    dp: dict[tuple[int, int, tuple[tuple[int, int], ...]], int] = {(s_node, -1, init_sig): 0}

    best_at_t: int | None = None
    for u in topo:
        # Collect states at u
        u_states = [(k, val) for k, val in dp.items() if k[0] == u]
        if u == t_node:
            for _, val in u_states:
                if best_at_t is None or val < best_at_t:
                    best_at_t = val
            continue
        for (_, last_lbl, sig), cost in u_states:
            sig_dict = dict(sig)
            for v, lbl in adj[u]:
                lr_v = sorted(lr_sets[v])
                if lbl == last_lbl:
                    # Continuation: pay 0, no state update
                    new_sig = tuple((c, sig_dict.get(c, -1)) for c in lr_v)
                    nk = (v, lbl, new_sig)
                    if nk not in dp or cost < dp[nk]:
                        dp[nk] = cost
                else:
                    cur_st = sig_dict.get(lbl, -1)
                    if cur_st == -1:
                        # Option 1: stay default, pay default_rate
                        ns1 = tuple((c, (-1 if c == lbl else sig_dict.get(c, -1))) for c in lr_v)
                        nk1 = (v, lbl, ns1)
                        c1 = cost + default_rate
                        if nk1 not in dp or c1 < dp[nk1]:
                            dp[nk1] = c1
                        # Option 2: commit to a plan
                        for pid, (bs, ls) in enumerate(plans):
                            ns2 = tuple((c, (pid if c == lbl else sig_dict.get(c, -1))) for c in lr_v)
                            nk2 = (v, lbl, ns2)
                            c2 = cost + bs + ls
                            if nk2 not in dp or c2 < dp[nk2]:
                                dp[nk2] = c2
                    else:
                        _, ls = plans[cur_st]
                        ns = tuple((c, (cur_st if c == lbl else sig_dict.get(c, -1))) for c in lr_v)
                        nk = (v, lbl, ns)
                        c_nxt = cost + ls
                        if nk not in dp or c_nxt < dp[nk]:
                            dp[nk] = c_nxt
    assert best_at_t is not None
    return Fraction(best_at_t, D)


def brute_force_min_charge(
    adj: list[list[tuple[int, int]]], s_node: int, t_node: int, f_vals: list[Fraction]
) -> Fraction:
    best: Fraction | None = None

    def dfs(u: int, last: int, runs: dict[int, int]) -> None:
        nonlocal best
        added: list[int] = []
        while u != t_node and len(adj[u]) == 1:
            v, lbl = adj[u][0]
            if lbl != last:
                runs[lbl] = runs.get(lbl, 0) + 1
                added.append(lbl)
                last = lbl
            u = v
        if u == t_node:
            cost = sum((f_vals[r] for r in runs.values()), Fraction(0))
            if best is None or cost < best:
                best = cost
        else:
            for v, lbl in adj[u]:
                if lbl == last:
                    dfs(v, lbl, runs)
                else:
                    runs[lbl] = runs.get(lbl, 0) + 1
                    dfs(v, lbl, runs)
                    runs[lbl] -= 1
                    if runs[lbl] == 0:
                        del runs[lbl]
        for lbl in added:
            runs[lbl] -= 1
            if runs[lbl] == 0:
                del runs[lbl]

    dfs(s_node, -1, {})
    assert best is not None
    return best


def verify_cmc_reduction_and_dp() -> None:
    f_vals = tariff_values(marginal_F, 5000)
    g2_vals = tariff_values(lambda j: marginal_G_alpha(j, 2), 5000)

    # Case 1: m=2, k=2, z=2, YES instance (clique (1,2) in slice 1, (2,1) in slice 2)
    z_sizes_1 = [[2, 2], [2, 2]]
    intra_1 = {
        (0, 0, 1): [(1, 2), (2, 1)],
        (1, 0, 1): [(2, 1), (1, 1)],
    }
    inter_1 = {
        (0, 0, 0): [(1, 2), (2, 2)],
        (0, 0, 1): [(1, 1)],
        (0, 1, 0): [(2, 2)],
        (0, 1, 1): [(2, 1), (1, 2)],
    }

    # Case 2: m=2, k=2, z=2, NO instance (intra slices each have cliques, inter edges kill consistency)
    inter_2 = {
        (0, 0, 0): [(1, 2)],
        (0, 0, 1): [(1, 1)],
        (0, 1, 0): [(2, 1)],
        (0, 1, 1): [(2, 2)],
    }

    # Case 3: m=3, k=2, z=2, YES instance
    z_sizes_3 = [[2, 2], [2, 2], [2, 2]]
    intra_3 = {(0, 0, 1): [(1, 1)], (1, 0, 1): [(2, 2)], (2, 0, 1): [(1, 2)]}
    inter_3 = {
        (0, 0, 0): [(1, 2)], (0, 0, 1): [(1, 2)], (0, 1, 0): [(1, 2)], (0, 1, 1): [(1, 2)],
        (1, 0, 0): [(2, 1)], (1, 0, 1): [(2, 2)], (1, 1, 0): [(2, 1)], (1, 1, 1): [(2, 2)],
    }

    # Case 4: m=2, k=3, z=2, NO instance (checks k=3 width bound <= 4*3+1 = 13)
    z_sizes_4 = [[2, 2, 2], [2, 2, 2]]
    intra_4 = {
        (0, 0, 1): [(1, 1)], (0, 0, 2): [(1, 1)], (0, 1, 2): [(1, 1)],
        (1, 0, 1): [(2, 2)], (1, 0, 2): [(2, 2)], (1, 1, 2): [(2, 2)],
    }
    inter_4 = {
        (0, i, j): ([(1, 2)] if (i, j) != (2, 2) else [(2, 2)])
        for i in range(3) for j in range(3)
    }

    cases = [
        ("CMC_m2_k2_YES_F", 2, 2, z_sizes_1, intra_1, inter_1, [1, 2], f_vals, True),
        ("CMC_m2_k2_NO_F", 2, 2, z_sizes_1, intra_1, inter_2, [1, 2], f_vals, False),
        ("CMC_m2_k2_YES_G2", 2, 2, z_sizes_1, intra_1, inter_1, [1, 4], g2_vals, True),
        ("CMC_m2_k2_NO_G2", 2, 2, z_sizes_1, intra_1, inter_2, [1, 4], g2_vals, False),
        ("CMC_m3_k2_YES_F", 3, 2, z_sizes_3, intra_3, inter_3, [1, 2], f_vals, True),
        ("CMC_m2_k3_NO_F", 2, 3, z_sizes_4, intra_4, inter_4, [1, 2], f_vals, False),
    ]

    for cname, m, k, zs, intra, inter, codes, fv, expected_yes in cases:
        res = build_cmc_dag(m, k, zs, intra, inter, codes, fv)
        assert res is not None
        adj, s_node, t_node, num_lbl, B_0, _ = res
        wl, wr, T_len, _, _ = compute_widths_and_check_dag(adj, s_node, t_node, num_lbl)
        assert T_len < len(fv), f"{cname}: T_len={T_len} exceeds precomputed fv"
        assert wr <= wl <= 4 * k + 1, f"{cname}: width {wl} > {4*k+1}"
        bf_opt = brute_force_min_charge(adj, s_node, t_node, fv)
        is_yes = bf_opt <= B_0
        assert is_yes == expected_yes, f"{cname}: got is_yes={is_yes}, expected={expected_yes} (opt={bf_opt}, B0={B_0})"
        print(
            f"{cname}: |V|={len(adj)}, T={T_len}, wr={wr}<=wl={wl}<={4*k+1}, "
            f"BF={bf_opt}, B0={B_0}, yes={is_yes}"
        )

    # Verify Theorem 2 compressed XNLP delayed-commitment DP (using Lr(v) keys + scaled integer plans)
    # against brute_force_min_charge across 20 random layered DAGs for F and G_2.
    import random
    rng = random.Random(261131310)
    for t_idx in range(20):
        layers = rng.randint(4, 6)
        verts_per_layer = [1] + [rng.randint(2, 3) for _ in range(layers - 2)] + [1]
        layer_starts = []
        tot_v = 0
        for cnt in verts_per_layer:
            layer_starts.append(tot_v)
            tot_v += cnt
        s_r, t_r = 0, tot_v - 1
        adj_r: list[list[tuple[int, int]]] = [[] for _ in range(tot_v)]
        num_lbls = rng.randint(3, 5)
        for L in range(layers - 1):
            for u in range(layer_starts[L], layer_starts[L] + verts_per_layer[L]):
                for v in range(layer_starts[L + 1], layer_starts[L + 1] + verts_per_layer[L + 1]):
                    if rng.randint(0, 1) == 0 or (u == layer_starts[L] and v == layer_starts[L + 1]):
                        adj_r[u].append((v, rng.randrange(num_lbls)))
        wl_r, wr_r, T_r, lr_r, topo_r = compute_widths_and_check_dag(
            adj_r, s_r, t_r, num_lbls, check_deg3=False
        )
        fv = f_vals if t_idx % 2 == 0 else g2_vals
        dp_val = xnlp_plan_dp(adj_r, s_r, t_r, lr_r, topo_r, fv, T_r)
        bf_val = brute_force_min_charge(adj_r, s_r, t_r, fv)
        assert dp_val == bf_val, f"XNLP DP mismatch on random DAG {t_idx}: dp={dp_val} != bf={bf_val}"
    print("XNLP_PLAN_DP_EXACT: 20/20 random DAGs (F & G_2, Lr(v) projection + integer plans) matched brute force")


def check_sources_and_proof_audit() -> list[str]:
    failures: list[str] = []
    root = pathlib.Path(__file__).resolve().parents[3]
    tar_path = root / "tools" / ".arxiv_cache" / "eprint" / "2611.31310.src"
    tdir = root / "targets" / "dehouche-2611.31310-concave-run-xnlp"
    target_md = (tdir / "TARGET.md").read_text(encoding="utf-8")
    proof_md = (tdir / "PROOF.md").read_text(encoding="utf-8")

    quote = "\\paragraph{Classes.} Is \\textsc{Concave Run Budget}, for a hard tariff, complete for $\\W1$ when parameterized by $\\wr$, or does it lie higher? We do not even know membership in $\\W{\\mathrm P}$."
    if quote not in target_md:
        failures.append("TARGET.md L14 quote missing")
    if not tar_path.exists():
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
    else:
        with tarfile.open(tar_path, "r:*") as tf:
            tex = tf.extractfile("concave-run-tariffs.tex").read().decode("utf-8")
        if quote not in tex:
            failures.append("TARGET.md L14 quote mismatch with concave-run-tariffs.tex")

    if "/tmp/" in target_md or "Theorem 4.5" in target_md or "Theorem 4.6" not in target_md:
        failures.append("TARGET.md /tmp/ path or Theorem 4.6 citation mismatch")
    if "Wait —" in proof_md or "Careful!" in proof_md or "wait:" in proof_md:
        failures.append("Stale internal scratch monologue found in PROOF.md")
    if "Lemma 2.2(ii)" in proof_md or "Lemma 2.3(ii)" not in proof_md or "Lemma 2.4" not in proof_md:
        failures.append("PROOF.md missing Lemma 2.3(ii) or Lemma 2.4 (lem:projection) citations")
    if "logspace-computable" not in proof_md or "r_z = \\poly(z)" not in proof_md or "T' := n - 1" not in proof_md:
        failures.append("PROOF.md missing logspace-computable grid, r_z=poly(z), or T'=n-1 fixes")
    if "\\widehat{\\sigma}|_{\\Lr(u)}" not in proof_md:
        failures.append("PROOF.md missing post-edge \\widehat{\\sigma}|_{\\Lr(u)} projection")

    return failures


def main() -> int:
    verify_tariffs_and_codes()
    verify_cmc_reduction_and_dp()
    failures = check_sources_and_proof_audit()
    if failures:
        for msg in failures:
            print(f"ERROR: {msg}")
        print("FAIL")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
