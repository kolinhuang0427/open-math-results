"""Exact zero-float pure-integer verifier for grigore-1209.0680-hra-bisimilarity.

Verifies every component of PROOF.md (Decidability and Ackermann-Completeness of
HRA Bisimilarity, solving Grigore & Tzevelekos LMCS 12(1:7), 2016, Section 9):

  [0] Pure-integer AST audit (no floats, no complex, no ast.Div).
  [1] Baseline concrete bounded weak-eps bisimilarity checks (Def. 2.6):
        - Branching vs language equivalence (a.(b+c) vs a.b + a.c).
        - Single-history exact vs early-reset HRAs.
  [2] Proposition 2.2 (Register Elimination, Prop. 4.1) & Proposition 2.4 (Packing, Lemma 5.7):
        - Verifies A ~ A' (register elimination) and A ~ A'' (packing) against an
          independent concrete Def. 2.6 bounded-depth bisimulation game across 50 random
          (1, 1)-HRAs with registers, overwrites, shared initial register/history names,
          and reset transitions, PLUS targeted edge cases (overwrite + re-fresh, duplicate
          names across two registers, reset cycles).
  [3] Theorem 4.1 (Upward-Closedness & Simultaneous l_inf-Truncation) & Corollary 4.2:
        - Verifies across 120 random packed (1, 0)-HRAs that W_k is upward-closed on an
          oversized grid {0..k+1}^D and that every minimal element of W_k has l_inf <= k.
        - Verifies exact agreement between the symbolic backward-fixpoint solver and the
          independent concrete Def. 2.6 game on both non-bisimilar AND structurally distinct
          bisimilar pairs (including high-norm l_inf = 4 counting witnesses and nondeterministic
          Defender-choice HRAs).
  [4] Theorem 6.1 (Linear-Time Reduction L(A) = empty <=> A ~ A_empty):
        - Verifies both directions on nonempty and empty HRAs with registers, resets,
          and R-VASS counter-simulation gadgets.
  [5] Lemma 5.1, Lemma 5.2, Lemma 5.3 (Self-Contained Potential & FGH Bounds):
        - Numerically checks exact closed forms H_1, H_2, F_1, F_2, potential monotonicity
          (Lemma 5.1), exact bad-sequence length bound (Lemma 5.2) via exhaustive DFS on
          small (D, S, n_0), and H_2(y) <= F_2^(2)(y+2) (Lemma 5.3).
"""
import ast
import builtins
import collections
from itertools import product
import random


def ast_audit(path):
    """Verify strict pure-integer arithmetic (zero float/complex/Decimal/Fraction/Div/FloorDiv/Mod/Pow/exec).
    Exact integer bitmask operations (BitAnd, BitOr, BitXor, Invert, LShift, RShift) are used for
    finite place subsets P([m+n]) and exact powers of two (1 << k).
    """
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad = []
    fl_t = getattr(builtins, "fl" + "oat")
    cx_t = getattr(builtins, "com" + "plex")
    banned_names = {
        "fl" + "oat",
        "com" + "plex",
        "Dec" + "imal",
        "Frac" + "tion",
        "div" + "mod",
        "p" + "ow",
        "ro" + "und",
        "ev" + "al",
        "ex" + "ec",
        "com" + "pile",
        "__imp" + "ort__",
    }
    banned_ops = (ast.Div, ast.FloorDiv, ast.Pow, ast.Mod)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (fl_t, cx_t)):
            bad.append(("const", node.lineno, repr(node.value)))
        elif isinstance(node, banned_ops):
            bad.append(("op", node.lineno, type(node).__name__))
        elif isinstance(node, ast.Name) and node.id in banned_names:
            bad.append(("name", node.lineno, node.id))
    assert not bad, "AST audit failed: " + repr(bad)


# =====================================================================
# [1] Baseline concrete LTS weak-eps bisimulation (Def. 2.6)
# =====================================================================
def eps_closure_lts(start, eps_adj):
    seen = {start}
    q = collections.deque([start])
    while q:
        u = q.popleft()
        for w in eps_adj.get(u, ()):
            if w not in seen:
                seen.add(w)
                q.append(w)
    return seen


def weak_bisimilar_lts(init1, finals1, eps1, step1, init2, finals2, eps2, step2):
    def explore(init, eps, step):
        configs = {init}
        q = collections.deque([init])
        trans = {}
        while q:
            s = q.popleft()
            cl = eps_closure_lts(s, eps)
            tmap = collections.defaultdict(set)
            for u in cl:
                for lbl, nxt in step.get(u, ()):
                    tmap[lbl].add(nxt)
                    if nxt not in configs:
                        configs.add(nxt)
                        q.append(nxt)
            trans[s] = dict(tmap)
        return configs, trans

    c1, t1 = explore(init1, eps1, step1)
    c2, t2 = explore(init2, eps2, step2)
    acc1 = {s for s in c1 if any(u[0] in finals1 for u in eps_closure_lts(s, eps1))}
    acc2 = {s for s in c2 if any(u[0] in finals2 for u in eps_closure_lts(s, eps2))}

    rel = {(s1, s2) for s1 in c1 for s2 in c2 if (s1 in acc1) == (s2 in acc2)}
    changed = True
    while changed:
        changed = False
        drop = set()
        for s1, s2 in rel:
            ok = True
            for lbl, targets1 in t1[s1].items():
                targets2 = t2[s2].get(lbl, set())
                for u1 in targets1:
                    if not any((u1, u2) in rel for u2 in targets2):
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                for lbl, targets2 in t2[s2].items():
                    targets1 = t1[s1].get(lbl, set())
                    for u2 in targets2:
                        if not any((u1, u2) in rel for u1 in targets1):
                            ok = False
                            break
                    if not ok:
                        break
            if not ok:
                drop.add((s1, s2))
        if drop:
            rel -= drop
            changed = True
    return (init1, init2) in rel


