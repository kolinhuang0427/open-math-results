#!/usr/bin/env python3
"""Exact zero-float verifier for the NP-completeness of Problems
prob:representation_modification and prob:graph_modification in
Klavik & Saumell, arXiv:1406.6228v3 (Section 10, conclusions.tex:70-73, 83-86).

Self-contained reduction:
  INDEPENDENT SET (G, k) -> Longest Run Subsequence (S, ell)
    -> Problem prob:representation_modification (H, R', ell)
    -> Problem prob:graph_modification (H*, R', ell)
where every symbol in S occurs at most twice, ell = n + m - k, and all
intervals are non-degenerate closed intervals with strictly distinct
Fraction endpoints and strictly positive gaps/overlaps (valid for both
closed and open intervals).
"""

from fractions import Fraction
from itertools import combinations
import random


# ---------------------------------------------------------------------------
# 1. Exact Independent Set & String Construction
# ---------------------------------------------------------------------------

def alpha_exact(n, edges):
    """Exact independence number of simple graph G = ({0..n-1}, edges)."""
    adj = [0] * n
    for u, v in edges:
        assert 0 <= u < v < n
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    best = 0
    best_set = []
    for mask in range(1 << n):
        c = mask.bit_count()
        if c <= best:
            continue
        ok = True
        tmp = mask
        while tmp:
            lsb = tmp & -tmp
            u = lsb.bit_length() - 1
            if adj[u] & mask:
                ok = False
                break
            tmp ^= lsb
        if ok:
            best = c
            best_set = [u for u in range(n) if (mask >> u) & 1]
    return best, best_set


def max_vert_minus_edge(n, edges):
    best = -(10 ** 9)
    for mask in range(1 << n):
        ec = sum(1 for u, v in edges if ((mask >> u) & 1) and ((mask >> v) & 1))
        val = mask.bit_count() - ec
        if val > best:
            best = val
    return best


def build_string(n, edges):
    """Construct S = B_0 s_{0,1} s_{0,2} B_1 ... s_{n-2,1} s_{n-2,2} B_{n-1}."""
    assert n >= 1
    inc = [[] for _ in range(n)]
    for ei, (u, v) in enumerate(edges):
        assert 0 <= u < v < n
        sym = f"e{ei}"
        inc[u].append(sym)
        inc[v].append(sym)
    S = []
    for u in range(n):
        S.append(f"v{u}")
        S.extend(inc[u])
        S.append(f"v{u}")
        if u < n - 1:
            S.append(f"s{u}_1")
            S.append(f"s{u}_2")
    return S


def is_run_subseq(seq):
    """True iff every symbol occurs in at most one contiguous run."""
    seen = set()
    prev = None
    for x in seq:
        if x != prev:
            if x in seen:
                return False
            seen.add(x)
            prev = x
    return True


def find_run_violation(S, kept_indices):
    """If S|_{kept_indices} is not a run subsequence, return (i, j, k) with
    i < j < k in kept_indices and S[i] == S[k] != S[j]. Else return None."""
    kept = sorted(kept_indices)
    first_pos = {}
    last_pos = {}
    for idx in kept:
        sym = S[idx]
        if sym not in first_pos:
            first_pos[sym] = idx
        last_pos[sym] = idx
    for j in kept:
        sj = S[j]
        for sym, a in first_pos.items():
            if sym != sj and a < j < last_pos[sym]:
                return (a, j, last_pos[sym])
    return None


