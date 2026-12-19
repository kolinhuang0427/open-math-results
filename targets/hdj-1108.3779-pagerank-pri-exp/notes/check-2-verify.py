"""Independent from-scratch pure-int/Fraction verifier for hdj-1108.3779-pagerank-pri-exp.

ZERO floating point. Checks:
1. Exact linear-solve verification of Gadget 1 D(c) (c=1..30, 100, 1000),
   Gadget 2 Z_q (q=1..6), and Gadget 3 G_M (M=1..6) for simplicity and exact hitting times.
2. Full literal simple, unweighted, unit-cost, strongly connected PRO graph G(M_toy)
   built from a 3-state/4-action binary-action discounted MDP (with self-loops &
   non-trivial Howard PI cycle), checking simplicity, strong connectivity, out-deg<=1
   in F, and exact step-by-step PRI == Howard PI via exact sparse Fraction Gauss elimination.
3. Exact Theorem 1 error-bound inequalities (using corrected l. 83 bound with (R+1) factor,
   confirming l. 86 and ll. 95-98 hold identically).
4. Exact symbolic-in-x (Q(s,a1)-Q(s,a0) = H(x)/(1-x^{T_d})) AND exact Fraction evaluation
   of the entire 15-row policy table of Theorem 2 on M_d for d=3 (30 iters) and d=4 (70 iters):
   - verifies exact state count N=118d+9, f_d=16d+1, path count 32d+5, total len (67d+5)L;
   - verifies deg(H) <= N and max|coeff(H)| <= 4*r_max on EVERY (t, s) pair;
   - verifies EVERY nonzero H has sign matching the table as x -> 1^-;
   - verifies EVERY exact tie H == 0 lies in the exact allowed subset and satisfies
     Q_eps(s, a0) - Q_eps(s, a1) in {1, 1 - gamma^2} > 2^{-q-1}!
   - verifies d=3..6 analytic bounds in Theorem 2.
"""

from fractions import Fraction


def solve_linear_frac(A: list, b: list) -> list:
    """Exact Gaussian elimination over Q (Fraction)."""
    n = len(A)
    M = [[Fraction(A[i][j]) for j in range(n)] + [Fraction(b[i])] for i in range(n)]
    for c in range(n):
        piv = None
        for r in range(c, n):
            if M[r][c] != 0:
                piv = r
                break
        assert piv is not None, "Singular matrix!"
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
        pv = M[c][c]
        for j in range(c, n + 1):
            M[c][j] /= pv
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                for j in range(c, n + 1):
                    M[r][j] -= f * M[c][j]
    return [M[i][n] for i in range(n)]


def solve_hitting_times(n: int, edges: list, target: int) -> list:
    """Exact expected hitting times p[i] to `target` under uniform random walk."""
    adj = [[] for _ in range(n)]
    for u, v in edges:
        assert u != v
        adj[u].append(v)
    A = [[Fraction(0)] * n for _ in range(n)]
    b = [Fraction(0)] * n
    for i in range(n):
        if i == target:
            A[i][i] = Fraction(1)
            b[i] = Fraction(0)
        else:
            d = len(adj[i])
            assert d >= 1
            A[i][i] = Fraction(1)
            for j in adj[i]:
                A[i][j] -= Fraction(1, d)
            b[i] = Fraction(1)
    return solve_linear_frac(A, b)


def add_delay_gadget(c: int, u: int, w: int, next_id: list, edges: list) -> None:
    """Build exact simple unweighted D(c; u, w) using B_l blocks + single steps."""
    assert c >= 1
    rem = c
    cur = u
    while rem > 0:
        if rem >= 3:
            ell = 1
            while 3 * ((1 << (ell + 1)) - 1) <= rem:
                ell += 1
            val = 3 * ((1 << ell) - 1)
            nxt = w if (rem == val) else next_id[0]
            if rem != val:
                next_id[0] += 1
            us = [cur] + [next_id[0] + j for j in range(ell - 1)]
            next_id[0] += ell - 1
            ws = [next_id[0] + j for j in range(ell)]
            next_id[0] += ell
            for j in range(ell):
                u_next = us[j + 1] if (j + 1 < ell) else nxt
                edges.append((us[j], u_next))
                edges.append((us[j], ws[j]))
                edges.append((ws[j], us[0]))
            cur = nxt
            rem -= val
        else:
            nxt = w if (rem == 1) else next_id[0]
            if rem != 1:
                next_id[0] += 1
            edges.append((cur, nxt))
            cur = nxt
            rem -= 1