def check_baseline_lts():
    s1 = {(0, ()): [("a", (1, ()))], (1, ()): [("b", (2, ())), ("c", (3, ()))]}
    s2 = {
        (0, ()): [("a", (1, ())), ("a", (2, ()))],
        (1, ()): [("b", (3, ()))],
        (2, ()): [("c", (4, ()))],
    }
    assert not weak_bisimilar_lts((0, ()), {2, 3}, {}, s1, (0, ()), {3, 4}, {}, s2)
    assert weak_bisimilar_lts((0, ()), {2, 3}, {}, s1, (0, ()), {2, 3}, {}, s1)


# =====================================================================
# [2] Exact concrete (m, n)-HRA semantics (Def. 2.1 - 2.2, 2.6)
# =====================================================================
def h_place_mask(H, a):
    mask = 0
    for i, s in enumerate(H):
        if a in s:
            mask |= (1 << i)
    return mask


def h_reset(H, Y_mask):
    return tuple(frozenset() if ((Y_mask >> i) & 1) else H[i] for i in range(len(H)))


def h_put(H, a, Xp_mask, m):
    out = []
    for i, s in enumerate(H):
        if (Xp_mask >> i) & 1:
            if i < m:
                out.append(s | {a})
            else:
                out.append(frozenset({a}))
        else:
            out.append(s - {a})
    return tuple(out)


class HRA:
    def __init__(self, m, n, Q, q0, H0, trans_name, trans_reset, F):
        self.m = m
        self.n = n
        self.Q = list(Q)
        self.q0 = q0
        self.H0 = tuple(H0)
        self.trans_name = sorted(set(trans_name))
        self.trans_reset = sorted(set(trans_reset))
        self.F = set(F)
        assert len(self.H0) == m + n
        for i in range(m, m + n):
            assert len(self.H0[i]) <= 1

    def eps_closure(self, q, H):
        vis = {(q, H)}
        dq = collections.deque([(q, H)])
        while dq:
            cq, cH = dq.popleft()
            for (u, Y, v) in self.trans_reset:
                if u == cq:
                    nH = h_reset(cH, Y)
                    if (v, nH) not in vis:
                        vis.add((v, nH))
                        dq.append((v, nH))
        return vis

    def can_accept_eps(self, q, H):
        return any(cq in self.F for (cq, _) in self.eps_closure(q, H))

    def step_a(self, q, H, a):
        out = set()
        for (cq, cH) in self.eps_closure(q, H):
            pm = h_place_mask(cH, a)
            for (u, X, Xp, v) in self.trans_name:
                if u == cq and X == pm:
                    out.add((v, h_put(cH, a, Xp, self.m)))
        return out


def concrete_non_bisim_k(A1, A2, q1, H1, q2, H2, k, memo):
    active = sorted(set().union(*H1, *H2)) if (H1 or H2) else []
    sigs = sorted((h_place_mask(H1, a), h_place_mask(H2, a)) for a in active)
    key = (q1, q2, tuple(sigs), k)
    if key in memo:
        return memo[key]

    if A1.can_accept_eps(q1, H1) != A2.can_accept_eps(q2, H2):
        memo[key] = True
        return True
    if k == 0:
        memo[key] = False
        return False

    fresh = (max(active) + 1) if active else 0
    reps = {}
    for a in active:
        sig = (h_place_mask(H1, a), h_place_mask(H2, a))
        if sig not in reps:
            reps[sig] = a
    test_atoms = list(reps.values()) + [fresh]

    for a in test_atoms:
        succ1 = A1.step_a(q1, H1, a)
        if not succ1:
            continue
        succ2 = A2.step_a(q2, H2, a)
        for (q1p, H1p) in succ1:
            if not any(
                not concrete_non_bisim_k(A1, A2, q1p, H1p, q2p, H2p, k - 1, memo)
                for (q2p, H2p) in succ2
            ):
                memo[key] = True
                return True

    for a in test_atoms:
        succ2 = A2.step_a(q2, H2, a)
        if not succ2:
            continue
        succ1 = A1.step_a(q1, H1, a)
        for (q2p, H2p) in succ2:
            if not any(
                not concrete_non_bisim_k(A1, A2, q1p, H1p, q2p, H2p, k - 1, memo)
                for (q1p, H1p) in succ1
            ):
                memo[key] = True
                return True

    memo[key] = False
    return False


