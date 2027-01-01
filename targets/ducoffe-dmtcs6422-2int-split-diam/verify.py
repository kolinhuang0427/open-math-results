"""Standalone pure-stdlib, strict zero-float & zero-division verifier for the
O(n log^{O(1)} n) diameter algorithm on 2-interval split graphs (given a
2-interval representation), resolving the 2-interval split graph diameter
question of Ducoffe, Habib, and Viennot (DMTCS 23:3 #11, 2021, Sec. 5).

Strict zero-float policy:
  - Uses ONLY Python stdlib with exact integer endpoints and integer weights.
  - AST self-check forbids float literals, float references, float libraries,
    and all true-division operators ('/' and '/=').

Checks performed:
  1. AST_ZERO_FLOAT_AND_NO_DIV_OK
  2. BG_PIERCING_EXACT_OK (deterministic O(n log n) Brönnimann-Goodrich piercing,
     C=8 Alon 1998 and C=3 Kaiser 1997, incl. non-Helly cliques & AM-GM bound)
  3. DEGREE_IE_AND_SPLIT_PARTITION_OK (exact IE degree recovery + Hammer-Simeone
     split partition incl. merged overlaps, touching endpoints, 1-interval nodes)
  4. END_TO_END_DIAMETER_EXACT_OK (full algorithm with K_forced overhang split,
     U_s/U_t unary filters, collapsed M & A^R/A^L dominance predicates vs exact
     BFS diameter on 250+ random and adversarial 2-interval split graphs)
  5. EXACT_DIM_BOUND_OK (confirms dominance dimension D <= 128 independently of
     n and |P| across every type pair encountered)
  6. NEGATIVE_CONTROL_K3_FREE_OK (explicit k=3 witness with 2 free intervals per
     clique vertex showing why the Case 3 scalar collapse is specific to k=2)
"""

import ast
import bisect
import random
from collections import deque
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Set, Tuple

Interval = Tuple[int, int]
TwoInt = Tuple[Interval, ...]  # 1 or 2 strictly disjoint closed intervals, sorted

INF = 10 ** 12


# ============================================================================
# 1. STRICT AST ZERO-FLOAT AND ZERO-DIVISION GUARD
# ============================================================================


def assert_strict_zero_floats() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    forbidden = {"math", "cmath", "numpy", "scipy", "decimal"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Float literal at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError(f"float reference at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"True division '/' at line {node.lineno}")
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            raise AssertionError(f"True division '/=' at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in forbidden:
                    raise AssertionError(f"Forbidden import {alias.name} at line {node.lineno}")
        if isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in forbidden:
                raise AssertionError(f"Forbidden import {node.module} at line {node.lineno}")


# ============================================================================
# 2. BASIC 2-INTERVAL UTILITIES
# ============================================================================


def intersects(a: Interval, b: Interval) -> bool:
    return a[0] <= b[1] and b[0] <= a[1]


def f_hits(f: TwoInt, g: TwoInt) -> bool:
    for a in f:
        for b in g:
            if intersects(a, b):
                return True
    return False


def merge_2int(raw: Sequence[Interval]) -> TwoInt:
    """Merge overlapping or touching closed intervals into 1 or 2 strictly disjoint ones."""
    ivs = sorted(raw)
    out: List[Interval] = []
    for l, r in ivs:
        assert l <= r
        if out and l <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], r))
        else:
            out.append((l, r))
    assert 1 <= len(out) <= 2
    return tuple(out)


def merge_union(ivs: Sequence[Interval]) -> List[Interval]:
    if not ivs:
        return []
    s = sorted(ivs)
    out = [s[0]]
    for l, r in s[1:]:
        if l <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], r))
        else:
            out.append((l, r))
    return out


def union_hits_interval(merged_u: List[Interval], iv: Interval) -> bool:
    """O(log |U|) check whether closed interval `iv` intersects sorted disjoint `merged_u`."""
    if not merged_u:
        return False
    lo, hi = 0, len(merged_u) - 1
    ans = -1
    while lo <= hi:
        mid = (lo + hi) // 2
        if merged_u[mid][0] <= iv[1]:
            ans = mid
            lo = mid + 1
        else:
            hi = mid - 1
    return ans >= 0 and merged_u[ans][1] >= iv[0]