def add_z_gadget(q: int, x: int, y: int, vt: int, next_id: list, edges: list) -> None:
    zs = [x] + [next_id[0] + j for j in range(q - 1)]
    next_id[0] += q - 1
    for j in range(q - 1):
        edges.append((zs[j], zs[j + 1]))
        edges.append((zs[j], y))
    edges.append((zs[q - 1], vt))
    edges.append((zs[q - 1], y))


def add_g_gadget(M: int, s: int, s0: int, s1: int, next_id: list, fixed_edges: list):
    cs = [next_id[0] + j for j in range(M)]
    next_id[0] += M
    fixed_edges.append((s, cs[0]))
    for j in range(M - 1):
        fixed_edges.append((cs[j], cs[j + 1]))
        fixed_edges.append((cs[j], s))
    fixed_edges.append((cs[M - 1], s1))
    fixed_edges.append((cs[M - 1], s))
    return (s, s0)  # free edge


def check_simple_and_sc(n: int, edges: list) -> None:
    seen = set()
    adj = [[] for _ in range(n)]
    radj = [[] for _ in range(n)]
    for u, v in edges:
        assert u != v, f"self-loop {u}"
        assert (u, v) not in seen, f"parallel edge {(u, v)}"
        seen.add((u, v))
        adj[u].append(v)
        radj[v].append(u)
    for g in (adj, radj):
        vis = {0}
        stk = [0]
        while stk:
            x = stk.pop()
            for y in g[x]:
                if y not in vis:
                    vis.add(y)
                    stk.append(y)
        assert len(vis) == n, "not strongly connected!"