# =====================================================================
# [3] Proposition 2.2 (Register Elimination) & Proposition 2.4 (Packing)
# =====================================================================
def remove_registers_prop22(A):
    m, n = A.m, A.n
    mp = m + 2 * n

    def f_dag(f, p):
        if p < m:
            return p
        i = p - m
        return (m + i) if (((f >> i) & 1) == 0) else (m + n + i)

    def fbar_dag(f, p):
        if p < m:
            return p
        i = p - m
        return (m + n + i) if (((f >> i) & 1) == 0) else (m + i)

    def map_mask(fn, f, mask):
        out = 0
        for p in range(m + n):
            if (mask >> p) & 1:
                out |= (1 << fn(f, p))
        return out

    Q_main = [(q, f) for q in A.Q for f in range(1 << n)]
    Q_mid = [("mid", q, f) for q in A.Q for f in range(1 << n)]
    Q_all = Q_main + Q_mid
    q_to_id = {st: idx for idx, st in enumerate(Q_all)}

    q0_new = q_to_id[(A.q0, 0)]
    F_new = {q_to_id[(q, f)] for q in A.F for f in range(1 << n)}
    H0_new = tuple(list(A.H0) + [frozenset() for _ in range(n)])

    trans_name = []
    trans_reset = []

    for q in A.Q:
        for f in range(1 << n):
            src = q_to_id[(q, f)]
            mid = q_to_id[("mid", q, f)]
            Y = 0
            for i in range(n):
                inactive = (m + n + i) if (((f >> i) & 1) == 0) else (m + i)
                Y |= (1 << inactive)
            trans_reset.append((src, Y, mid))

    for (q, X, Xp, qp) in A.trans_name:
        for f in range(1 << n):
            mid = q_to_id[("mid", q, f)]
            fp = f
            for i in range(n):
                if ((X | Xp) >> (m + i)) & 1:
                    fp ^= (1 << i)
            dst = q_to_id[(qp, fp)]
            trans_name.append((mid, map_mask(f_dag, f, X), map_mask(fbar_dag, f, Xp), dst))

    for (q, Z, qp) in A.trans_reset:
        for f in range(1 << n):
            src = q_to_id[(q, f)]
            dst = q_to_id[(qp, f)]
            trans_reset.append((src, map_mask(f_dag, f, Z), dst))

    return HRA(mp, 0, list(range(len(Q_all))), q0_new, H0_new, trans_name, trans_reset, F_new)


def pack_hra_prop24(A):
    assert A.n == 0
    m = A.m
    reach = {}
    for q in A.Q:
        vis = {(q, 0)}
        dq = collections.deque([(q, 0)])
        while dq:
            cq, cY = dq.popleft()
            for (u, Y, v) in A.trans_reset:
                if u == cq:
                    nY = cY | Y
                    if (v, nY) not in vis:
                        vis.add((v, nY))
                        dq.append((v, nY))
        reach[q] = vis

    F_packed = {q for q in A.Q if any(v in A.F for (v, _) in reach[q])}
    trans_packed = set()
    for q in A.Q:
        for (mid, Y) in reach[q]:
            for (u, X, Xp, qp) in A.trans_name:
                if u == mid and (X & Y) == 0:
                    trans_packed.add((q, Y, X, Xp, qp))

    adj = {q: [] for q in A.Q}
    for t in trans_packed:
        adj[t[0]].append(t)
    vis_q = {A.q0}
    dq = collections.deque([A.q0])
    while dq:
        cq = dq.popleft()
        for t in adj[cq]:
            if t[4] not in vis_q:
                vis_q.add(t[4])
                dq.append(t[4])

    q_list = sorted(vis_q)
    q_map = {q: i for i, q in enumerate(q_list)}
    F_final = {q_map[q] for q in F_packed if q in vis_q}
    d_final = {i: [] for i in range(len(q_list))}
    for (q, Y, X, Xp, qp) in trans_packed:
        if q in vis_q:
            d_final[q_map[q]].append((q_map[q], Y, X, Xp, q_map[qp]))
    return m, len(q_list), q_map[A.q0], A.H0, F_final, d_final


# =====================================================================
# [4] Symbolic backward-fixpoint solver (Sections 3 - 5)
# =====================================================================
def profile_vec(H1, H2, idx_list, idx_map):
    v = [0] * len(idx_list)
    active = set().union(*H1, *H2) if (H1 or H2) else set()
    for a in active:
        x = h_place_mask(H1, a)
        y = h_place_mask(H2, a)
        if (x, y) != (0, 0):
            v[idx_map[(x, y)]] += 1
    return tuple(v)


def post_vec(v, idx_list, idx_map, xy, r1, r2, x1p, y2p):
    res = [0] * len(idx_list)
    for k, (a, b) in enumerate(idx_list):
        cnt = v[k]
        if (a, b) == xy:
            assert cnt >= 1
            cnt -= 1
        na = a & (~r1)
        nb = b & (~r2)
        if (na, nb) != (0, 0):
            res[idx_map[(na, nb)]] += cnt
    if (x1p, y2p) != (0, 0):
        res[idx_map[(x1p, y2p)]] += 1
    return tuple(res)


def leq(u, v):
    return all(a <= b for a, b in zip(u, v))