def subseq_from_indep_set(n, edges, indep_set):
    """Explicit kept index set K for S realizing length (3n + m - 2 + |I|)."""
    S = build_string(n, edges)
    Iset = set(indep_set)
    # Check independence
    for u, v in edges:
        assert not (u in Iset and v in Iset)
    # Locate positions of each symbol
    pos = {}
    for i, sym in enumerate(S):
        pos.setdefault(sym, []).append(i)
    kept = []
    for u in range(n):
        ps = pos[f"v{u}"]
        assert len(ps) == 2
        if u in Iset:
            kept.extend(ps)
        else:
            kept.append(ps[0])
    for u in range(n - 1):
        kept.append(pos[f"s{u}_1"][0])
        kept.append(pos[f"s{u}_2"][0])
    for ei, (u, v) in enumerate(edges):
        ps = pos[f"e{ei}"]
        assert len(ps) == 2
        # ps[0] lies in B_u, ps[1] lies in B_v
        if u not in Iset:
            kept.append(ps[0])
        else:
            assert v not in Iset
            kept.append(ps[1])
    kept.sort()
    assert is_run_subseq([S[i] for i in kept])
    assert len(kept) == 3 * n + len(edges) - 2 + len(Iset)
    return kept


def exact_lrs_length(S):
    """Exact max length of a run subsequence when every symbol occurs <= 2 times."""
    pos = {}
    for i, x in enumerate(S):
        pos.setdefault(x, []).append(i)
    for x, ps in pos.items():
        assert 1 <= len(ps) <= 2
    pairs = sorted((ps[0], ps[1], x) for x, ps in pos.items() if len(ps) == 2)
    best = [0]

    def bt(idx, chosen):
        # Score given chosen disjoint pairs (no other pair chosen)
        score = 0
        chosen_syms = {x for _, _, x in chosen}
        for x, ps in pos.items():
            if x in chosen_syms:
                score += 2
            else:
                for p in ps:
                    if not any(a < p < b for a, b, _ in chosen):
                        score += 1
                        break
        if score > best[0]:
            best[0] = score
        # Upper bound: each remaining pair can raise score by at most +1
        if score + (len(pairs) - idx) <= best[0]:
            return
        for j in range(idx, len(pairs)):
            a, b, x = pairs[j]
            if all(b < ca or cb < a for ca, cb, _ in chosen):
                chosen.append((a, b, x))
                bt(j + 1, chosen)
                chosen.pop()

    bt(0, [])
    return best[0]


def verify_separator_restoration(S, kept_indices, edges):
    """If an edge symbol e=(u,v) appears twice in kept_indices, prove deleting
    its second occurrence and inserting s_{u,1}, s_{u,2} gives a strictly longer
    valid run subsequence."""
    pos = {}
    for i, sym in enumerate(S):
        pos.setdefault(sym, []).append(i)
    kept = set(kept_indices)
    assert is_run_subseq([S[i] for i in sorted(kept)])
    for ei, (u, v) in enumerate(edges):
        p0, p1 = pos[f"e{ei}"]
        if p0 in kept and p1 in kept:
            s1 = pos[f"s{u}_1"][0]
            s2 = pos[f"s{u}_2"][0]
            assert p0 < s1 < s2 < p1
            assert s1 not in kept and s2 not in kept
            new_kept = (kept - {p1}) | {s1, s2}
            assert len(new_kept) == len(kept) + 1
            assert is_run_subseq([S[i] for i in sorted(new_kept)])
            return True
    return False


# ---------------------------------------------------------------------------
# 2. Interval Graph & Partial Representation Helpers (Exact Fraction)
# ---------------------------------------------------------------------------

def build_H(S, twins=1):
    """Build connected interval graph H (twins=1 for prob:representation_modification,
    twins=ell+1 for prob:graph_modification) and partial representation R'."""
    N = len(S)
    syms = sorted(set(S))
    V = set()
    adj = {}

    def add_v(v):
        V.add(v)
        adj.setdefault(v, set())

    def add_e(a, b):
        assert a != b
        adj[a].add(b)
        adj[b].add(a)

    P = [f"p{i}" for i in range(N)]
    for v in P:
        add_v(v)
    W = {}
    for sig in syms:
        W[sig] = [f"w_{sig}_{t}" for t in range(twins)]
        for w in W[sig]:
            add_v(w)
        for t1, t2 in combinations(W[sig], 2):
            add_e(t1, t2)
    U = [f"u_{t}" for t in range(twins)]
    for u in U:
        add_v(u)
    for t1, t2 in combinations(U, 2):
        add_e(t1, t2)

    for i, sig in enumerate(S):
        for w in W[sig]:
            add_e(f"p{i}", w)
    all_non_u = [v for v in V if v not in U]
    for u in U:
        for v in all_non_u:
            add_e(u, v)

    # 1-based positions i+1 give [2*(i+1), 2*(i+1)+1]
    R_prime = {f"p{i}": (Fraction(2 * (i + 1)), Fraction(2 * (i + 1) + 1)) for i in range(N)}
    return V, adj, P, W, U, syms, R_prime