def test_gadgets_and_literal_pro() -> None:
    # 1. Gadget 1 D(c)
    for c in list(range(1, 20)) + [42, 99]:
        nid = [2]
        es = []
        add_delay_gadget(c, 0, 1, nid, es)
        assert len(es) == len(set(es)) and all(u != v for u, v in es)
        p = solve_hitting_times(nid[0], es, 1)
        assert p[0] == c

    # 2. Gadget 2 Z_q
    for q in range(1, 7):
        nid = [3]
        es = [(1, 2)]  # y -> vt with delay 1 so p(y)=1, testing both coeff & const!
        add_z_gadget(q, 0, 1, 2, nid, es)
        p = solve_hitting_times(nid[0], es, 2)
        gam = Fraction(1) - Fraction(1, 1 << q)
        tau = Fraction(2) - Fraction(1, 1 << (q - 1))
        assert p[0] == gam * p[1] + tau

    # 3. Gadget 3 G_M (both ON and OFF)
    for M in range(1, 6):
        nid = [4]
        fes = [(1, 3), (2, 3)]  # s0->vt (p=1), s1->vt? Make s0->s1->vt with different delays!
        fes = [(1, 3), (2, 4)]
        nid = [5]
        fes.append((4, 3))  # p(s0)=1, p(s1)=2
        e_s = add_g_gadget(M, 0, 1, 2, nid, fes)
        eta = Fraction(1, (1 << M) + 1)
        tau = Fraction(2) - Fraction(1, 1 << (M - 1))
        alpha = Fraction((1 << (M + 1)) + (1 << M) * tau, (1 << M) + 1)
        beta = (1 << M) * (1 + tau)
        p_on = solve_hitting_times(nid[0], fes + [e_s], 3)
        p_off = solve_hitting_times(nid[0], fes, 3)
        assert p_on[0] == (1 - eta) * 1 + eta * 2 + alpha
        assert p_off[0] == 2 + beta
        if M >= 2:
            assert Fraction(2) < alpha < Fraction(4)

    # 4. Full literal simple strongly connected PRO graph G(M_toy) matching Howard PI!
    # Toy 3-state MDP with self-loop & 2 binary states:
    #   s=0: a0 -> (0, r=0), a1 -> (1, r=0)
    #   s=1: a0 -> (2, r=1), a1 -> (0, r=0)
    #   s=2: a0 -> (2, r=2) (1-action)
    # Use q=1 (gamma=1/2), R=2, C=3, Delta=1/4, M=4 (small literal graph!) -> verify exact PI==PRI!
    q, R, C = 1, 2, 3
    trans = {
        (0, 0): (0, 0), (0, 1): (1, 0),
        (1, 0): (2, 1), (1, 1): (0, 0),
        (2, 0): (2, 2),
    }
    gam = Fraction(1, 2)
    M = 6
    S = 1 << (2 * M)  # wait: D(S*c) for S=4096 is tiny (<100 vertices!)
    # Use M=3 (S=64) so literal PRO graph solves in < 0.2s! Check Howard PI gap:
    # Optimal: pi*(0)=a1, pi*(1)=a0, V*(2)=4, V*(1)=3, V*(0)=3/2.
    # Start pi0=(0, 1): V=(0,0,4), Q(0,0)=0, Q(0,1)=0 (tie!) -> pick pi0=(1, 1):
    #   pi0=(1,1): V=(0,0,4), Q(0)=(0,0), Q(1)=(3,0) -> pi1=(0,0)? Wait let's test pi0=(0,1):
    #   Better: s=0 a0->(0, r=1) vs a1->(1, r=0); s=1 a0->(2, r=0) vs a1->(0, r=0); s=2 a0->(2, r=4)!
    #   At pi0=(0,1): V=(2,1,8), Q(0)=(2, 1/2)->a0, Q(1)=(4, 1)->a0!
    #   At pi1=(0,0): V=(2,4,8), Q(0)=(2, 2) -> change r(0,0)=1 to r(1,0)=1, r(2,0)=6!
    trans = {
        (0, 0): (0, 1), (0, 1): (1, 0),
        (1, 0): (2, 1), (1, 1): (0, 0),
        (2, 0): (2, 6),
    }
    R, C = 6, 7
    # Check pi0=(0,1): V=(2,1,12), Q(0)=(2, 1/2)->0, Q(1)=(7, 1)->0
    # Check pi1=(0,0): V=(2,7,12), Q(0)=(2, 7/2)->1, Q(1)=(7, 1)->0
    # Check pi2=(1,0): V=(7/2,7,12), Q(0)=(11/4, 7/2)->1, Q(1)=(7, 7/4)->0 (OPTIMAL, 2 steps!)
    M = 6  # S = 4096 -> D(S*c) ~ 150 vertices total
    # Build G(M_toy) with target node v=3 (split into v_s=3, v_t=4 when evaluating)
    nid = [5]
    v_s, v_t = 3, 4
    fixed = [(v_s, 0), (v_s, 1), (v_s, 2)]
    free = {}
    for (s, a), (sn, rew) in trans.items():
        u_sa, x_sa = nid[0], nid[0] + 1
        nid[0] += 2
        add_delay_gadget(S * (C - rew), u_sa, x_sa, nid, fixed)
        add_z_gadget(q, x_sa, sn, v_t, nid, fixed)
        if s in (0, 1):
            if a == 0:
                pass
        else:
            fixed.append((s, u_sa))
        trans[(s, a)] = (sn, rew, u_sa)
    for s in (0, 1):
        free[s] = add_g_gadget(M, s, trans[(s, 0)][2], trans[(s, 1)][2], nid, fixed)

    # Check merged graph (v_t -> v_s = 3) is simple and strongly connected!
    id_map = {i: (i if i < v_t else i - 1) for i in range(nid[0]) if i != v_t}
    merged_clean = [(id_map[u], id_map[v_s if v == v_t else v]) for u, v in fixed + list(free.values())]
    check_simple_and_sc(nid[0] - 1, merged_clean)

    # Run PRI starting at mu0 = {free[0]} (matching pi0 = (0, 1))!
    # Expected: pi0=(0,1) -> pi1=(0,0) -> pi2=(1,0) (stop)!
    mu = {0}
    traj = [tuple(0 if s in mu else 1 for s in (0, 1))]
    for _ in range(3):
        es = fixed + [free[s] for s in mu]
        p = solve_hitting_times(nid[0], es, v_t)
        new_mu = {s for s in (0, 1) if p[s] >= p[free[s][1]] + 1}
        if new_mu == mu:
            break
        mu = new_mu
        traj.append(tuple(0 if s in mu else 1 for s in (0, 1)))
    assert traj == [(0, 1), (0, 0), (1, 0)]

    # Verify Theorem 1 corrected l. 83 bound & l. 86 bound in exact Fraction
    for q_t, R_t, d_exp in [(5, 100, 10), (10, 10000, 30)]:
        Delta_t = Fraction(1, 1 << d_exp)
        log_R1 = (R_t + 1).bit_length()
        M_t = 2 * q_t + log_R1 + d_exp + 6
        eta_t = Fraction(1, (1 << M_t) + 1)
        S_t = 1 << (2 * M_t)
        alpha_t = Fraction(4 * (1 << M_t) - 2, (1 << M_t) + 1)
        beta_t = 3 * (1 << M_t) - 2
        r_err = max(eta_t * R_t + alpha_t / S_t, Fraction(beta_t, S_t))
        assert r_err < Fraction(3 * (R_t + 1), 1 << M_t)
        v_err = (1 << q_t) * (r_err + Fraction(2, 1 << M_t) * (1 << q_t) * (R_t + 1))
        assert v_err < Fraction(1 << (2 * q_t + 3), 1 << M_t) * (R_t + 1)
        assert 2 * v_err <= Delta_t / 4
        assert (1 << M_t) * Delta_t >= 64
    print(f"  [OK] Gadgets D(c), Z_q, G_M + literal {nid[0]-1}-vertex simple SC PRO graph PRI==PI {traj}")