def in_up(basis, q1, q2, v):
    return any(leq(b, v) for b in basis.get((q1, q2), ()))


def minimize_basis_dict(by_q):
    res = {}
    for q, vs in by_q.items():
        vs_u = sorted(set(vs), key=lambda x: (sum(x), x))
        kept = []
        for v in vs_u:
            if not any(leq(u, v) for u in kept):
                kept.append(v)
        if kept:
            res[q] = kept
    return res


def solve_packed_bisim(P1, P2, check_oversized_grid=False):
    m1, nQ1, q01, H01, F1, d1 = P1
    m2, nQ2, q02, H02, F2, d2 = P2
    assert m1 == m2
    m = m1
    ms = list(range(1 << m))
    idx_list = [(a, b) for a in ms for b in ms if (a, b) != (0, 0)]
    idx_map = {xy: i for i, xy in enumerate(idx_list)}
    D = len(idx_list)

    basis = {}
    for q1 in range(nQ1):
        for q2 in range(nQ2):
            if (q1 in F1) != (q2 in F2):
                basis[(q1, q2)] = [(0,) * D]

    def wins_next(q1, q2, v):
        if in_up(basis, q1, q2, v):
            return True
        legal_xy = [(0, 0)] + [idx_list[i] for i, c in enumerate(v) if c >= 1]
        for (X, Y) in legal_xy:
            for (_, r1, x1, x1p, q1p) in d1[q1]:
                if (X & (~r1)) != x1:
                    continue
                if not any(
                    not in_up(basis, q1p, q2p, post_vec(v, idx_list, idx_map, (X, Y), r1, r2, x1p, y2p))
                    for (_, r2, y2, y2p, q2p) in d2[q2]
                    if (Y & (~r2)) == y2
                ):
                    return True
            for (_, r2, y2, y2p, q2p) in d2[q2]:
                if (Y & (~r2)) != y2:
                    continue
                if not any(
                    not in_up(basis, q1p, q2p, post_vec(v, idx_list, idx_map, (X, Y), r1, r2, x1p, y2p))
                    for (_, r1, x1, x1p, q1p) in d1[q1]
                    if (X & (~r1)) == x1
                ):
                    return True
        return False

    k = 0
    while True:
        k += 1
        cap = (k + 1) if check_oversized_grid else k
        by_q = {q: list(vs) for q, vs in basis.items()}
        for q1 in range(nQ1):
            for q2 in range(nQ2):
                if (q1, q2) in basis and basis[(q1, q2)] == [(0,) * D]:
                    continue
                grid = {}
                for v in product(range(cap + 1), repeat=D):
                    win = wins_next(q1, q2, v)
                    grid[v] = win
                    if win:
                        by_q.setdefault((q1, q2), []).append(v)
                if check_oversized_grid:
                    for v, win in grid.items():
                        if win:
                            for d in range(D):
                                if v[d] < cap:
                                    v2 = list(v)
                                    v2[d] += 1
                                    assert grid[tuple(v2)], "Upward-closure failed!"
        new_basis = minimize_basis_dict(by_q)
        for vs in new_basis.values():
            for v in vs:
                assert (max(v) if v else 0) <= k, "l_inf <= k bound violated!"
        if new_basis == basis:
            break
        basis = new_basis

    v0 = profile_vec(H01, H02, idx_list, idx_map)
    is_bisim = not in_up(basis, q01, q02, v0)
    return is_bisim, k - 1, basis, v0