def is_connected(V, adj):
    if not V:
        return True
    start = next(iter(V))
    seen = {start}
    stack = [start]
    while stack:
        x = stack.pop()
        for y in adj[x]:
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return seen == V


def verify_interval_rep(V, adj, R, R_prime=None, require_distinct_endpoints=True, strict_open=True):
    """Exact Fraction verification. When strict_open=True, verifies non-degeneracy
    (lo < hi) and strict positivity of all gaps/overlaps (valid for BOTH closed
    and open intervals)."""
    assert set(R.keys()) == set(V), (set(R.keys()) ^ set(V))
    if R_prime is not None:
        for p, iv in R_prime.items():
            assert p in R and R[p] == iv, f"Pre-drawn mismatch at {p}: {R.get(p)} vs {iv}"
    endpoints = []
    for v in V:
        lo, hi = R[v]
        assert isinstance(lo, Fraction) and isinstance(hi, Fraction)
        if strict_open:
            assert lo < hi, f"Degenerate interval for {v}: {(lo, hi)}"
        else:
            assert lo <= hi, f"Invalid interval for {v}: {(lo, hi)}"
        endpoints.append(lo)
        endpoints.append(hi)
    if require_distinct_endpoints:
        assert len(endpoints) == len(set(endpoints)), "Endpoints not strictly distinct!"
    vlist = sorted(V)
    for i in range(len(vlist)):
        a = vlist[i]
        la, ra = R[a]
        for j in range(i + 1, len(vlist)):
            b = vlist[j]
            lb, rb = R[b]
            closed_hit = max(la, lb) <= min(ra, rb)
            if strict_open:
                open_hit = max(la, lb) < min(ra, rb)
                assert closed_hit == open_hit, f"Touching boundary for {a}, {b}"
            is_edge = b in adj[a]
            assert closed_hit == is_edge, (
                f"Adjacency mismatch {a} ({la},{ra}) vs {b} ({lb},{rb}): "
                f"hit={closed_hit} edge={is_edge}"
            )


def construct_base_rep(S, V, P, W, U, syms):
    """Explicit interval representation of the entire graph H (ignoring R'),
    proving H is an interval graph."""
    N = len(S)
    twins = len(U)
    step = Fraction(1, 2 * (N + 2) * (twins + 2))
    R = {}
    cur = Fraction(2)
    for sig in syms:
        idxs = [i for i, s in enumerate(S) if s == sig]
        lo = cur
        for i in idxs:
            R[f"p{i}"] = (cur, cur + 1)
            cur += 2
        hi = cur - 1
        for t, w in enumerate(W[sig]):
            R[w] = (lo - (t + 1) * step, hi + (t + 1) * step)
        cur += 2
    for t, u in enumerate(U):
        R[u] = (Fraction(0) - (t + 1) * step, cur + 2 + (t + 1) * step)
    return R