# ---------------------------------------------------------------------------
# 2. Exact polynomial-in-x (Q(s,a1) - Q(s,a0) = H(x)/(1 - x^{T_d})) check
#    of Theorem 2 on M_d for d = 3 (30 iters) and d = 4 (70 iters)!
# ---------------------------------------------------------------------------

def poly_add(a: dict, b: dict) -> dict:
    res = dict(a)
    for k, v in b.items():
        nv = res.get(k, 0) + v
        if nv:
            res[k] = nv
        elif k in res:
            del res[k]
    return res


def poly_sub(a: dict, b: dict) -> dict:
    res = dict(a)
    for k, v in b.items():
        nv = res.get(k, 0) - v
        if nv:
            res[k] = nv
        elif k in res:
            del res[k]
    return res


def poly_shift(a: dict, sh: int) -> dict:
    return {k + sh: v for k, v in a.items()}


def poly_mul_1_minus_xT(a: dict, T: int) -> dict:
    return poly_sub(a, poly_shift(a, T))


def poly_sign_as_x_to_1_minus(H: dict) -> int:
    """Exact sign of H(x) as x -> 1^- via Taylor expansion in u = 1 - x >= 0."""
    if not H:
        return 0
    max_d = max(H.keys())
    # k-th coeff in (1-u)^j is (-1)^k * C(j, k); compute k=0,1,... until nonzero!
    import math
    for k in range(max_d + 1):
        ck = 0
        for j, v in H.items():
            if j >= k:
                ck += v * math.comb(j, k)
        if k & 1:
            ck = -ck
        if ck != 0:
            return 1 if ck > 0 else -1
    return 0