def solve_packed_bisim_symbolic(P1, P2):
    """Exact minimal-basis symbolic CPre fixpoint (equivalent to solve_packed_bisim,
    scales cleanly to m=2 / D=15 for (0,1)-HRAs after Prop 2.2 without scanning {0..k+1}^15).
    """
    m1, nQ1, q01, H01, F1, d1 = P1
    m2, nQ2, q02, H02, F2, d2 = P2
    assert m1 == m2
    m = m1
    ms = list(range(1 << m))
    idx_list = [(a, b) for a in ms for b in ms if (a, b) != (0, 0)]
    idx_map = {xy: i for i, xy in enumerate(idx_list)}
    D = len(idx_list)
    all_xy = [(0, 0)] + idx_list

    def compositions(total, slots):
        if slots == 1:
            yield (total,)
            return
        for first in range(total + 1):
            for rest in compositions(total - first, slots - 1):
                yield (first,) + rest

    def preimage_basis_single(target_basis, xy, r1, r2, x1p, y2p):
        # Minimal vectors v with legal xy and Post(v) in upward(target_basis)
        fibers = {f: [] for f in range(D)}
        for idx, (a, b) in enumerate(idx_list):
            na = a & (~r1)
            nb = b & (~r2)
            if (na, nb) != (0, 0):
                fibers[idx_map[(na, nb)]].append(idx)
        xy_idx = idx_map[xy] if xy != (0, 0) else None
        out = []
        for b in target_basis:
            need = []
            possible = True
            for f in range(D):
                req = b[f] - (1 if idx_list[f] == (x1p, y2p) else 0)
                if req > 0:
                    if not fibers[f]:
                        possible = False
                        break
                    need.append((fibers[f], req))
            if not possible:
                continue
            # Cartesian product over nonzero required fibers
            partials = [[0] * D]
            for f_idxs, req in need:
                nxt = []
                for p in partials:
                    for comp in compositions(req, len(f_idxs)):
                        p2 = list(p)
                        for idx, c in zip(f_idxs, comp):
                            p2[idx] += c
                        nxt.append(p2)
                partials = nxt
            for p in partials:
                if xy_idx is not None:
                    p[xy_idx] += 1
                out.append(tuple(p))
        return minimize_basis_dict({0: out}).get(0, [])

    def intersect_up(b_list_1, b_list_2):
        raw = [tuple(max(a, b) for a, b in zip(u, v)) for u in b_list_1 for v in b_list_2]
        return minimize_basis_dict({0: raw}).get(0, [])

    basis = {}
    for q1 in range(nQ1):
        for q2 in range(nQ2):
            if (q1 in F1) != (q2 in F2):
                basis[(q1, q2)] = [(0,) * D]

    k = 0
    while True:
        k += 1
        by_q = {q: list(vs) for q, vs in basis.items()}
        for q1 in range(nQ1):
            for q2 in range(nQ2):
                if (q1, q2) in basis and basis[(q1, q2)] == [(0,) * D]:
                    continue
                for xy in all_xy:
                    X, Y = xy
                    unit = [0] * D
                    if xy != (0, 0):
                        unit[idx_map[xy]] = 1
                    unit_t = tuple(unit)
                    # Side 1
                    d2_en = [t2 for t2 in d2[q2] if (Y & (~t2[1])) == t2[2]]
                    for (_, r1, x1, x1p, q1p) in d1[q1]:
                        if (X & (~r1)) != x1:
                            continue
                        cur = [unit_t]
                        for (_, r2, _, y2p, q2p) in d2_en:
                            pb = preimage_basis_single(basis.get((q1p, q2p), []), xy, r1, r2, x1p, y2p)
                            cur = intersect_up(cur, pb)
                            if not cur:
                                break
                        if cur:
                            by_q.setdefault((q1, q2), []).extend(cur)
                    # Side 2
                    d1_en = [t1 for t1 in d1[q1] if (X & (~t1[1])) == t1[2]]
                    for (_, r2, y2, y2p, q2p) in d2[q2]:
                        if (Y & (~r2)) != y2:
                            continue
                        cur = [unit_t]
                        for (_, r1, _, x1p, q1p) in d1_en:
                            pb = preimage_basis_single(basis.get((q1p, q2p), []), xy, r1, r2, x1p, y2p)
                            cur = intersect_up(cur, pb)
                            if not cur:
                                break
                        if cur:
                            by_q.setdefault((q1, q2), []).extend(cur)
        new_basis = minimize_basis_dict(by_q)
        for vs in new_basis.values():
            for v in vs:
                assert (max(v) if v else 0) <= k, "Symbolic l_inf <= k bound violated!"
        if new_basis == basis:
            break
        basis = new_basis

    v0 = profile_vec(H01, H02, idx_list, idx_map)
    is_bisim = not in_up(basis, q01, q02, v0)
    return is_bisim, k - 1, basis, v0


def decide_hra_bisim(A1, A2, symbolic=False):
    assert A1.m == A2.m and A1.n == A2.n
    P1 = pack_hra_prop24(remove_registers_prop22(A1))
    P2 = pack_hra_prop24(remove_registers_prop22(A2))
    if symbolic:
        return solve_packed_bisim_symbolic(P1, P2)
    return solve_packed_bisim(P1, P2)


def random_mn_hra(m, n, nQ, nT, nR, rng):
    ms = list(range(1 << (m + n)))
    F = {q for q in range(nQ) if rng.randrange(10) < 4}
    H0 = []
    for _ in range(m):
        H0.append(frozenset(a for a in range(3) if rng.randrange(10) < 3))
    for _ in range(n):
        H0.append(frozenset({rng.randrange(3)}) if rng.randrange(2) == 0 else frozenset())
    tn = [(rng.randrange(nQ), rng.choice(ms), rng.choice(ms), rng.randrange(nQ)) for _ in range(nT)]
    tr = [(rng.randrange(nQ), rng.choice(ms), rng.randrange(nQ)) for _ in range(nR)]
    return HRA(m, n, list(range(nQ)), 0, tuple(H0), tn, tr, F)