def construct_extending_rep(S, V, P, W, U, syms, R_prime, deleted_vertices, place_freed_leaves=True):
    """Construct exact Fraction extending representation given a valid run
    subsequence on K = [N] \\ {i : p_i in deleted_vertices}."""
    N = len(S)
    twins = len(U)
    deleted = set(deleted_vertices)
    kept_indices = [i for i in range(N) if f"p{i}" not in deleted]
    assert is_run_subseq([S[i] for i in kept_indices])

    delta = Fraction(1, 2 * (N + 2))
    dp = Fraction(1, 2 * (N + 2) * (twins + 2))
    R = {}
    for i in kept_indices:
        R[f"p{i}"] = R_prime[f"p{i}"]

    for sig_idx, sig in enumerate(syms):
        ks = [i for i in kept_indices if S[i] == sig]
        fs = [i for i in range(N) if S[i] == sig and f"p{i}" in deleted]
        if ks:
            a = min(ks) + 1  # 1-based
            b = max(ks) + 1
            if place_freed_leaves:
                for r, fi in enumerate(fs, 1):
                    R[f"p{fi}"] = (
                        Fraction(2 * b + 1) + (2 * r - 1) * delta,
                        Fraction(2 * b + 1) + (2 * r) * delta,
                    )
                q = len(fs)
            else:
                q = 0
            base_lo = Fraction(2 * a)
            base_hi = Fraction(2 * b + 1) + (2 * q + 1) * delta
        else:
            L = Fraction(2 * N + 4 + 2 * sig_idx)
            if place_freed_leaves:
                for r, fi in enumerate(fs, 1):
                    R[f"p{fi}"] = (L + (2 * r - 1) * delta, L + (2 * r) * delta)
                q = len(fs)
            else:
                q = 0
            base_lo = L
            base_hi = L + (2 * q + 1) * delta
        for t, w in enumerate(W[sig]):
            if w not in deleted:
                R[w] = (base_lo - (t + 1) * dp, base_hi + (t + 1) * dp)

    max_coord = Fraction(2 * N + 6 + 2 * len(syms))
    for t, u in enumerate(U):
        if u not in deleted:
            R[u] = (Fraction(0) - (t + 1) * dp, max_coord + (t + 1) * dp)
    return R


def induced_subgraph(V, adj, deleted):
    d = set(deleted)
    V2 = V - d
    adj2 = {v: adj[v] - d for v in V2}
    return V2, adj2


def check_1fat_obstruction(V, adj, R_prime, kept_P, i, j, k, w):
    """Verify (p_i, p_j, p_k, w) is a valid 1-FAT obstruction in (V, adj, R_prime[kept_P])."""
    pi, pj, pk = f"p{i}", f"p{j}", f"p{k}"
    assert pi in kept_P and pj in kept_P and pk in kept_P and w in V
    assert pi in adj[w] and pk in adj[w] and pj not in adj[w]
    assert pj not in adj[pi] and pj not in adj[pk] and pk not in adj[pi]
    li, ri = R_prime[pi]
    lj, rj = R_prime[pj]
    lk, rk = R_prime[pk]
    assert ri < lj and rj < lk


# ---------------------------------------------------------------------------
# 3. Suite 4: Discrete NP-Membership Certificate Check
# ---------------------------------------------------------------------------