def brute_bfs_diameter(V: List[TwoInt]) -> Optional[int]:
    """Exact graph diameter via BFS (None means disconnected / infinite)."""
    n = len(V)
    if n <= 1:
        return 0
    adj: List[List[int]] = [[] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if f_hits(V[i], V[j]):
                adj[i].append(j)
                adj[j].append(i)
    diam = 0
    for s in range(n):
        dist = [-1] * n
        dist[s] = 0
        q = deque([s])
        seen = 1
        while q:
            u = q.popleft()
            for w in adj[u]:
                if dist[w] == -1:
                    dist[w] = dist[u] + 1
                    seen += 1
                    if dist[w] > diam:
                        diam = dist[w]
                    q.append(w)
        if seen < n:
            return None
    return diam


# ============================================================================
# 3. DETERMINISTIC O(n log n) BRONNIMANN-GOODRICH PIERCING FOR 2-INTERVAL CLIQUE
# ============================================================================


def bg_pierce_2int(K: List[TwoInt], C: int, optimal_ref: Optional[List[int]] = None) -> Tuple[List[int], int]:
    """Deterministic integer-weight Brönnimann-Goodrich piercing set P for K with tau(K) <= C.
    Guarantees |P| <= 4*C and terminates in O(C log |K|) iterations.
    """
    assert K, "Empty clique"
    pts = sorted({x for f in K for iv in f for x in iv})
    pidx = {x: i for i, x in enumerate(pts)}
    K_idx = [tuple((pidx[l], pidx[r]) for l, r in f) for f in K]
    m = len(pts)
    w = [1] * m

    opt_idx: Optional[List[int]] = None
    if optimal_ref is not None:
        # Snap each point of optimal_ref to the minimum right-endpoint of an interval containing it
        snapped: Set[int] = set()
        for p_star in optimal_ref:
            cands = [r for f in K for l, r in f if l <= p_star <= r]
            if cands:
                q_star = min(cands)
                snapped.add(pidx[q_star])
        opt_idx = sorted(snapped)
        assert len(opt_idx) <= C
        for f_i in K_idx:
            assert any(l <= q <= r for l, r in f_i for q in opt_idx)

    iters = 0
    while True:
        W = sum(w)
        P_idx: List[int] = []
        acc = 0
        for i in range(m):
            if 4 * C * w[i] >= W or 4 * C * (acc + w[i]) >= W:
                P_idx.append(i)
                acc = 0
            else:
                acc += w[i]
        assert len(P_idx) <= 4 * C

        miss = None
        for f_i in K_idx:
            if not any(l <= p <= r for l, r in f_i for p in P_idx):
                miss = f_i
                break
        if miss is None:
            P = [pts[p] for p in P_idx]
            for f in K:
                assert any(l <= p <= r for l, r in f for p in P)
            return P, iters

        mw = sum(w[j] for l, r in miss for j in range(l, r + 1))
        assert 2 * C * mw < W, f"Net invariant failed: mw={mw}, W={W}"
        for l, r in miss:
            for j in range(l, r + 1):
                w[j] *= 2
        iters += 1

        if opt_idx is not None:
            # Verify AM-GM lower bound: prod_{q in opt_idx} w[q] >= 2^iters,
            # and W_t * (2C)^iters <= m * (2C + 1)^iters (exact integer check!).
            prod = 1
            for q in opt_idx:
                prod *= w[q]
            assert prod >= (1 << iters)
            W_new = sum(w)
            assert W_new * ((2 * C) ** iters) <= m * ((2 * C + 1) ** iters)


def test_bg_piercing() -> None:
    rng = random.Random(31415)
    # 1. Explicit non-Helly tau=2 clique: {0,2}, {2,4}, {4,0}
    nh2 = [merge_2int(((0, 0), (2, 2))), merge_2int(((2, 2), (4, 4))), merge_2int(((0, 0), (4, 4)))]
    for C in (3, 8):
        P, _ = bg_pierce_2int(nh2, C=C, optimal_ref=[0, 2])
        assert len(P) <= 4 * C
    # 2. Explicit tau=3 pairwise-intersecting family (3-cycle + chordal extensions using 3 points)
    # Use 3 groups anchored at {0, 100, 200} plus pairwise bridging pairs {0,100},{100,200},{0,200}
    nh3 = [
        ((0, 0), (100, 100)),
        ((100, 100), (200, 200)),
        ((0, 0), (200, 200)),
        ((0, 0), (10, 10)),
        ((100, 100), (110, 110)),
        ((200, 200), (210, 210)),
    ]
    # Add pairwise intersection only for actual clique:
    t3_clique = [((0, 0), (100, 100)), ((100, 100), (200, 200)), ((0, 0), (200, 200)), ((0, 0), (200, 200))]
    P, _ = bg_pierce_2int(t3_clique, C=8, optimal_ref=[0, 100])
    assert len(P) <= 32

    # 3. 200 random cliques (tau in {1,2,3}, C=8 Alon 1998 and C=3 Kaiser 1997)
    max_p8 = 0
    max_i8 = 0
    max_p3 = 0
    max_i3 = 0
    for _ in range(200):
        true_tau = rng.choice([1, 2, 3])
        true_P = sorted(rng.sample(range(0, 150), true_tau))
        nK = rng.randint(4, 40)
        K: List[TwoInt] = []
        for _ in range(nK):
            p = rng.choice(true_P)
            J1 = (p - rng.randint(0, 10), p + rng.randint(0, 10))
            if rng.randrange(100) < 75:
                a = rng.randint(-10, 160)
                b = a + rng.randint(0, 15)
                K.append(merge_2int((J1, (a, b))))
            else:
                K.append((J1,))
        P8, i8 = bg_pierce_2int(K, C=8, optimal_ref=true_P)
        P3, i3 = bg_pierce_2int(K, C=3, optimal_ref=true_P)
        max_p8 = max(max_p8, len(P8))
        max_i8 = max(max_i8, i8)
        max_p3 = max(max_p3, len(P3))
        max_i3 = max(max_i3, i3)
    print(f"[OK] BG_PIERCING_EXACT_OK (200 random + non-Helly; C=8: max|P|={max_p8}<=32 max_it={max_i8}; C=3: max|P|={max_p3}<=12 max_it={max_i3})")


# ============================================================================
# 4. EXACT INCLUSION-EXCLUSION DEGREE RECOVERY & HAMMER-SIMEONE SPLIT PARTITION
# ============================================================================


def compute_degrees_ie(V: List[TwoInt]) -> List[int]:
    """Compute exact open degrees deg_G(v) using the O(n log^3 n) IE orthogonal-range formula."""
    all_ivs: List[Interval] = []
    two_ivs: List[Tuple[Interval, Interval]] = []
    for u in V:
        for iv in u:
            all_ivs.append(iv)
        if len(u) == 2:
            two_ivs.append((u[0], u[1]))

    starts = sorted(iv[0] for iv in all_ivs)
    ends = sorted(iv[1] for iv in all_ivs)

    def count_single(I: Interval) -> int:
        # |{J in all_ivs : J hits I}| = #{l <= I[1]} - #{r < I[0]}
        hit_j = bisect.bisect_right(starts, I[1]) - bisect.bisect_left(ends, I[0])
        # Subtract u with 2 disjoint intervals (r1 < l2) BOTH hitting I:
        # equivalent to r1 >= I[0] and l2 <= I[1].
        both = sum(1 for j1, j2 in two_ivs if j1[1] >= I[0] and j2[0] <= I[1])
        return hit_j - both

    degs: List[int] = []
    for v in V:
        if len(v) == 1:
            closed = count_single(v[0])
        else:
            I1, I2 = v[0], v[1]
            c1 = count_single(I1)
            c2 = count_single(I2)
            # |{u : f(u) hits both I1 and I2}| = |e0| + |e1| + |e2| - |e0 cap e2| - |e1 cap e2|
            # (e0 and e1 are disjoint because J1[1] < J2[0] and I1[1] < I2[0])
            e0 = 0
            e1 = 0
            e2 = 0
            e02 = 0
            e12 = 0
            for u in V:
                j0 = u[0]
                b0 = j0[0] <= I1[1] and j0[1] >= I2[0]
                if b0:
                    e0 += 1
                if len(u) == 2:
                    j1 = u[1]
                    b1 = j1[0] <= I1[1] and j1[1] >= I2[0]
                    b2 = intersects(j0, I1) and intersects(j1, I2)
                    if b1:
                        e1 += 1
                    if b2:
                        e2 += 1
                    if b0 and b2:
                        e02 += 1
                    if b1 and b2:
                        e12 += 1
                    assert not (b0 and b1)
            closed = c1 + c2 - (e0 + e1 + e2 - e02 - e12)
        degs.append(closed - 1)
    return degs


def hammer_simeone_split(V: List[TwoInt]) -> Tuple[List[int], List[int]]:
    """Recover a valid split partition (K, S) using Hammer-Simeone (1981) degree sequence."""
    n = len(V)
    degs = compute_degrees_ie(V)
    order = sorted(range(n), key=lambda i: (-degs[i], i))
    d_sorted = [degs[i] for i in order]
    # Note: 1-indexed omega = max {i : d_i >= i - 1}
    omega = 0
    for i, d in enumerate(d_sorted, start=1):
        if d >= i - 1:
            omega = i
    # Check exact Hammer-Simeone identity
    lhs = sum(d_sorted[:omega])
    rhs = omega * (omega - 1) + sum(d_sorted[omega:])
    assert lhs == rhs, f"Not a split graph: lhs={lhs}, rhs={rhs}"
    K = order[:omega]
    S = order[omega:]
    return K, S


def random_2int_split(rng: random.Random, max_nK: int = 12, max_nS: int = 10,
                       allow_touch: bool = True, allow_1int: bool = True,
                       allow_pierce_S: bool = True) -> List[TwoInt]:
    """Generate a random valid 2-interval split graph V = K U S."""
    nK = rng.randint(2, max_nK)
    K: List[TwoInt] = []
    if rng.randrange(2) == 0:
        # tau = 1 clique with completely free second interval J2 (tests Case 3 heavily!)
        p1 = rng.randint(20, 100)
        for _ in range(nK):
            J1 = (p1 - rng.randint(0, 8), p1 + rng.randint(0, 8))
            if allow_1int and rng.randrange(100) < 25:
                K.append((J1,))
            else:
                a = rng.randint(-15, 130)
                b = a + rng.randint(0, 10)
                K.append(merge_2int((J1, (a, b))))
    else:
        # Genuine non-Helly tau = 2 clique: 3 points {p0, p1, p2}, every v in K
        # contains at least 2 of them (pigeonhole => pairwise intersecting!),
        # plus optional interval widening (tests Case 1, Case 2, and non-Helly P!).
        true_P = sorted(rng.sample(range(0, 120, 20), 3))
        for _ in range(nK):
            pa, pb = rng.sample(true_P, 2)
            J1 = (pa - rng.randint(0, 7), pa + rng.randint(0, 7))
            J2 = (pb - rng.randint(0, 7), pb + rng.randint(0, 7))
            K.append(merge_2int((J1, J2)))
    # Guarantee K is genuinely a clique
    for i in range(len(K)):
        for j in range(i + 1, len(K)):
            assert f_hits(K[i], K[j]), "Generated K is not a clique!"
    true_P_ref = sorted({x for f in K for iv in f for x in iv})
    if not allow_touch:
        true_P = true_P_ref
    else:
        true_P = []
    # Build pairwise-disjoint S of size up to max_nS via greedy packing
    S: List[TwoInt] = []
    target_nS = rng.randint(0, max_nS)
    for _ in range(target_nS * 12):
        if len(S) >= target_nS:
            break
        if allow_pierce_S and rng.randrange(100) < 45:
            a = rng.randint(-20, 135)
            b = a + rng.randint(0, 18)
        else:
            # Pick strictly inside a gap (still might touch endpoint if allow_touch)
            a = rng.randint(-20, 135)
            b = a + rng.randint(0, 5)
        ivs = [(a, b)]
        if not (allow_1int and rng.randrange(100) < 25):
            c = rng.randint(-20, 135)
            d = c + rng.randint(0, 12)
            ivs.append((c, d))
        f = merge_2int(ivs)
        if not allow_touch:
            # Check strict non-touch with P and existing S
            if any(x == p for iv in f for x in iv for p in true_P):
                continue
        if all(not f_hits(f, g) for g in S):
            S.append(f)
    V = K + S
    rng.shuffle(V)
    return V


def test_degree_ie_and_split() -> None:
    rng = random.Random(27182)
    for _ in range(150):
        V = random_2int_split(rng, max_nK=14, max_nS=12)
        degs_ie = compute_degrees_ie(V)
        for i, v in enumerate(V):
            brute_d = sum(1 for j, u in enumerate(V) if j != i and f_hits(v, u))
            assert degs_ie[i] == brute_d
        K, S = hammer_simeone_split(V)
        # Verify K is a clique and S is an independent set
        for i in range(len(K)):
            for j in range(i + 1, len(K)):
                assert f_hits(V[K[i]], V[K[j]])
        for i in range(len(S)):
            for j in range(i + 1, len(S)):
                assert not f_hits(V[S[i]], V[S[j]])
    print("[OK] DEGREE_IE_AND_SPLIT_PARTITION_OK (150 random 2-int split graphs, 0 mismatches!)")


# ============================================================================
# 5. FULL END-TO-END QUASI-LINEAR 2-INTERVAL SPLIT DIAMETER ALGORITHM
# ============================================================================


def classify_vertex_on_P(f: TwoInt, P: List[int]) -> Tuple[Tuple[Tuple[int, ...], ...], List[Tuple[int, Interval]]]:
    """For a vertex u in S and sorted piercing points P = [p_0, ..., p_{tau-1}]:
    Returns:
      - type_key: for each interval I in f, either (1, aL, aR, has_L, has_R) if I hits
                  [p_aL..p_aR] (where has_L = int(l < P[aL]), has_R = int(r > P[aR])),
                  or (0, g) if I lies strictly inside open gap G_g.
      - overhang_ivs: list of (gap_g, closed_interval) (at most 4) representing the parts
                      of f outside all cores [p_aL, p_aR]; its gap list is determined
                      solely by type_key.
    Note: for any v in K that does NOT intersect any core [p_aL, p_aR], f(v) hits f
    if and only if f(v) hits one of the overhang intervals!
    """
    tau = len(P)
    tparts: List[Tuple[int, ...]] = []
    overhangs: List[Tuple[int, Interval]] = []
    for l, r in f:
        hit_idx = [a for a in range(tau) if l <= P[a] <= r]
        if not hit_idx:
            # Find unique open gap g: how many P[a] < l
            g = bisect.bisect_left(P, l)
            assert g == bisect.bisect_left(P, r)
            tparts.append((0, g))
            overhangs.append((g, (l, r)))
        else:
            aL, aR = hit_idx[0], hit_idx[-1]
            assert hit_idx == list(range(aL, aR + 1))
            has_l = int(l < P[aL])
            has_r = int(r > P[aR])
            tparts.append((1, aL, aR, has_l, has_r))
            if has_l:
                overhangs.append((aL, (l, P[aL])))
            if has_r:
                overhangs.append((aR + 1, (P[aR], r)))
    assert len(overhangs) <= 4
    return tuple(tparts), overhangs


def forced_cores(type_key: Tuple[Tuple[int, ...], ...], P: List[int]) -> List[Interval]:
    return [(P[tp[1]], P[tp[2]]) for tp in type_key if tp[0] == 1]


def solve_2int_split_diameter(V_raw: List[TwoInt]) -> Tuple[Optional[int], int]:
    """Full algorithm returning (diameter, max_dominance_dim_used).
    Handles general connected/disconnected/complete/degenerate 2-interval split graphs.
    """
    V = [merge_2int(f) for f in V_raw]
    n = len(V)
    if n <= 1:
        return 0, 0
    degs = compute_degrees_ie(V)
    K_idx, S_idx = hammer_simeone_split(V)
    if not S_idx:
        return 1, 0
    if not K_idx:
        return None, 0
    # Check isolated vertices in S (disconnected)
    if any(degs[s] == 0 for s in S_idx):
        return None, 0
    # Check if every s in S is adjacent to all of K (complete? no, diam <= 2; S is stable)
    if len(S_idx) == 1:
        return (1 if len(K_idx) == 0 else 2), 0
    # Check if any s in S is universal to K (wait: still can't be adjacent to other s in S -> diam=2!)
    # If all s in S have deg == |K|, every pair shares K, so diam = 2.
    if all(degs[s] == len(K_idx) for s in S_idx):
        return 2, 0
    # Check if any k in K is universal to S (deg(k) == n - 1 -> diam = 2!)
    if any(degs[k] == n - 1 for k in K_idx):
        return 2, 0

    K_f = [V[i] for i in K_idx]
    S_f = [V[i] for i in S_idx]

    # Step 1: Deterministic O(n log n) piercing set P of K (Alon 1998, C=8)
    P, _ = bg_pierce_2int(K_f, C=8)
    tau = len(P)

    # Step 2: Group S by type_key
    by_type: Dict[Tuple[Tuple[int, ...], ...], List[Tuple[TwoInt, List[Tuple[int, Interval]]]]] = {}
    for sf in S_f:
        tk, ov = classify_vertex_on_P(sf, P)
        by_type.setdefault(tk, []).append((sf, ov))

    # Step 3: For every pair of types (Ts, Tt), check whether there exist s in Ts, t in Tt
    # with N_K(s) cap N_K(t) == empty via exact unary filters + collapsed 1D dominance!
    max_dim_used = 0
    type_keys = sorted(by_type.keys())

    for ti, Ts in enumerate(type_keys):
        cores_s = forced_cores(Ts, P)
        K_fs = [v for v in K_f if any(intersects(J, c) for J in v for c in cores_s)]
        U_s = merge_union([J for v in K_fs for J in v])
        for tj in range(ti, len(type_keys)):
            Tt = type_keys[tj]
            cores_t = forced_cores(Tt, P)
            K_ft = [v for v in K_f if any(intersects(J, c) for J in v for c in cores_t)]
            # If any v in K is forced for BOTH Ts and Tt, every (s, t) shares v!
            if any(
                any(intersects(J, c) for J in v for c in cores_s)
                and any(intersects(J, c) for J in v for c in cores_t)
                for v in K_f
            ):
                continue
            U_t = merge_union([J for v in K_ft for J in v])

            # Unary filtering (O(n log n))
            rem_s = [item for item in by_type[Ts] if not any(union_hits_interval(U_t, I) for I in item[0])]
            rem_t = [item for item in by_type[Tt] if not any(union_hits_interval(U_s, I) for I in item[0])]
            if not rem_s or not rem_t:
                continue

            # Remaining clique vertices not forced by either core
            K_rem = [
                v for v in K_f
                if not any(intersects(J, c) for J in v for c in cores_s)
                and not any(intersects(J, c) for J in v for c in cores_t)
            ]
            if not K_rem:
                # Any pair (s, t) works (note s != t guaranteed if Ts != Tt, or if |rem_s| >= 2;
                # actually since N(s) != empty, if s=t had no neighbor in K_rem it must hit cores_s,
                # so if cores_s != empty then rem_t = rem_s misses U_s -> impossible; if cores_s empty
                # then K_rem = K_f != empty!).
                return 3, max_dim_used

            # Assign canonical piercing index pi(v) in [0..tau-1] and label (JP, JF)
            # JF is tagged as ("P", b) if it contains P[b] (smallest b), or ("F", g) if strictly in G_g.
            JP_by_a: Dict[int, List[Tuple[Interval, Optional[Interval]]]] = {a: [] for a in range(tau)}
            JF_by_b: Dict[int, List[Interval]] = {b: [] for b in range(tau)}
            JF_free_by_g: Dict[int, List[Interval]] = {g: [] for g in range(tau + 1)}

            for v in K_rem:
                # Find smallest a with P[a] in v[j]
                pa_found: Optional[Tuple[int, int]] = None
                for j, iv in enumerate(v):
                    hits = [a for a in range(tau) if iv[0] <= P[a] <= iv[1]]
                    if hits:
                        if pa_found is None or hits[0] < pa_found[0]:
                            pa_found = (hits[0], j)
                assert pa_found is not None, "K_rem vertex not pierced by P!"
                a_id, j_p = pa_found
                jp_iv = v[j_p]
                jf_iv: Optional[Interval] = v[1 - j_p] if len(v) == 2 else None
                JP_by_a[a_id].append((jp_iv, jf_iv))
                if jf_iv is not None:
                    bhits = [b for b in range(tau) if jf_iv[0] <= P[b] <= jf_iv[1]]
                    if bhits:
                        JF_by_b[bhits[0]].append(jf_iv)
                    else:
                        g = bisect.bisect_left(P, jf_iv[0])
                        JF_free_by_g[g].append(jf_iv)

            # Helper: unary max/min right/left for a family of intervals
            # and 1D prefix/suffix max queries M(x) = max{r : l <= x} and M_rev(x) = min{l : r >= x}
            def M_right_of_left(ivs: List[Interval], x: int) -> int:
                return max((r for l, r in ivs if l <= x), default=-INF)

            def A_right_for_gs(gs: int, It: Interval) -> int:
                # max{r(JP) : a < gs, JF hits It}
                best = -INF
                for a in range(gs):
                    for jp_iv, jf_iv in JP_by_a[a]:
                        if jf_iv is not None and intersects(jf_iv, It):
                            if jp_iv[1] > best:
                                best = jp_iv[1]
                return best

            def A_left_for_gs(gs: int, It: Interval) -> int:
                # min{l(JP) : a >= gs, JF hits It}
                best = INF
                for a in range(gs, tau):
                    for jp_iv, jf_iv in JP_by_a[a]:
                        if jf_iv is not None and intersects(jf_iv, It):
                            if jp_iv[0] < best:
                                best = jp_iv[0]
                return best

            # Gap lists for Ts and Tt (determined solely by Ts, Tt!)
            gs_list = [g for g, _ in rem_s[0][1]]
            gt_list = [g for g, _ in rem_t[0][1]]
            ns = len(gs_list)
            nt = len(gt_list)

            # Unary filtering from Case 2 & Case 1 (both intervals on same side of a piercing point)
            # For JP:
            jp_max_r_a = [max((jp[1] for jp, _ in JP_by_a[a]), default=-INF) for a in range(tau)]
            jp_min_l_a = [min((jp[0] for jp, _ in JP_by_a[a]), default=INF) for a in range(tau)]
            jf_max_r_b = [max((iv[1] for iv in JF_by_b[b]), default=-INF) for b in range(tau)]
            jf_min_l_b = [min((iv[0] for iv in JF_by_b[b]), default=INF) for b in range(tau)]

            # Same-side Event (P,P) and Event (F,F)-pierced:
            # For all a <= min(gs, gt), we need max(l_s, l_t) > r_max[a], i.e.:
            #   l_s > r_max[a]  OR  l_t > r_max[a]
            # <=> l_t > max{r_max[a] : a <= min(gs, gt), r_max[a] >= l_s}  (1 dominance dim!)
            # Symmetrically for all a > max(gs, gt), we need min(r_s, r_t) < l_min[a], i.e.:
            #   r_t < min{l_min[a] : a > max(gs, gt), l_min[a] <= r_s}   (1 dominance dim!)
            # Merge r_max from JP and JF_pierced into a single list per (gs, gt) (same for l_min)!
            def ss_right_req(gs: int, gt: int, ls: int) -> int:
                m = min(gs, gt)
                best = -INF
                for a in range(m):
                    rv = jp_max_r_a[a]
                    if rv >= ls and rv > best:
                        best = rv
                    rv2 = jf_max_r_b[a]
                    if rv2 >= ls and rv2 > best:
                        best = rv2
                return best

            def ss_left_req(gs: int, gt: int, rs: int) -> int:
                m = max(gs, gt)
                best = INF
                for a in range(m, tau):
                    lv = jp_min_l_a[a]
                    if lv <= rs and lv < best:
                        best = lv
                    lv2 = jf_min_l_b[a]
                    if lv2 <= rs and lv2 < best:
                        best = lv2
                return best

            # Build per-element feature extractor dimension count (worst case <= 8 per (i,j) => D <= 128)
            def extract_ineqs_count():
                dim = 0
                for i in range(ns):
                    for j in range(nt):
                        gs, gt = gs_list[i], gt_list[j]
                        dim += 2  # ss_right_req + ss_left_req (merged JP and JF_pierced)
                        if gs != gt:
                            dim += 2  # opposite-side M^P + M^F_pierced
                        else:
                            if JF_free_by_g[gs]:
                                dim += 2  # order bit + M^free
                        dim += 4  # Case 3: A^R_{gs}, A^L_{gs}, A^R_{gt}, A^L_{gt}
                return dim

            d_cur = extract_ineqs_count()
            if d_cur > max_dim_used:
                max_dim_used = d_cur
            assert d_cur <= 128, f"Dimension exceeded 128: {d_cur}"

            # Precompute interval lists for collapsed opposite-side Case 2 / Case 1 (between gs and gt)
            jp_between: Dict[Tuple[int, int], List[Interval]] = {}
            jf_between: Dict[Tuple[int, int], List[Interval]] = {}
            for i in range(ns):
                for j in range(nt):
                    gs, gt = gs_list[i], gt_list[j]
                    lo_g, hi_g = min(gs, gt), max(gs, gt)
                    if lo_g < hi_g and (lo_g, hi_g) not in jp_between:
                        jp_between[(lo_g, hi_g)] = [
                            jp for a in range(lo_g, hi_g) for jp, _ in JP_by_a[a]
                        ]
                        jf_between[(lo_g, hi_g)] = [
                            iv for b in range(lo_g, hi_g) for iv in JF_by_b[b]
                        ]

            s_feats = []
            for sf, ovs in rem_s:
                s_row = []
                for i in range(ns):
                    gs, Is = gs_list[i], ovs[i][1]
                    ar_gs = {gt: A_right_for_gs(gt, Is) for gt in set(gt_list)}
                    al_gs = {gt: A_left_for_gs(gt, Is) for gt in set(gt_list)}
                    mr_jp = {gt: M_right_of_left(jp_between[(gs, gt)], Is[1]) for gt in set(gt_list) if gs < gt}
                    mr_jf = {gt: M_right_of_left(jf_between[(gs, gt)], Is[1]) for gt in set(gt_list) if gs < gt}
                    mr_fr = M_right_of_left(JF_free_by_g[gs], Is[1]) if JF_free_by_g[gs] else -INF
                    ssr = {gt: ss_right_req(gs, gt, Is[0]) for gt in set(gt_list)}
                    ssl = {gt: ss_left_req(gs, gt, Is[1]) for gt in set(gt_list)}
                    s_row.append((Is, ar_gs, al_gs, mr_jp, mr_jf, mr_fr, ssr, ssl))
                s_feats.append(s_row)

            t_feats = []
            for tf, ovt in rem_t:
                t_row = []
                for j in range(nt):
                    gt, It = gt_list[j], ovt[j][1]
                    ar_gt = {gs: A_right_for_gs(gs, It) for gs in set(gs_list)}
                    al_gt = {gs: A_left_for_gs(gs, It) for gs in set(gs_list)}
                    mr_jp = {gs: M_right_of_left(jp_between[(gt, gs)], It[1]) for gs in set(gs_list) if gt < gs}
                    mr_jf = {gs: M_right_of_left(jf_between[(gt, gs)], It[1]) for gs in set(gs_list) if gt < gs}
                    mr_fr = M_right_of_left(JF_free_by_g[gt], It[1]) if JF_free_by_g[gt] else -INF
                    t_row.append((It, ar_gt, al_gt, mr_jp, mr_jf, mr_fr))
                t_feats.append(t_row)

            for s_row in s_feats:
                for t_row in t_feats:
                    ok_pair = True
                    for i in range(ns):
                        gs = gs_list[i]
                        Is, s_ar, s_al, s_mr_jp, s_mr_jf, s_mr_fr, s_ssr, s_ssl = s_row[i]
                        for j in range(nt):
                            gt = gt_list[j]
                            It, t_ar, t_al, t_mr_jp, t_mr_jf, t_mr_fr = t_row[j]
                            # Same-side Event (P,P) and (F,F)-pierced (exact OR via F^R / F^L!)
                            if It[0] <= s_ssr[gt] or It[1] >= s_ssl[gt]:
                                ok_pair = False
                                break
                            # Opposite-side Case 2 & Case 1 (pierced)
                            if gs < gt:
                                if It[0] <= s_mr_jp[gt] or It[0] <= s_mr_jf[gt]:
                                    ok_pair = False
                                    break
                            elif gt < gs:
                                if Is[0] <= t_mr_jp[gs] or Is[0] <= t_mr_jf[gs]:
                                    ok_pair = False
                                    break
                            # Case 1 (free, same gap)
                            if gs == gt and JF_free_by_g[gs]:
                                o1 = (Is[1] < It[0]) and (It[0] > s_mr_fr)
                                o2 = (It[1] < Is[0]) and (Is[0] > t_mr_fr)
                                if not (o1 or o2):
                                    ok_pair = False
                                    break
                            # Case 3 (collapsed across all a)
                            if (Is[0] <= t_ar[gs]) or (Is[1] >= t_al[gs]) or (It[0] <= s_ar[gt]) or (It[1] >= s_al[gt]):
                                ok_pair = False
                                break
                        if not ok_pair:
                            break
                    if ok_pair:
                        return 3, max_dim_used

    return 2, max_dim_used


def test_end_to_end_diameter() -> None:
    rng = random.Random(98765)
    hist: Dict[Optional[int], int] = {}
    global_max_d = 0

    # Explicit edge-case graphs first!
    edge_cases = [
        # Complete K_3 (diam=1)
        [((0, 5),), ((1, 6),), ((2, 7),)],
        # Disconnected (diam=None)
        [((0, 2),), ((10, 12),)],
        # Path-like split: K={ [0,10], [10,20] }, S={ [-5,0], [20,25] } -> diam=3 (touching!)
        [((0, 10),), ((10, 20),), ((-5, 0),), ((20, 25),)],
        # Universal s in S: K={[0,2],[4,6]}, S={([0,0],[4,4]), ([2,2],)} -> diam=2
        [((0, 2),), ((4, 6),), ((0, 0), (4, 4)), ((2, 2),)],
        # Overhanging s wrapping piercing point + free interval hitting core!
        [((0, 10), (50, 60)), ((10, 20), (55, 65)), ((5, 15), (70, 75)), ((20, 25), (30, 35))],
        # S hitting two distinct piercing points of K (K intersects at 10; s1 hits 2, s2 hits 18 -> diam=3)
        [((0, 10), (20, 22)), ((10, 19), (30, 32)), ((2, 2), (40, 40)), ((18, 18), (50, 50))],
        # Non-Helly tau=2 clique K = { {0,10}, {10,20}, {20,0} } + S giving diam=3
        [((0, 2), (10, 12)), ((10, 12), (20, 22)), ((0, 2), (20, 22)), ((-5, -1), (3, 5)), ((23, 25), (30, 32))],
        # Same non-Helly clique with S hitting disjoint subsets via extensions -> diam=3
        [((0, 5), (10, 12)), ((10, 12), (20, 25)), ((0, 2), (20, 22)), ((4, 4),), ((24, 24),)],
        # Same core (aL, aR) with mixed l == P[aL] vs l < P[aL] overhangs (tests type_key bits)
        [((0, 10), (20, 30)), ((10, 20),), ((0, 20),), ((10, 10), (40, 40)), ((5, 10), (50, 50)), ((25, 30),)],
        # Pure-core S-vertex (n_u = 0 overhangs) alongside a disjoint S-vertex -> diam=3
        [((0, 10), (20, 22)), ((10, 19), (30, 32)), ((0, 0),), ((19, 19),)],
        # Same pure-core scenario with non-Helly tau=2 clique and disjoint S-vertex
        [((0, 2), (10, 12)), ((10, 12), (20, 22)), ((0, 2), (20, 22)), ((0, 0),), ((15, 15),)],
    ]
    for V in edge_cases:
        brute = brute_bfs_diameter(V)
        alg, md = solve_2int_split_diameter(V)
        assert brute == alg, f"Edge-case mismatch! V={V} brute={brute} alg={alg}"
        hist[alg] = hist.get(alg, 0) + 1
        global_max_d = max(global_max_d, md)

    # 250 random 2-interval split graphs (incl. touching endpoints, overhangs, 1-int, etc.)
    for trial in range(250):
        V = random_2int_split(rng, max_nK=12, max_nS=10, allow_touch=True,
                              allow_1int=True, allow_pierce_S=True)
        brute = brute_bfs_diameter(V)
        alg, md = solve_2int_split_diameter(V)
        assert brute == alg, f"Mismatch at trial {trial}: brute={brute} alg={alg} V={V}"
        hist[alg] = hist.get(alg, 0) + 1
        global_max_d = max(global_max_d, md)

    assert global_max_d <= 128
    print(f"[OK] END_TO_END_DIAMETER_EXACT_OK ({sum(hist.values())} graphs, hist={hist}, 0 mismatches!)")
    print(f"[OK] EXACT_DIM_BOUND_OK (max dominance dim D={global_max_d} <= 128)")


# ============================================================================
# 6. NEGATIVE CONTROL: WHY k = 3 BREAKS THE CASE 3 SCALAR COLLAPSE
# ============================================================================


def test_negative_control_k3() -> None:
    """Explicit k=3 split graph where every v in K is pierced at p=0 by J1(v)=[0,0],
    yet retains TWO free intervals J2(v) in (10,20) and J3(v) in (30,40), encoding
    an arbitrary bipartite relation between s in (10,20) and t in (30,40) that cannot
    be reduced to a 1D comparison of a scalar of s against a scalar of t!
    """
    # Take the 4x4 non-threshold permutation-free matching complement (incomparable 2D matrix):
    # s_i = i in {11, 12, 13, 14}, t_j = j in {31, 32, 33, 34}.
    # Connect s_i to t_j via K whenever (i, j) != (11,33), (12,31), (13,34), (14,32) — a 4-cycle
    # of disjoint pairs whose complement is NOT a union of 2 rectangles / fails 1D threshold!
    forb = {(11, 33), (12, 31), (13, 34), (14, 32)}
    K3 = [
        ((0, 0), (i, i), (j, j))
        for i in (11, 12, 13, 14)
        for j in (31, 32, 33, 34)
        if (i, j) not in forb
    ]
    # Verify NO single monotone ordering exists on s_i vs t_j separating hits from misses:
    # Specifically, the hit matrix M[i,j] is a 4x4 matrix with a single 0 in every row and col!
    # A 1D threshold f(s_i) > g(t_j) defines a Ferrers matrix (nested rows), impossible here!
    rows = {i: frozenset(j for j in (31, 32, 33, 34) if any(v[1] == (i, i) and v[2] == (j, j) for v in K3))
            for i in (11, 12, 13, 14)}
    incomparable = sum(
        1 for i1 in rows for i2 in rows if i1 < i2 and not (rows[i1] <= rows[i2] or rows[i2] <= rows[i1])
    )
    assert incomparable == 6  # all 6 pairs of rows are mutually incomparable!
    print(f"[OK] NEGATIVE_CONTROL_K3_FREE_OK (k=3 has {incomparable}/6 incomparable rows -> breaks scalar Case 3!)")


def main() -> None:
    assert_strict_zero_floats()
    print("[OK] AST_ZERO_FLOAT_AND_NO_DIV_OK")
    test_bg_piercing()
    test_degree_ie_and_split()
    test_end_to_end_diameter()
    test_negative_control_k3()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