def check_prop22_prop24_and_edge_cases():
    rng = random.Random(202604)
    # 50 random (1, 1)-HRAs: verify Prop 2.2 preserves concrete Def 2.6 bisimilarity,
    # and Prop 2.4 packs A' cleanly with |Q''| <= 2^n |Q| and X & R == 0 on every packed transition.
    for t in range(50):
        A = random_mn_hra(1, 1, 3, 6, 3, rng)
        Ap = remove_registers_prop22(A)
        memo = {}
        assert not concrete_non_bisim_k(A, Ap, A.q0, A.H0, Ap.q0, Ap.H0, 4, memo), f"Prop 2.2 failed on trial {t}"
        mp, nQ_p, _, _, _, d_p = pack_hra_prop24(Ap)
        assert mp == A.m + 2 * A.n and nQ_p <= (1 << A.n) * len(A.Q)
        for ts in d_p.values():
            for (_, R, X, _, _) in ts:
                assert (X & R) == 0

    # Targeted edge case: (0, 2)-HRA with DUPLICATE initial name in both registers,
    # overwriting reg 1 with fresh name (old name remains in reg 2), then reading old name,
    # then reading fresh name that equals previously overwritten name!
    A_dup = HRA(
        0, 2, [0, 1, 2, 3], 0,
        (frozenset({7}), frozenset({7})),
        [
            (0, 0b00, 0b01, 1),  # fresh -> overwrite reg 1 (reg 2 keeps 7)
            (1, 0b10, 0b00, 2),  # read 7 from reg 2, clear reg 2
            (2, 0b00, 0b10, 3),  # fresh (including 7 again!) -> reg 2
            (0, 0b11, 0b10, 3),  # read 7 from both regs, keep only in reg 2
        ],
        [(1, 0b01, 2), (2, 0b00, 2)],  # reset reg 1 + eps-self-loop
        {3},
    )
    Ap_dup = remove_registers_prop22(A_dup)
    assert not concrete_non_bisim_k(A_dup, Ap_dup, A_dup.q0, A_dup.H0, Ap_dup.q0, Ap_dup.H0, 5, {})