def verify_np_certificate(V, adj, R_prime_kept, clique_order, region_idx):
    """Verify polynomial-size NP certificate for extendibility of (V, adj, R_prime_kept):
    - clique_order: list of frozensets C_1..C_r (maximal cliques covering all edges & vertices)
    - region_idx: list of ints rho_1 <= ... <= rho_r giving the elementary region
      of the sorted distinct endpoints e_0 < e_1 < ... < e_{t-1} of R_prime_kept:
        region 0        = (-inf, e_0)
        region 2k+1     = {e_k}
        region 2k+2     = (e_k, e_{k+1})
        region 2t       = (e_{t-1}, +inf)
    Returns a reconstructed exact Fraction representation R extending R_prime_kept.
    """
    r = len(clique_order)
    assert r == len(region_idx) and r >= 1
    for m in range(r - 1):
        assert region_idx[m] <= region_idx[m + 1]
    # 1. Consecutive ones and exact vertex/edge coverage
    all_v = set().union(*clique_order)
    assert all_v == V
    for v in V:
        idxs = [m for m in range(r) if v in clique_order[m]]
        assert idxs and idxs == list(range(idxs[0], idxs[-1] + 1))
    for v in V:
        for u in adj[v]:
            assert any(v in C and u in C for C in clique_order)
    for m in range(r):
        C = clique_order[m]
        for a, b in combinations(C, 2):
            assert b in adj[a]

    # 2. Construct sorted endpoints of R_prime_kept
    pts = sorted({p for iv in R_prime_kept.values() for p in iv})
    t = len(pts)

    # 3. Place exact rational clique points x_0 < x_1 < ... < x_{r-1}
    #    grouped by region
    xs = [None] * r
    m = 0
    while m < r:
        reg = region_idx[m]
        m2 = m
        while m2 < r and region_idx[m2] == reg:
            m2 += 1
        cnt = m2 - m
        if t == 0:
            for d in range(cnt):
                xs[m + d] = Fraction(d)
        elif reg == 0:
            for d in range(cnt):
                xs[m + d] = pts[0] - Fraction(cnt - d)
        elif reg % 2 == 1:
            assert cnt == 1, "At most one clique point at a single endpoint"
            xs[m] = pts[(reg - 1) // 2]
        elif reg == 2 * t:
            for d in range(cnt):
                xs[m + d] = pts[-1] + Fraction(d + 1)
        else:
            k = (reg - 2) // 2
            a, b = pts[k], pts[k + 1]
            for d in range(cnt):
                xs[m + d] = a + (b - a) * Fraction(d + 1, cnt + 1)
        m = m2
    for m in range(r - 1):
        assert xs[m] < xs[m + 1]

    # 4. Check pre-drawn membership matches clique_order exactly
    for p, (lo, hi) in R_prime_kept.items():
        for m in range(r):
            inside = lo <= xs[m] <= hi
            assert inside == (p in clique_order[m])

    # 5. Reconstruct full representation
    R = dict(R_prime_kept)
    for v in V:
        if v not in R:
            idxs = [m for m in range(r) if v in clique_order[m]]
            R[v] = (xs[idxs[0]], xs[idxs[-1]])
    verify_interval_rep(V, adj, R, R_prime=R_prime_kept, require_distinct_endpoints=False, strict_open=False)
    return R


# ---------------------------------------------------------------------------
# Run All Suites
# ---------------------------------------------------------------------------

def main():
    named_graphs = [
        ("K1", 1, []),
        ("K2_bar", 2, []),
        ("K2", 2, [(0, 1)]),
        ("K2_u_K1", 3, [(0, 1)]),
        ("P3", 3, [(0, 1), (1, 2)]),
        ("K3", 3, [(0, 1), (1, 2), (0, 2)]),
        ("K2_u_K2", 4, [(0, 1), (2, 3)]),
        ("C4", 4, [(0, 1), (1, 2), (2, 3), (0, 3)]),
        ("paw", 4, [(0, 1), (1, 2), (0, 2), (2, 3)]),
        ("diamond", 4, [(0, 1), (1, 2), (0, 2), (1, 3), (2, 3)]),
        ("K4", 4, list(combinations(range(4), 2))),
        ("C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)]),
        ("house", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4), (0, 2)]),
        ("bull", 5, [(0, 1), (1, 2), (0, 2), (0, 3), (1, 4)]),
        ("K23", 5, [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)]),
    ]
    rng = random.Random(14066228)
    rand_graphs = []
    for t in range(45):
        n = rng.randint(2, 6)
        p = rng.randint(15, 85)
        edges = [(u, v) for u, v in combinations(range(n), 2) if rng.randint(1, 100) <= p]
        if len(edges) <= 8:
            rand_graphs.append((f"rand_{t}", n, edges))

    all_graphs = named_graphs + rand_graphs

    # Suite 1: LRS exact reduction
    sep_restorations_checked = 0
    for name, n, edges in all_graphs:
        m = len(edges)
        a, Istar = alpha_exact(n, edges)
        assert max_vert_minus_edge(n, edges) == a, f"alpha != max(|I|-|E(I)|) on {name}"
        S = build_string(n, edges)
        assert len(S) == 4 * n + 2 * m - 2
        Kstar = subseq_from_indep_set(n, edges, Istar)
        assert len(Kstar) == 3 * n + m - 2 + a
        lrs = exact_lrs_length(S)
        assert lrs == 3 * n + m - 2 + a, f"LRS mismatch on {name}: {lrs} vs {3*n+m-2+a}"
        # Check separator restoration on a synthetic subset keeping both copies of an edge
        if edges:
            pos = {}
            for idx, sym in enumerate(S):
                pos.setdefault(sym, []).append(idx)
            p0, p1 = pos["e0"]
            assert verify_separator_restoration(S, {p0, p1}, edges)
            sep_restorations_checked += 1
    print(f"Suite 1 PASS: {len(all_graphs)} graphs exact LRS = 3n+m-2+alpha(G), {sep_restorations_checked} separator-restoration checks")

    # Suite 2: Problem prob:representation_modification (H, R', ell)
    s2_ext_ok = 0
    s2_obs_ok = 0
    for name, n, edges in named_graphs[:12] + rand_graphs[:18]:
        m = len(edges)
        a, Istar = alpha_exact(n, edges)
        S = build_string(n, edges)
        N = len(S)
        ell = n + m - a
        assert ell >= 0
        V, adj, P, W, U, syms, R_prime = build_H(S, twins=1)
        assert is_connected(V, adj)
        # H itself is an interval graph
        R_base = construct_base_rep(S, V, P, W, U, syms)
        verify_interval_rep(V, adj, R_base, R_prime=None, require_distinct_endpoints=True)
        # R' represents H[P] (edgeless)
        Vp, adjp = induced_subgraph(V, adj, V - set(P))
        verify_interval_rep(Vp, adjp, R_prime, R_prime=R_prime, require_distinct_endpoints=True)
        # Optimal YES witness at k = a (ell = n + m - a)
        Kstar = set(subseq_from_indep_set(n, edges, Istar))
        Fstar = {f"p{i}" for i in range(N) if i not in Kstar}
        assert len(Fstar) == ell
        R_ext = construct_extending_rep(S, V, P, W, U, syms, R_prime, Fstar, place_freed_leaves=True)
        R_kept = {p: R_prime[p] for p in P if p not in Fstar}
        verify_interval_rep(V, adj, R_ext, R_prime=R_kept, require_distinct_endpoints=True)
        s2_ext_ok += 1

        # Exhaustive check for small N <= 10 (K1, K2_bar, K2, K2_u_K1? K2_u_K1 has N=12)
        if N <= 10:
            for r in range(N + 1):
                for Ftuple in combinations(range(N), r):
                    F = {f"p{i}" for i in Ftuple}
                    K = [i for i in range(N) if i not in Ftuple]
                    viol = find_run_violation(S, K)
                    if viol is None:
                        Re = construct_extending_rep(S, V, P, W, U, syms, R_prime, F, place_freed_leaves=True)
                        Rk = {p: R_prime[p] for p in P if p not in F}
                        verify_interval_rep(V, adj, Re, R_prime=Rk, require_distinct_endpoints=True)
                        s2_ext_ok += 1
                    else:
                        i, j, k = viol
                        check_1fat_obstruction(V, adj, R_prime, set(P) - F, i, j, k, W[S[i]][0])
                        assert r < ell or not is_run_subseq([S[x] for x in K])
                        s2_obs_ok += 1
        else:
            # Verify NO at budget ell - 1 via exact_lrs_length, plus 40 random subsets
            assert exact_lrs_length(S) == N - ell
            for _ in range(40):
                r = rng.randint(0, N)
                Ftuple = rng.sample(range(N), r)
                F = {f"p{i}" for i in Ftuple}
                K = [i for i in range(N) if i not in Ftuple]
                viol = find_run_violation(S, K)
                if viol is None:
                    Re = construct_extending_rep(S, V, P, W, U, syms, R_prime, F, place_freed_leaves=True)
                    Rk = {p: R_prime[p] for p in P if p not in F}
                    verify_interval_rep(V, adj, Re, R_prime=Rk, require_distinct_endpoints=True)
                    s2_ext_ok += 1
                else:
                    i, j, k = viol
                    check_1fat_obstruction(V, adj, R_prime, set(P) - F, i, j, k, W[S[i]][0])
                    s2_obs_ok += 1
    print(f"Suite 2 PASS: {s2_ext_ok} exact Fraction extensions + {s2_obs_ok} 1-FAT obstruction certs (exhaustive for N<=10)")

    # Suite 3: Problem prob:graph_modification (H*, R', ell)
    s3_ext_ok = 0
    s3_obs_ok = 0
    for name, n, edges in named_graphs[:11] + rand_graphs[:10]:
        m = len(edges)
        a, Istar = alpha_exact(n, edges)
        S = build_string(n, edges)
        N = len(S)
        ell = n + m - a
        V, adj, P, W, U, syms, R_prime = build_H(S, twins=ell + 1)
        assert is_connected(V, adj)
        # H* itself is an interval graph
        R_base = construct_base_rep(S, V, P, W, U, syms)
        verify_interval_rep(V, adj, R_base, R_prime=None, require_distinct_endpoints=True)
        # Optimal YES witness D = Fstar
        Kstar = set(subseq_from_indep_set(n, edges, Istar))
        Dstar = {f"p{i}" for i in range(N) if i not in Kstar}
        assert len(Dstar) == ell
        V2, adj2 = induced_subgraph(V, adj, Dstar)
        assert is_connected(V2, adj2)
        R_ext = construct_extending_rep(S, V, P, W, U, syms, R_prime, Dstar, place_freed_leaves=False)
        R_kept = {p: R_prime[p] for p in P if p not in Dstar}
        verify_interval_rep(V2, adj2, R_ext, R_prime=R_kept, require_distinct_endpoints=True)
        s3_ext_ok += 1

        # Also test deleting redundant twins (up to ell) from W and U on top of Dstar
        if ell > 0:
            non_P = sorted(V - set(P))
            for _ in range(5):
                D_mix = set(Dstar) | set(rng.sample(non_P, rng.randint(1, min(ell, len(non_P)))))
                Vm, adjm = induced_subgraph(V, adj, D_mix)
                Rm = construct_extending_rep(S, V, P, W, U, syms, R_prime, D_mix, place_freed_leaves=False)
                verify_interval_rep(Vm, adjm, Rm, R_prime=R_kept, require_distinct_endpoints=True)
                s3_ext_ok += 1

        # Verify random vertex deletions D of size <= ell (including deleting vertices from W and U!)
        non_P = sorted(V - set(P))
        if ell > 0:
            # Test a deletion set consisting purely of non-P vertices
            D_nonp = set(rng.sample(non_P, min(ell, len(non_P))))
            for sig in syms:
                assert any(w not in D_nonp for w in W[sig])
            assert any(u not in D_nonp for u in U)
            K = [i for i in range(N) if f"p{i}" not in D_nonp]
            viol = find_run_violation(S, K)
            if viol is None:
                Vd, adjd = induced_subgraph(V, adj, D_nonp)
                Re = construct_extending_rep(S, V, P, W, U, syms, R_prime, D_nonp, place_freed_leaves=False)
                verify_interval_rep(Vd, adjd, Re, R_prime=R_prime, require_distinct_endpoints=True)
                s3_ext_ok += 1
            else:
                i, j, k = viol
                surv_w = next(w for w in W[S[i]] if w not in D_nonp)
                Vd, adjd = induced_subgraph(V, adj, D_nonp)
                check_1fat_obstruction(Vd, adjd, R_prime, set(P), i, j, k, surv_w)
                s3_obs_ok += 1

            # Test 20 mixed deletion sets D of size <= ell
            Vlist = sorted(V)
            for _ in range(20):
                dsize = rng.randint(0, ell)
                D = set(rng.sample(Vlist, dsize))
                K = [i for i in range(N) if f"p{i}" not in D]
                viol = find_run_violation(S, K)
                Vd, adjd = induced_subgraph(V, adj, D)
                kept_P = {p for p in P if p not in D}
                if viol is None:
                    Re = construct_extending_rep(S, V, P, W, U, syms, R_prime, D, place_freed_leaves=False)
                    Rk = {p: R_prime[p] for p in kept_P}
                    verify_interval_rep(Vd, adjd, Re, R_prime=Rk, require_distinct_endpoints=True)
                    s3_ext_ok += 1
                else:
                    i, j, k = viol
                    surv_w = next(w for w in W[S[i]] if w not in D)
                    check_1fat_obstruction(Vd, adjd, R_prime, kept_P, i, j, k, surv_w)
                    s3_obs_ok += 1
    print(f"Suite 3 PASS: {s3_ext_ok} exact Fraction extensions + {s3_obs_ok} surviving-twin 1-FAT obstruction certs")

    # Suite 4: Self-contained NP-membership discrete certificate check
    # Test on K1, K2, P3, K3, C4 extending representations by extracting clique order & region_idx
    s4_ok = 0
    for name, n, edges in [("K1", 1, []), ("K2", 2, [(0, 1)]), ("P3", 3, [(0, 1), (1, 2)]), ("K3", 3, [(0, 1), (1, 2), (0, 2)]), ("C4", 4, [(0, 1), (1, 2), (2, 3), (0, 3)])]:
        m = len(edges)
        a, Istar = alpha_exact(n, edges)
        S = build_string(n, edges)
        N = len(S)
        V, adj, P, W, U, syms, R_prime = build_H(S, twins=1)
        Kstar = set(subseq_from_indep_set(n, edges, Istar))
        Fstar = {f"p{i}" for i in range(N) if i not in Kstar}
        R_kept = {p: R_prime[p] for p in P if p not in Fstar}
        R_ext = construct_extending_rep(S, V, P, W, U, syms, R_prime, Fstar, place_freed_leaves=True)
        # Extract maximal cliques ordered by left-to-right sweep of R_ext
        ev_pts = sorted({pt for iv in R_ext.values() for pt in iv})
        cand_pts = []
        for idx, pt in enumerate(ev_pts):
            cand_pts.append(pt)
            if idx + 1 < len(ev_pts):
                cand_pts.append((pt + ev_pts[idx + 1]) * Fraction(1, 2))
        raw_cliques = []
        for x in cand_pts:
            C = frozenset(v for v, (lo, hi) in R_ext.items() if lo <= x <= hi)
            if C:
                raw_cliques.append((x, C))
        # Filter to maximal cliques (dedup keeping one x per maximal clique)
        max_set = {C for _, C in raw_cliques if not any(C < C2 for _, C2 in raw_cliques)}
        seen = set()
        clique_order = []
        cx = []
        for x, C in raw_cliques:
            if C in max_set and C not in seen:
                seen.add(C)
                clique_order.append(C)
                cx.append(x)
        # Compute region_idx relative to sorted endpoints of R_kept
        pts = sorted({pt for iv in R_kept.values() for pt in iv})
        region_idx = []
        for x in cx:
            if not pts:
                region_idx.append(0)
            elif x < pts[0]:
                region_idx.append(0)
            elif x > pts[-1]:
                region_idx.append(2 * len(pts))
            else:
                placed = False
                for idx, pt in enumerate(pts):
                    if x == pt:
                        region_idx.append(2 * idx + 1)
                        placed = True
                        break
                    if idx + 1 < len(pts) and pt < x < pts[idx + 1]:
                        region_idx.append(2 * idx + 2)
                        placed = True
                        break
                assert placed
        verify_np_certificate(V, adj, R_kept, clique_order, region_idx)
        s4_ok += 1
    print(f"Suite 4 PASS: {s4_ok}/{s4_ok} discrete NP certificates reconstructed and verified")

    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