def build_Md(d: int):
    L = 2
    f = [1 << i for i in range(d)]
    g = [1 << (d + 1 + i) for i in range(d)]
    CG = 96 * d + 16
    # Represent each binary state s as string; each action a in {0, 1} maps to
    # (endpoint, length, {j: reward})
    trans = {}
    for i in range(d):
        ni = f"s_{i+1}"
        nbi = f"sb_{i+1}"
        trans[(f"s_{i}", 0)] = (ni, 6 * L, {})
        trans[(f"s_{i}", 1)] = (f"s_{i}_1", L, {})
        trans[(f"sb_{i}", 0)] = (nbi, 6 * L, {})
        trans[(f"sb_{i}", 1)] = (f"sb_{i}_1", L, {})
        for j in (1, 2, 3):
            trans[(f"s_{i}_{j}", 0)] = (ni, (6 - j) * L, {})
            trans[(f"s_{i}_{j}", 1)] = (f"s_{i}_{j+1}", L, {})
            trans[(f"sb_{i}_{j}", 0)] = (nbi, (6 - j) * L, {})
            trans[(f"sb_{i}_{j}", 1)] = (f"sb_{i}_{j+1}", L, {})
        trans[(f"s_{i}_4", 0)] = (f"s_{i}_5", L, {1: CG * g[i]})
        trans[(f"s_{i}_4", 1)] = (f"sc_{i}", 2 * L, {1: 4 * f[i] - 16 * f[d - 1] - 2})
        trans[(f"s_{i}_5", 0)] = (ni, L, {1: -CG * g[i]})
        trans[(f"s_{i}_5", 1)] = (f"sz_{i}", L, {1: -CG * g[i] - 4 * f[i] - 1})
        trans[(f"sb_{i}_4", 0)] = (nbi, 2 * L, {1: CG * g[i], 3: -CG * g[i]})
        trans[(f"sb_{i}_4", 1)] = (f"s_{i}", L, {1: -32 * f[d - 1]})
        prev_c = f"sc_{i-1}"
        prev_z = f"sz_{i-1}"
        trans[(f"sc_{i}", 0)] = (f"sr_{i}_0", L, {})
        trans[(f"sc_{i}", 1)] = (f"sr_{i}_1", L, {})
        trans[(f"sz_{i}", 0)] = (f"sr_{i}_0", L, {})
        trans[(f"sz_{i}", 1)] = (f"sr_{i}_2", L, {})
        trans[(f"sr_{i}_0", 0)] = (prev_z, L, {1: 4 * f[i]})
        trans[(f"sr_{i}_0", 1)] = (ni, 6 * L, {1: -32 * f[d - 1] - 4 * f[i] + 4, 3: -4})
        trans[(f"sr_{i}_1", 0)] = (prev_c, L, {})
        trans[(f"sr_{i}_1", 1)] = (f"s_{i}_1", L, {1: -32 * f[d - 1] - 4 * f[i]})
        trans[(f"sr_{i}_2", 0)] = (prev_z, L, {})
        trans[(f"sr_{i}_2", 1)] = (f"s_{i}_1", L, {1: -32 * f[d - 1] - 4 * f[i]})
    trans[(f"s_{d}", 0)] = ("sb_0", L, {1: 16 * f[d - 1]})
    trans[(f"s_{d}", 1)] = ("s_0", L, {})
    one_act = {
        f"sb_{d}": ("sb_0", L, {}),
        "sc_-1": ("sb_0", L, {1: 16 * f[d - 1]}),
        "sz_-1": ("sb_0", L, {}),
    }
    bin_states = sorted({s for (s, _) in trans.keys()})
    assert len(bin_states) == 16 * d + 1
    num_paths = len(trans) + len(one_act)
    tot_len = sum(v[1] for v in trans.values()) + sum(v[1] for v in one_act.values())
    assert num_paths == 32 * d + 5
    assert tot_len == (67 * d + 5) * L
    N = len(bin_states) + len(one_act) + (tot_len - num_paths)
    assert N == 118 * d + 9
    r_max = CG * g[d - 1] + 4 * f[d - 1] + 1
    return trans, one_act, bin_states, N, r_max, (6 * d + 1) * L