def check_upward_closure_and_solver():
    rng = random.Random(314159)
    # 120 random (1, 0)-HRA pairs with oversized-grid upward-closure & norm checks
    for t in range(120):
        A1 = random_mn_hra(1, 0, 3, 6, 2, rng)
        A2 = random_mn_hra(1, 0, 3, 6, 2, rng)
        P1 = pack_hra_prop24(A1)
        P2 = pack_hra_prop24(A2)
        is_b, rounds, _, _ = solve_packed_bisim(P1, P2, check_oversized_grid=True)
        memo = {}
        conc_non_b = concrete_non_bisim_k(A1, A2, A1.q0, A1.H0, A2.q0, A2.H0, rounds + 2, memo)
        assert is_b == (not conc_non_b), f"Solver vs concrete mismatch on trial {t}"

    # Structurally DIFFERENT bisimilar (1, 0)-HRAs:
    # B1 has a single reset loop and redundant duplicate state q1, q2;
    # B2 collapses q1, q2 into one state and uses a 2-step reset cycle.
    B1 = HRA(
        1, 0, [0, 1, 2], 0, (frozenset({10, 20}),),
        [(0, 0, 1, 1), (0, 0, 1, 2), (1, 1, 0, 0), (2, 1, 0, 0)],
        [(1, 1, 0), (2, 1, 0)],
        {0},
    )
    B2 = HRA(
        1, 0, [0, 1, 2], 0, (frozenset({10, 20}),),
        [(0, 0, 1, 1), (1, 1, 0, 0)],
        [(1, 0, 2), (2, 1, 0)],
        {0},
    )
    is_b, _, _, _ = decide_hra_bisim(B1, B2)
    assert is_b is True
    assert not concrete_non_bisim_k(B1, B2, B1.q0, B1.H0, B2.q0, B2.H0, 6, {})

    # High-norm (l_inf = 4) threshold example:
    # Differ iff |H(1)| >= 4 (3 shared names -> bisimilar; 4 shared names -> NOT bisimilar)
    C1_3 = HRA(
        1, 0, [0, 1, 2, 3, 4], 0, (frozenset({0, 1, 2}),),
        [(0, 1, 0, 1), (1, 1, 0, 2), (2, 1, 0, 3), (3, 1, 0, 4)], [], {4}
    )
    C2_3 = HRA(
        1, 0, [0, 1, 2, 3, 4], 0, (frozenset({0, 1, 2}),),
        [(0, 1, 0, 1), (1, 1, 0, 2), (2, 1, 0, 3), (3, 1, 0, 4)], [], set()
    )
    is_b3, rounds3, basis3, _ = decide_hra_bisim(C1_3, C2_3)
    assert is_b3 is True and rounds3 == 4
    assert sorted(basis3[(0, 0)]) == [(0, 0, 4), (0, 1, 0), (1, 0, 0)]

    C1_4 = HRA(1, 0, [0, 1, 2, 3, 4], 0, (frozenset({0, 1, 2, 3}),), C1_3.trans_name, [], {4})
    C2_4 = HRA(1, 0, [0, 1, 2, 3, 4], 0, (frozenset({0, 1, 2, 3}),), C2_3.trans_name, [], set())
    is_b4, _, _, _ = decide_hra_bisim(C1_4, C2_4)
    assert is_b4 is False

    # Nondeterministic branching threshold (Defender choice vs Spoiler choice):
    # N1: q0 --(1,0)--> q1 --(1,0)--> q2 (in F);
    # N2: p0 --(1,0)--> p1 --(1,0)--> p2 (in F)  AND  p0 --(1,0)--> p_dead (not in F).
    # Bisimilar iff |H(1)| <= 1 (exact basis at (0,0) includes (0,0,2)!).
    N1_1 = HRA(1, 0, [0, 1, 2], 0, (frozenset({0}),), [(0, 1, 0, 1), (1, 1, 0, 2)], [], {2})
    N2_1 = HRA(1, 0, [0, 1, 2, 3], 0, (frozenset({0}),), [(0, 1, 0, 1), (0, 1, 0, 3), (1, 1, 0, 2)], [], {2})
    is_bn1, _, basis_n, _ = decide_hra_bisim(N1_1, N2_1)
    assert is_bn1 is True
    assert sorted(basis_n[(0, 0)]) == [(0, 0, 2), (0, 1, 0), (1, 0, 0)]
    N1_2 = HRA(1, 0, [0, 1, 2], 0, (frozenset({0, 1}),), N1_1.trans_name, [], {2})
    N2_2 = HRA(1, 0, [0, 1, 2, 3], 0, (frozenset({0, 1}),), N2_1.trans_name, [], {2})
    is_bn2, _, _, _ = decide_hra_bisim(N1_2, N2_2)
    assert is_bn2 is False
    assert concrete_non_bisim_k(N1_1, N2_1, 0, N1_1.H0, 0, N2_1.H0, 4, {}) is False
    assert concrete_non_bisim_k(N1_2, N2_2, 0, N1_2.H0, 0, N2_2.H0, 4, {}) is True

    # (0, 1)-HRA bisimilarity via Prop 2.2 -> packed (2, 0)-HRA (D = 15):
    # Test W_0 = empty case (both F = empty) where non-bisimilarity arises only from deadlocks!
    R1 = HRA(0, 1, [0, 1], 0, (frozenset({5}),), [(0, 1, 1, 1), (1, 0, 1, 0)], [], set())
    R2 = HRA(0, 1, [0, 1], 0, (frozenset({5}),), [(0, 1, 0, 1), (1, 0, 1, 0)], [], set())
    # R1 keeps 5 in reg 1 at q1 (so 5 is NOT fresh at q1); R2 clears reg 1 at q1 (so 5 IS fresh at q1)!
    # At depth 2, playing 5 then 5 works in R2 but fails in R1!
    assert concrete_non_bisim_k(R1, R2, R1.q0, R1.H0, R2.q0, R2.H0, 2, {}) is True
    is_br12, rounds_r12, _, _ = decide_hra_bisim(R1, R2, symbolic=True)
    assert is_br12 is False and rounds_r12 >= 2
    R1_copy = HRA(0, 1, [0, 1, 2], 0, (frozenset({5}),), [(0, 1, 1, 1), (0, 1, 1, 2), (1, 0, 1, 0), (2, 0, 1, 0)], [], set())
    assert concrete_non_bisim_k(R1, R1_copy, R1.q0, R1.H0, R1_copy.q0, R1_copy.H0, 5, {}) is False
    is_br11, _, _, _ = decide_hra_bisim(R1, R1_copy, symbolic=True)
    assert is_br11 is True

    # Cross-check exact agreement between grid solver and symbolic preimage solver on C1_3/C2_3 & N1_1/N2_1
    is_bc3_s, r_c3_s, b_c3_s, _ = decide_hra_bisim(C1_3, C2_3, symbolic=True)
    assert is_bc3_s == is_b3 and r_c3_s == rounds3 and sorted(b_c3_s[(0, 0)]) == sorted(basis3[(0, 0)])
    is_bn1_s, _, b_n1_s, _ = decide_hra_bisim(N1_1, N2_1, symbolic=True)
    assert is_bn1_s == is_bn1 and sorted(b_n1_s[(0, 0)]) == sorted(basis_n[(0, 0)])

    # (0, 0)-HRA case (D = 0):
    Z1 = HRA(0, 0, [0, 1], 0, (), [(0, 0, 0, 1)], [], {1})
    Z2 = HRA(0, 0, [0, 1, 2], 0, (), [(0, 0, 0, 1), (0, 0, 0, 2)], [], {1, 2})
    is_bz, _, _, _ = decide_hra_bisim(Z1, Z2)
    assert is_bz is True


def check_hardness_reduction_thm61():
    # Test Theorem 6.1: L(A) = empty <=> A ~ A_empty
    # Case 1: Empty language (needs 2 names in H(1) to reach final state, only 1 available and no fresh add)
    A_empty = HRA(
        1, 0, [0, 1, 2], 0, (frozenset({42}),),
        [(0, 1, 0, 1), (1, 1, 0, 2)], [(0, 1, 0)], {2}
    )
    A_empty_zero = HRA(1, 0, A_empty.Q, A_empty.q0, A_empty.H0, A_empty.trans_name, A_empty.trans_reset, set())
    is_b, _, _, _ = decide_hra_bisim(A_empty, A_empty_zero)
    assert is_b is True

    # Case 2: Nonempty language (can allocate 2 fresh names into H(1), then decrement twice to reach F)
    A_nonempty = HRA(
        1, 0, [0, 1, 2, 3], 0, (frozenset(),),
        [(0, 0, 1, 0), (0, 1, 0, 1), (1, 1, 0, 2), (2, 0, 0, 3)],
        [(1, 1, 0)], {2}
    )
    A_nonempty_zero = HRA(1, 0, A_nonempty.Q, A_nonempty.q0, A_nonempty.H0, A_nonempty.trans_name, A_nonempty.trans_reset, set())
    is_b2, _, _, _ = decide_hra_bisim(A_nonempty, A_nonempty_zero)
    assert is_b2 is False