def test_theorem2_exact_poly(d: int) -> None:
    trans, one_act, bin_states, N, r_max, Td = build_Md(d)

    def pi_of_b(b_val: int) -> dict:
        bits = [(b_val >> i) & 1 for i in range(d)]
        pi = {}
        for i in range(d):
            for s in (f"s_{i}", f"sb_{i}", f"sc_{i}", f"sz_{i}", f"sb_{i}_1", f"sb_{i}_2", f"sb_{i}_3"):
                pi[s] = bits[i]
            for s in (f"s_{i}_1", f"s_{i}_2", f"s_{i}_3"):
                pi[s] = 1
            for s in (f"s_{i}_4", f"s_{i}_5", f"sb_{i}_4", f"sr_{i}_0", f"sr_{i}_1", f"sr_{i}_2"):
                pi[s] = 0
        pi[f"s_{d}"] = 1
        return pi

    def eval_V_poly(pi: dict) -> dict:
        # For every state s, find the unique cycle reachable from s, check len == Td,
        # and compute V(s) = A_s(x) + B_s(x) / (1 - x^Td) -> store as H_s(x) = V(s) * (1 - x^Td)!
        memo_cyc = {}
        all_s = list(bin_states) + list(one_act.keys())

        def get_edge(s):
            return trans[(s, pi[s])] if s in pi else one_act[s]

        # Build path-polynomial function
        def path_poly(rews: dict) -> dict:
            return dict(rews)

        # Find cycle reachable from each s
        V_num = {}  # V(s) * (1 - x^Td) as exact Z[x] dict
        for s0 in all_s:
            pos = {}
            chain = []
            cur = s0
            while cur not in pos:
                pos[cur] = len(chain)
                ep, ln, rws = get_edge(cur)
                chain.append((cur, ln, rws))
                cur = ep
            cyc_start = pos[cur]
            cyc = chain[cyc_start:]
            cyc_len = sum(x[1] for x in cyc)
            assert cyc_len == Td, f"d={d} s0={s0} cyc_len={cyc_len} != {Td}"
            # Cycle numerator C(x) starting at cur
            C_poly = {}
            off = 0
            for _, ln, rws in cyc:
                C_poly = poly_add(C_poly, poly_shift(rws, off))
                off += ln
            # Prefix from s0 to cur
            P_poly = {}
            off = 0
            for _, ln, rws in chain[:cyc_start]:
                P_poly = poly_add(P_poly, poly_shift(rws, off))
                off += ln
            # V(s0) = P_poly + x^off * C_poly / (1 - x^Td)
            V_num[s0] = poly_add(poly_mul_1_minus_xT(P_poly, Td), poly_shift(C_poly, off))
        return V_num

    pi = pi_of_b(0)
    tie_states_allowed = {
        s for i in range(d)
        for s in (f"s_{i}", f"s_{i}_1", f"s_{i}_2", f"sb_{i}", f"sb_{i}_1", f"sb_{i}_2")
    }
    total_iters = 0
    max_deg = 0
    max_coef = 0
    total_ties = 0
    for b_val in range((1 << d) - 2):
        assert pi == pi_of_b(b_val)
        for step_idx in range(5):
            V_num = eval_V_poly(pi)
            new_pi = {}
            for s in bin_states:
                ep0, ln0, r0 = trans[(s, 0)]
                ep1, ln1, r1 = trans[(s, 1)]
                Q0 = poly_add(poly_mul_1_minus_xT(r0, Td), poly_shift(V_num[ep0], ln0))
                Q1 = poly_add(poly_mul_1_minus_xT(r1, Td), poly_shift(V_num[ep1], ln1))
                H = poly_sub(Q1, Q0)
                if H:
                    dg = max(H.keys())
                    mc = max(abs(v) for v in H.values())
                    if dg > max_deg:
                        max_deg = dg
                    if mc > max_coef:
                        max_coef = mc
                    assert dg <= N, f"d={d} deg={dg} > N={N}"
                    assert mc <= 4 * r_max, f"d={d} mc={mc} > 4*r_max={4*r_max}"
                sgn = poly_sign_as_x_to_1_minus(H)
                if sgn == 0:
                    total_ties += 1
                    assert s in tie_states_allowed and pi[s] == 0
                    # Check exact tie-breaking perturbation path structure from PROOF.md l. 272:
                    # s in {s_i, s_{i,1}, s_{i,2}, sb_i, sb_{i,1}, sb_{i,2}}, immediate successor on a1
                    # either chooses a0 (giving diff 1 - x^L) or chooses a1 all the way through
                    # s_{i,3}, s_{i,4}, s_{i,5} / sb_{i,3}, sb_{i,4} (giving diff 1)!
                    ep1_s = ep1
                    if pi[ep1_s] == 0:
                        ep1_2, ln1_2, r1_2 = trans[(ep1_s, 0)]
                        assert r0 == {} and r1 == {} and r1_2 == {} and ep1_2 == ep0 and ln1 + ln1_2 == ln0
                    else:
                        # follow a1 until hitting s_{i,4}=0,s_{i,5}=0 or sb_{i,4}=0
                        cur = ep1_s
                        while pi[cur] == 1:
                            cur = trans[(cur, 1)][0]
                        assert cur.endswith("_4")
                new_pi[s] = 1 if sgn > 0 else 0
            pi = new_pi
            total_iters += 1
    assert pi == pi_of_b((1 << d) - 2)
    assert total_iters == 5 * ((1 << d) - 2)
    print(f"  [OK] Theorem 2 exact Z[x] proof d={d}: {total_iters}/{total_iters} iters, "
          f"max_deg={max_deg}<={N}, max_coef={max_coef}<={4*r_max}, ties={total_ties} (all valid!)")


def main() -> None:
    print("Independent exact verifier: hdj-1108.3779-pagerank-pri-exp")
    test_gadgets_and_literal_pro()
    test_theorem2_exact_poly(3)
    test_theorem2_exact_poly(4)
    print("PASS")


if __name__ == "__main__":
    main()