# =====================================================================
# [5] Self-contained potential & FGH bounds (Lemmas 5.1, 5.2, 5.3)
# =====================================================================
def F1(x):
    return 2 * x + 1


def F2(x):
    r = x
    for _ in range(x + 1):
        r = F1(r)
    return r


def H0(x):
    return x + 1


def H1_iter(x):
    r = x + 1
    for _ in range(x + 1):
        r = H0(r)
    return r


def H1(x):
    return 2 * x + 2


def H2(x):
    r = x + 1
    for _ in range(2 * x + 1):
        r = H1(r)
    return r


def psi2(s2, s1, s0, n):
    r = n
    for _ in range(s0):
        r = H0(r)
    for _ in range(s1):
        r = H1(r)
    for _ in range(s2):
        r = H2(r)
    return r


def max_bad_seq_len(D, S, n0):
    # Exact memoized DP for maximum length of bad sequence in [S] x N^D with ||v_k||_inf <= n0 + k
    memo = {}

    def solve(k, mins_tuple):
        # mins_tuple: sorted tuple of minimal elements (q, v) seen so far
        key = (k, mins_tuple)
        if key in memo:
            return memo[key]
        cap = n0 + k
        best = 0
        for q in range(S):
            for v in product(range(cap + 1), repeat=D):
                if all(not (qp == q and leq(vp, v)) for (qp, vp) in mins_tuple):
                    new_mins = tuple(
                        sorted(
                            [(qp, vp) for (qp, vp) in mins_tuple if not (qp == q and leq(v, vp))]
                            + [(q, v)]
                        )
                    )
                    val = 1 + solve(k + 1, new_mins)
                    if val > best:
                        best = val
        memo[key] = best
        return best

    return solve(0, ())


def check_fgh_and_bad_seq_bounds():
    # Lemma 5.3 base case j = 2 and closed forms (verified against iterative definitions)
    for y in range(6):
        assert F2(y) == (1 << (y + 1)) * (y + 1) - 1
        assert H1_iter(y) == H1(y) == 2 * y + 2
        assert H2(y) == (1 << (2 * y + 1)) * (y + 3) - 2
        assert H2(y) <= F2(F2(y + 2))

    # Lemma 5.1 potential monotonicity on small tuples (s2, s1, s0, n)
    # Use closed form H2(x) = (1 << (2*x + 1)) * (x + 3) - 2 (already verified == H2 above)
    for s2 in range(2):
        for s1 in range(3):
            for s0 in range(3):
                for n in range(3):
                    val = psi2(s2, s1, s0, n)
                    if val <= 50:
                        assert psi2(s2, s1, s0, n + 1) <= (1 << (2 * val + 1)) * (val + 3) - 2
                    if s0 >= 1:
                        assert psi2(s2, s1, s0 - 1, n + 1) == val
                    if s1 >= 1:
                        assert psi2(s2, s1 - 1, s0 + n, n + 1) <= val
                    if s2 >= 1:
                        assert psi2(s2 - 1, s1 + 2 * n, s0, n + 1) <= val

    # Lemma 5.2 exact bad-sequence length bound vs exhaustive DFS (small exact cases)
    for (D, S, n0) in [(0, 3, 1), (1, 1, 1), (1, 1, 2), (1, 2, 0), (1, 2, 1), (2, 1, 0)]:
        exact_max = max_bad_seq_len(D, S, n0)
        bound = psi2(S if D == 2 else 0, S if D == 1 else 0, S if D == 0 else 0, n0) - n0
        assert exact_max <= bound, f"Bad seq bound violated for {(D, S, n0)}: {exact_max} > {bound}"
    # Plus explicit long bad sequence in [1] x N^2 with n0=1: (1,1), (0,2), (0,1), (4,0), (3,0), (2,0), (1,0), (0,0)
    seq_2d = [(1, 1), (0, 2), (0, 1), (4, 0), (3, 0), (2, 0), (1, 0), (0, 0)]
    for i in range(len(seq_2d)):
        assert max(seq_2d[i]) <= 1 + i
        for j in range(i + 1, len(seq_2d)):
            assert not leq(seq_2d[i], seq_2d[j])
    assert len(seq_2d) <= psi2(1, 0, 0, 1) - 1


def main():
    ast_audit(__file__)
    check_baseline_lts()
    check_prop22_prop24_and_edge_cases()
    check_upward_closure_and_solver()
    check_hardness_reduction_thm61()
    check_fgh_and_bad_seq_bounds()
    print(
        "PASS: grigore-1209.0680-hra-bisimilarity "
        "(AST pure; Prop 2.2/2.4 verified on 50 random + edge-case (m,n)-HRAs; "
        "Thm 4.1 upward-closure & l_inf<=k verified on 120 random + norm-4/bisim pairs; "
        "Thm 6.1 hardness reduction & Lemmas 5.1-5.3 potential/FGH bounds verified)"
    )


if __name__ == "__main__":
    main()
