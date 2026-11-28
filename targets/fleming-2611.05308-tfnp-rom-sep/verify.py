#!/usr/bin/env python3
"""
Exact zero-float verification suite for targets/fleming-2611.05308-tfnp-rom-sep/PROOF.md.
Uses only int and fractions.Fraction (zero float literals, zero float() calls, zero / division).
"""

import ast
import itertools
from collections import defaultdict
from fractions import Fraction
from pathlib import Path


def assert_zero_floats_self() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_consts = []
    div_nodes = []
    float_calls = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_consts.append(node.lineno)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            div_nodes.append(node.lineno)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls.append(node.lineno)
    assert not float_consts, f"Float literals found at lines {float_consts}"
    assert not div_nodes, f"True-division '/' found at lines {div_nodes}"
    assert not float_calls, f"float() calls found at lines {float_calls}"
    print("SUITE 0 [AST_ZERO_FLOATS]: PASS")


def ceil_log2(x: int) -> int:
    assert x >= 1
    if x == 1:
        return 0
    return (x - 1).bit_length()


# =============================================================================
# SUITE 1: Theorem 1 — Exhaustive Bayes-optimal adversary + swap involution Phi
# =============================================================================
def verify_theorem1_collapse() -> None:
    def run_case(M: int, K: int, T: int, sol_set: frozenset, mode: str, check_involution: bool) -> None:
        tracks = [0] + [(o, c) for o in range(M) for c in range(K)]
        W = len(tracks)
        assert W == K * M + 1
        assert T >= 2
        sol_tracks = [tracks.index((o, c)) for o in sorted(sol_set) for c in range(K)]
        active_track_idxs = [0] + sol_tracks
        A_cnt = len(active_track_idxs)

        perms_row0 = [p for p in itertools.permutations(range(W)) if p[0] == 0]
        perms_other = list(itertools.permutations(range(W)))
        o_choices = list(itertools.product(range(M), repeat=A_cnt * T))
        total_r = len(perms_row0) * (len(perms_other) ** (T - 1)) * len(o_choices)

        graph_stats = defaultdict(lambda: [0, defaultdict(int)])
        involution_checked = 0
        r_records = [] if check_involution else None

        def build_instance(sigmas, o_flat):
            inv_sigmas = []
            for t in range(T):
                inv = [0] * W
                for idx, col in enumerate(sigmas[t]):
                    inv[col] = idx
                inv_sigmas.append(inv)
            A_raw = [[0] * W for _ in range(T)]
            o_val = [[None] * W for _ in range(T)]
            for t in range(T):
                for ai, idx in enumerate(active_track_idxs):
                    ov = o_flat[t * A_cnt + ai]
                    o_val[t][idx] = ov
                    A_raw[t][idx] = 0 if (ov in sol_set) else 1
            Succ = [[None] * W for _ in range(T)]
            Pred = [[None] * W for _ in range(T)]
            for t in range(T):
                for col in range(W):
                    idx = inv_sigmas[t][col]
                    if A_raw[t][idx] == 1:
                        Succ[t][col] = sigmas[t + 1][idx] if t < T - 1 else 0
                    if t >= 1 and A_raw[t - 1][idx] == 1:
                        Pred[t][col] = sigmas[t - 1][idx]
            return inv_sigmas, A_raw, o_val, tuple(tuple(r) for r in Succ), tuple(tuple(r) for r in Pred)

        for s0 in perms_row0:
            for s_rest in itertools.product(perms_other, repeat=T - 1):
                sigmas = (s0,) + s_rest
                inv_sigmas_cached = []
                for t in range(T):
                    inv = [0] * W
                    for idx, col in enumerate(sigmas[t]):
                        inv[col] = idx
                    inv_sigmas_cached.append(inv)
                for o_flat in o_choices:
                    inv_sigmas = inv_sigmas_cached
                    A_raw = [[0] * W for _ in range(T)]
                    o_val = [[None] * W for _ in range(T)]
                    for t in range(T):
                        for ai, idx in enumerate(active_track_idxs):
                            ov = o_flat[t * A_cnt + ai]
                            o_val[t][idx] = ov
                            A_raw[t][idx] = 0 if (ov in sol_set) else 1
                    Succ = tuple(
                        tuple(
                            (sigmas[t + 1][inv_sigmas[t][col]] if t < T - 1 else 0)
                            if A_raw[t][inv_sigmas[t][col]] == 1
                            else None
                            for col in range(W)
                        )
                        for t in range(T)
                    )
                    Pred = tuple(
                        tuple(
                            sigmas[t - 1][inv_sigmas[t][col]]
                            if (t >= 1 and A_raw[t - 1][inv_sigmas[t][col]] == 1)
                            else None
                            for col in range(W)
                        )
                        for t in range(T)
                    )

                    # Verify Claim 1.1: UEoPL activity == A_raw!
                    for t in range(T):
                        for col in range(W):
                            idx = inv_sigmas[t][col]
                            if t < T - 1:
                                k = Succ[t][col]
                                act_ueopl = (k is not None) and (Pred[t + 1][k] == col)
                            else:
                                act_ueopl = Succ[t][col] is not None
                            assert act_ueopl == (A_raw[t][idx] == 1)

                    # Explicitly verify Swap Involution Phi_{k*} on EVERY r in E_{k*}!
                    if check_involution:
                        for ai_k, idx_k in enumerate(sol_tracks, start=1):
                            t_star = None
                            for t in range(T - 1):
                                if A_raw[t][0] == 0 and A_raw[t][idx_k] == 0:
                                    t_star = t
                                    break
                            if t_star is not None:
                                # Apply Phi_{k*}
                                new_sigmas = list(sigmas)
                                new_o = list(o_flat)
                                for t in range(t_star + 1, T):
                                    st = list(sigmas[t])
                                    st[0], st[idx_k] = st[idx_k], st[0]
                                    new_sigmas[t] = tuple(st)
                                    pos0 = t * A_cnt + 0
                                    posk = t * A_cnt + ai_k
                                    new_o[pos0], new_o[posk] = new_o[posk], new_o[pos0]
                                new_sigmas_t = tuple(new_sigmas)
                                new_o_t = tuple(new_o)
                                assert new_sigmas_t[0][0] == 0
                                _, A2, _, Succ2, Pred2 = build_instance(new_sigmas_t, new_o_t)
                                # Exact graph invariance!
                                assert Succ2 == Succ, "Phi broke Succ invariance!"
                                assert Pred2 == Pred, "Phi broke Pred invariance!"
                                # Check t_star preserved & Phi^2 == id!
                                t_star2 = None
                                for t in range(T - 1):
                                    if A2[t][0] == 0 and A2[t][idx_k] == 0:
                                        t_star2 = t
                                        break
                                assert t_star2 == t_star
                                # Explicitly apply Phi_{k*} a second time to verify Phi^2 == id!
                                back_sigmas = list(new_sigmas_t)
                                back_o = list(new_o_t)
                                for t in range(t_star2 + 1, T):
                                    st = list(new_sigmas_t[t])
                                    st[0], st[idx_k] = st[idx_k], st[0]
                                    back_sigmas[t] = tuple(st)
                                    pos0 = t * A_cnt + 0
                                    posk = t * A_cnt + ai_k
                                    back_o[pos0], back_o[posk] = back_o[posk], back_o[pos0]
                                assert tuple(back_sigmas) == sigmas and tuple(back_o) == o_flat
                                involution_checked += 1

                    # Enumerate all valid solutions and run 0-query decoder
                    if mode == "PLS":
                        I = Succ
                        sols = []
                        if Succ[0][0] is None:
                            sols.append(("src", 0, 0))
                        for col in range(W):
                            if Succ[T - 1][col] is not None:
                                sols.append(("last", T - 1, col))
                        for t in range(T - 1):
                            for col in range(W):
                                nxt = Succ[t][col]
                                if nxt is not None and Succ[t + 1][nxt] is None:
                                    sols.append(("sink", t, col))
                    else:
                        I = (Succ, Pred)
                        act = [[A_raw[t][inv_sigmas[t][c]] == 1 for c in range(W)] for t in range(T)]
                        sols = []
                        if not act[0][0]:
                            sols.append(("src0", 0, 0))
                        for col in range(W):
                            if act[T - 1][col]:
                                sols.append(("last", T - 1, col))
                        for t in range(1, T):
                            for col in range(W):
                                if not act[t][col]:
                                    pcol = Pred[t][col]
                                    if pcol is not None and act[t - 1][pcol] and Succ[t - 1][pcol] == col:
                                        sols.append(("psink", t, col))
                        for t in range(T - 1):
                            for col in range(W):
                                if (t, col) != (0, 0) and act[t][col]:
                                    pcol = Pred[t][col]
                                    has_p = (t >= 1 and pcol is not None and act[t - 1][pcol] and Succ[t - 1][pcol] == col)
                                    if not has_p:
                                        sols.append(("psrc", t, col))
                        for t in range(T):
                            acols = [c for c in range(W) if act[t][c]]
                            for c1, c2 in itertools.combinations(acols, 2):
                                sols.append(("par", t, c1, c2))

                    assert sols, "Totality violated!"
                    entry = graph_stats[I]
                    entry[0] += 1
                    fail_set_r = set()

                    for z in sols:
                        kind = z[0]
                        if kind in ("src", "src0"):
                            ok = o_val[0][0] in sol_set
                        elif kind == "last":
                            idx = inv_sigmas[z[1]][z[2]]
                            ok = (idx != 0) and (tracks[idx][0] in sol_set)
                        elif kind == "sink":
                            idx = inv_sigmas[z[1]][z[2]]
                            ok = (tracks[idx][0] in sol_set) if idx != 0 else (o_val[z[1] + 1][0] in sol_set)
                        elif kind == "psink":
                            idx = inv_sigmas[z[1]][z[2]]
                            ok = (tracks[idx][0] in sol_set) if idx != 0 else (o_val[z[1]][0] in sol_set)
                        elif kind == "psrc":
                            idx = inv_sigmas[z[1]][z[2]]
                            ok = (tracks[idx][0] in sol_set) if idx != 0 else (o_val[z[1] - 1][0] in sol_set)
                        elif kind == "par":
                            i1 = inv_sigmas[z[1]][z[2]]
                            i2 = inv_sigmas[z[1]][z[3]]
                            chosen = i1 if i1 != 0 else i2
                            ok = tracks[chosen][0] in sol_set
                        else:
                            raise AssertionError(kind)

                        # Step 3 claim: ONLY Type-2 on Track 0 can EVER fail!
                        if not ok:
                            assert kind == "last" and inv_sigmas[z[1]][z[2]] == 0
                            entry[1][z] += 1
                            fail_set_r.add(z)

                    if check_involution:
                        t_stars = {}
                        for ai_k, idx_k in enumerate(sol_tracks, start=1):
                            for t in range(T - 1):
                                if A_raw[t][0] == 0 and A_raw[t][idx_k] == 0:
                                    t_stars[(ai_k, idx_k)] = t
                                    break
                        r_records.append((sigmas, o_flat, I, frozenset(fail_set_r), t_stars))

        if check_involution:
            # Build Bayes-optimal deterministic adversary A*(I) and verify Psi: B x S(u) -> R \ B_all is injective!
            opt_A = {}
            for I_key, (_cnt, fm) in graph_stats.items():
                opt_A[I_key] = max(fm.items(), key=lambda kv: kv[1])[0] if fm else None
            b_all_set = set()
            b_eall_list = []
            for sigmas, o_flat, I_key, fset, t_stars in r_records:
                if opt_A[I_key] in fset:
                    b_all_set.add((sigmas, o_flat))
                    if len(t_stars) == len(sol_tracks):
                        b_eall_list.append((sigmas, o_flat, t_stars))
            psi_images = set()
            for sigmas, o_flat, t_stars in b_eall_list:
                for (ai_k, idx_k), t_star in t_stars.items():
                    new_sigmas = list(sigmas)
                    new_o = list(o_flat)
                    for t in range(t_star + 1, T):
                        st = list(sigmas[t])
                        st[0], st[idx_k] = st[idx_k], st[0]
                        new_sigmas[t] = tuple(st)
                        pos0 = t * A_cnt + 0
                        posk = t * A_cnt + ai_k
                        new_o[pos0], new_o[posk] = new_o[posk], new_o[pos0]
                    img = (tuple(new_sigmas), tuple(new_o))
                    assert img not in b_all_set, "Psi image failed instead of succeeding!"
                    assert img not in psi_images, "Psi is not injective!"
                    psi_images.add(img)
            assert len(psi_images) == len(b_eall_list) * len(sol_tracks)
            assert len(b_eall_list) * len(sol_tracks) <= total_r - len(b_eall_list)

        total_fail = sum(max(fm.values()) if fm else 0 for cnt, fm in graph_stats.values())
        exact_err = Fraction(total_fail, total_r)
        C = len(sol_set)
        p = Fraction(C, M)
        bound = Fraction(1, K * C + 1) + K * C * ((1 - p * p) ** (T - 1))
        assert exact_err <= bound, f"Exact err {exact_err} exceeded bound {bound}"
        print(
            f"  [Thm 1] mode={mode:5s} M={M} K={K} T={T} C={C}: "
            f"exact_err={exact_err}, bound={bound}, phi_checks={involution_checked}"
        )

    run_case(M=2, K=1, T=3, sol_set=frozenset([0]), mode="UEoPL", check_involution=True)
    run_case(M=2, K=1, T=3, sol_set=frozenset([0]), mode="PLS", check_involution=False)
    run_case(M=2, K=1, T=3, sol_set=frozenset([0, 1]), mode="UEoPL", check_involution=False)
    run_case(M=3, K=1, T=2, sol_set=frozenset([0]), mode="UEoPL", check_involution=True)
    run_case(M=1, K=2, T=3, sol_set=frozenset([0]), mode="UEoPL", check_involution=True)

    # Also verify closed-form tail inequality K*C*(1 - C^2/M^2)^(T-1) <= 1/K exactly!
    for M in (1, 2, 3, 4, 5):
        for K in (1, 2, 3, 6):
            W = K * M + 1
            T = 1 + max(W, M * M * ceil_log2(K * K * M))
            assert T >= W + 1 and T >= 3
            for C in range(1, M + 1):
                p = Fraction(C, M)
                tail = K * C * ((1 - p * p) ** (T - 1))
                assert tail <= Fraction(1, K), f"Tail failed for M={M},K={K},C={C}: {tail} > 1/{K}"
                total_bound = Fraction(1, K * C + 1) + tail
                assert total_bound < Fraction(2, K)
    print("SUITE 1 [THEOREM_1_UEOPL_COLLAPSE]: PASS")


# =============================================================================
# SUITE 2: Proposition 1.4 — Exact Bayes-optimal error of 5-line PPP collapse
# =============================================================================
def verify_prop14_ppp_collapse() -> None:
    for M, K, sol_set in [
        (2, 1, frozenset([0])),
        (2, 1, frozenset([0, 1])),
        (1, 1, frozenset([0])),
    ]:
        H = 2 * K * M
        P = H + 1
        pigeons = [0] + [(o, c, b) for o in range(M) for c in range(K) for b in (0, 1)]
        holes = [(o, c, b) for o in range(M) for c in range(K) for b in (0, 1)]
        perms_in = list(itertools.permutations(range(P)))
        perms_out = list(itertools.permutations(range(H)))
        graph_stats = defaultdict(lambda: [0, defaultdict(int)])
        total = H * len(perms_in) * len(perms_out)
        for h0 in range(H):
            raw = [0] * P
            raw[0] = h0
            for p_idx in range(1, P):
                o, c, b = pigeons[p_idx]
                raw[p_idx] = holes.index((o, c, 0)) if (o in sol_set) else holes.index((o, c, b))
            for pi_in in perms_in:
                inv_in = [0] * P
                for old_p, new_p in enumerate(pi_in):
                    inv_in[new_p] = old_p
                for pi_out in perms_out:
                    I = tuple(pi_out[raw[inv_in[new_p]]] for new_p in range(P))
                    entry = graph_stats[I]
                    entry[0] += 1
                    for p1 in range(P):
                        for p2 in range(p1 + 1, P):
                            if I[p1] == I[p2]:
                                q1, q2 = inv_in[p1], inv_in[p2]
                                chosen = q1 if q1 != 0 else q2
                                ok = pigeons[chosen][0] in sol_set
                                if not ok:
                                    entry[1][(p1, p2)] += 1
        total_fail = sum(max(fm.values()) if fm else 0 for cnt, fm in graph_stats.values())
        exact_err = Fraction(total_fail, total)
        C = len(sol_set)
        expected = Fraction(M - C, M * (K * C + 1))
        assert exact_err == expected, f"Mismatch: {exact_err} != {expected}"
        assert exact_err < Fraction(1, K + 1)
        print(f"  [Prop 1.4] M={M} K={K} C={C}: exact_err={exact_err} == formula={expected}")
    print("SUITE 2 [PROP_14_PPP_COLLAPSE]: PASS")


# =============================================================================
# SUITE 3: Theorem 2 — Private-to-Public Compiler + Razborov Embedding + Bounds
# =============================================================================
def verify_theorem2_compiler_and_razborov() -> None:
    # 3A: Test Lemma 2.1 exact inequality err_pub(f_{r*}, G) <= err_priv(f, g)
    # Construct concrete multi-instance private-coin tables (U inputs, R coins, O solutions)
    # where f(u, r) maps to an instance I and each (u, r, z) has success bit succ[u][r][z] in {0,1}.
    cases = [
        # Case 1: 4 inputs, 4 coins, 2 instances, 3 valid solutions per instance
        {
            "U": 4, "R": 4, "Z": 3,
            "inst": [
                [0, 0, 1, 1],
                [0, 1, 0, 1],
                [0, 0, 0, 0],
                [1, 1, 1, 1],
            ],
            "succ": [
                # u=0: for I=0 (r=0,1), z=0 succeeds on r=0, fails r=1; z=1 fails r=0, succ r=1; z=2 fails both
                [[1, 0, 0], [0, 1, 0], [1, 1, 1], [0, 1, 1]],
                # u=1
                [[1, 1, 0], [0, 1, 1], [1, 0, 1], [1, 1, 0]],
                # u=2: all coins give I=0; every z succeeds on >= 1 coin!
                [[1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 1]],
                # u=3: all coins give I=1; z=2 fails on ALL coins!
                [[1, 1, 0], [1, 1, 0], [1, 1, 0], [1, 1, 0]],
            ],
        },
        # Case 2: non-uniform coin weights!
        {
            "U": 3, "R": 3, "Z": 2,
            "weights": [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)],
            "inst": [[0, 0, 1], [0, 1, 1], [0, 0, 0]],
            "succ": [
                [[1, 0], [0, 1], [0, 0]],
                [[1, 1], [0, 1], [1, 0]],
                [[0, 1], [1, 0], [1, 1]],
            ],
        },
    ]
    for ci, cfg in enumerate(cases):
        U, R, Z = cfg["U"], cfg["R"], cfg["Z"]
        w = cfg.get("weights", [Fraction(1, R)] * R)
        assert sum(w) == 1
        # Exact err_priv
        err_priv = Fraction(0)
        for u in range(U):
            for r in range(R):
                I = cfg["inst"][u][r]
                denom = sum(w[rp] for rp in range(R) if cfg["inst"][u][rp] == I)
                max_fail = Fraction(0)
                for z in range(Z):
                    num = sum(w[rp] for rp in range(R) if cfg["inst"][u][rp] == I and cfg["succ"][u][rp][z] == 0)
                    f_val = Fraction(num, denom)
                    if f_val > max_fail:
                        max_fail = f_val
                err_priv += Fraction(1, U) * w[r] * max_fail
        # Exact err_pub(f_r, G_all) where G_all(u, z) succeeds iff exists r' in supp with succ[u][r'][z] == 1
        best_pub = Fraction(2)
        avg_pub = Fraction(0)
        for r in range(R):
            fail_u = 0
            for u in range(U):
                # Public-coin failure iff exists z such that for ALL r' in supp, succ[u][r'][z] == 0
                bad = any(all(cfg["succ"][u][rp][z] == 0 for rp in range(R)) for z in range(Z))
                if bad:
                    fail_u += 1
            ep = Fraction(fail_u, U)
            avg_pub += w[r] * ep
            if ep < best_pub:
                best_pub = ep
        assert avg_pub <= err_priv
        assert best_pub <= err_priv
        print(f"  [Lem 2.1] case {ci}: best_pub={best_pub} <= avg_pub={avg_pub} <= err_priv={err_priv}")

    # 3B: Exact Vandermonde rank verification of Razborov's Lemma 31/32 over Q!
    # Parameters: n=4, k=1, m=3, w=1 (so dim(V_i)=n-k=3, dim(V)=27)
    # Vandermonde vectors v_j = (1, j, j^2) for j in {0, 1, 2, 3} in Q^3
    def rank_over_Q(rows):
        mat = [[Fraction(x) for x in row] for row in rows]
        if not mat:
            return 0
        m_rows, m_cols = len(mat), len(mat[0])
        rk = 0
        for c in range(m_cols):
            piv = None
            for r in range(rk, m_rows):
                if mat[r][c] != 0:
                    piv = r
                    break
            if piv is None:
                continue
            mat[rk], mat[piv] = mat[piv], mat[rk]
            pv = mat[rk][c]
            mat[rk] = [Fraction(x, pv) for x in mat[rk]]
            for r in range(m_rows):
                if r != rk and mat[r][c] != 0:
                    fac = mat[r][c]
                    mat[r] = [mat[r][j] - fac * mat[rk][j] for j in range(m_cols)]
            rk += 1
        return rk

    n_val, k_val, m_val = 4, 1, 3
    dim_v = n_val - k_val
    vecs = [[Fraction(j ** e) for e in range(dim_v)] for j in range(n_val)]

    def embed(x):
        # Tensor product of vecs[x[0]] x vecs[x[1]] x vecs[x[2]]
        out = [Fraction(1)]
        for xi in x:
            v = vecs[xi]
            out = [a * b for a in out for b in v]
        return out

    # Check any n-k=3 vectors span Q^3
    for sub in itertools.combinations(range(n_val), dim_v):
        assert rank_over_Q([vecs[j] for j in sub]) == dim_v

    # Check Lemma 32 (cl:correctness-of-razborov-emb) on a concrete 2-DNF B over [4]^3!
    # B(x) = (x0==0 and x1==0) or (x1==1 and x2==2)  (width w=2)
    Z_set = [x for x in itertools.product(range(n_val), repeat=m_val) if (x[0] == 0 and x[1] == 0) or (x[1] == 1 and x[2] == 2)]
    rk_Z = rank_over_Q([embed(x) for x in Z_set])
    dim_V = dim_v ** m_val
    lhs = Fraction(rk_Z, dim_V)
    pr_B = Fraction(len(Z_set), n_val ** m_val)
    rhs = (Fraction(n_val, n_val - k_val) ** 2) * pr_B
    assert lhs <= rhs
    print(f"  [Razborov] dim(L(Z))/dim(V) = {lhs} <= (1-k/n)^(-w)*Pr[B] = {rhs}")

    # 3C: Check Theorem 2 exact Bernoulli bound across concrete N, d_f, d_g, s
    for N_exp in (40, 60, 100):
        N = 1 << N_exp
        d_f = N_exp * N_exp
        d_g = N_exp * N_exp
        s = (N_exp // 2) - ceil_log2(d_g + 2) - 4
        W = 2 * d_f + (1 << s) * (d_g + 2)
        assert W <= N
        # Verify Bernoulli: (1 - W/N)^W >= 1 - W^2/N > 2/3
        lb = 1 - Fraction(W * W, N)
        assert lb > Fraction(2, 3), f"Expected lb > 2/3, got {lb}"
    print("SUITE 3 [THEOREM_2_COMPILER_AND_BOUNDS]: PASS")


# =============================================================================
# SUITE 4: Lemma 3.1 — Exact verification of PPA_p <= PPA_q whenever p | q
# =============================================================================
def verify_lemma31_ppa_p_in_ppa_q() -> None:
    def check_mod_reduction(p: int, q: int, M: int) -> None:
        assert q % p == 0 and M % p != 0
        k = q // p
        assert (k * M) % q != 0
        # Build a valid partial p-partition with 1..p-1 leftover invalid vertices (set to None)
        P = {}
        full_blocks = M // p
        for b in range(full_blocks):
            blk = frozenset(range(b * p, (b + 1) * p))
            for x in blk:
                P[x] = blk
        for x in range(full_blocks * p, M):
            P[x] = None
        # Also test a mismatch corruption on block 0
        if full_blocks >= 1:
            P_corrupt = dict(P)
            P_corrupt[0] = frozenset([0] + list(range(1, p - 1)) + [M - 1]) if p > 2 else frozenset([0, M - 1])
            test_Ps = [P, P_corrupt]
        else:
            test_Ps = [P]

        for P_inst in test_Ps:
            V_q = [(x, i) for x in range(M) for i in range(k)]
            assert len(V_q) == k * M and len(V_q) % q != 0
            Pq = {}
            for x, i in V_q:
                if P_inst[x] is None:
                    Pq[(x, i)] = None
                else:
                    Pq[(x, i)] = frozenset((y, j) for y in P_inst[x] for j in range(k))
            # Check every Mod_q solution maps to a valid Mod_p solution!
            sols_q = []
            for v in V_q:
                blk = Pq[v]
                is_sol_q = (blk is None) or (len(blk) != q) or (v not in blk) or any(Pq[w] != blk for w in blk)
                if is_sol_q:
                    sols_q.append(v)
                    x = v[0]
                    bx = P_inst[x]
                    is_sol_p = (bx is None) or (len(bx) != p) or (x not in bx) or any(P_inst[y] != bx for y in bx)
                    assert is_sol_p, f"Mod_{q} solution {v} did not decode to Mod_{p} solution!"
            assert sols_q, "Mod_q instance must have a solution!"

    for p, q, M in [(2, 6, 5), (3, 6, 7), (3, 9, 8), (5, 15, 11), (5, 15, 14)]:
        check_mod_reduction(p, q, M)
    print("SUITE 4 [LEMMA_31_PPA_P_IN_PPA_Q]: PASS")


# =============================================================================
# SUITE 5: Lemma 3.2 — Rectangular-box V_box Mod_p construction & DP rank/unrank
# =============================================================================
def verify_lemma32_mod_p_box() -> None:
    def build_partite_balanced_hypergraph(ell: int):
        # ell-partite hypergraph on [ell] x {0, 1}: edges = {0, 1}^ell, signs = (-1)^(|e|_1)
        # Efficiently (ell - 1)-balanced over Z!
        E = list(itertools.product((0, 1), repeat=ell))
        eps = {e: (-1) ** sum(e) for e in E}
        e_star = (0,) * ell
        assert eps[e_star] == 1

        def sigma(S_layers, e):
            # S_layers is set of layers i in 0..ell-1 contained in S(e, iota)
            for i in range(ell):
                if i not in S_layers:
                    el = list(e)
                    el[i] = 1 - el[i]
                    return tuple(el)
            raise AssertionError("S hits all layers")

        return E, eps, e_star, sigma

    def test_box(p: int, r: int, ell: int) -> None:
        assert r * (p - 1) <= ell - 1
        E, eps, e_star, sigma = build_partite_balanced_hypergraph(ell)
        # Index set U_idx = ({None} U ([ell] x [1..p-1])^(p-1))^r
        ia_pairs = [(i, a) for i in range(ell) for a in range(1, p)]
        coord_opts = [None] + list(itertools.product(ia_pairs, repeat=p - 1))
        U_idx = list(itertools.product(coord_opts, repeat=r))

        def c_sign(e, iota):
            w = sum(1 for x in iota if x is not None)
            return eps[e] * ((-1) ** w)

        def mu(e, iota):
            return 1 if c_sign(e, iota) == 1 else (p - 1)

        def supp_layers(iota):
            s = set()
            for x in iota:
                if x is not None:
                    for (i, _a) in x:
                        s.add(i)
            return frozenset(s)

        v_star = (e_star, (None,) * r, 1)
        V_box = [
            (e, iota, alpha)
            for e in E
            for iota in U_idx
            for alpha in range(1, p + 1)
            if (e, iota, alpha) != v_star
        ]
        assert len(V_box) == len(E) * len(U_idx) * p - 1
        assert len(V_box) % p == p - 1

        # Build test labelings u on [ell] x {0, 1} (h_u sets (i, 0) -> 0^r)
        test_us = []
        for seed in range(4):
            h = {}
            for i in range(ell):
                h[(i, 0)] = (0,) * r
                h[(i, 1)] = tuple((seed * 5 + i * 2 + j + 1) % p for j in range(r))
            test_us.append(h)
        # All-1s on non-e* vertices
        test_us.append({(i, b): ((0,) * r if b == 0 else (1,) * r) for i in range(ell) for b in (0, 1)})

        for h in test_us:
            def eval_m(e, iota):
                for j, x in enumerate(iota):
                    if x is not None:
                        for (i, a) in x:
                            if h[(i, e[i])][j] < a:
                                return 0
                return 1

            def is_zero_edge(e):
                return all(sum(h[(i, e[i])][j] for i in range(ell)) % p == 0 for j in range(r))

            # Precompute DP & index maps per non-solution edge e != e_star
            dp_cache = {}
            for e in E:
                if e == e_star or is_zero_edge(e):
                    continue
                Q = [[(i, a) for i in range(ell) for a in range(1, p) if h[(i, e[i])][j] >= a] for j in range(r)]
                A = [[None] + list(itertools.product(Q[j], repeat=p - 1)) for j in range(r)]
                A_pos = [{val: idx for idx, val in enumerate(A[j])} for j in range(r)]
                E_cnt = [0] * (r + 1)
                O_cnt = [0] * (r + 1)
                E_cnt[r] = 1
                for j in range(r - 1, -1, -1):
                    sj = len(A[j]) - 1
                    E_cnt[j] = E_cnt[j + 1] + sj * O_cnt[j + 1]
                    O_cnt[j] = O_cnt[j + 1] + sj * E_cnt[j + 1]
                mu_even = 1 if eps[e] == 1 else (p - 1)
                mu_odd = (p - 1) if eps[e] == 1 else 1

                def make_sub(E_c, O_c, me, mo):
                    def sub(j, par):
                        return (me * E_c[j] + mo * O_c[j]) if par == 0 else (mo * E_c[j] + me * O_c[j])
                    return sub

                sub_fn = make_sub(E_cnt, O_cnt, mu_even, mu_odd)
                total_L = sub_fn(0, 0)
                assert total_L % p == 0, f"L(e;u)={total_L} not divisible by {p}!"
                dp_cache[e] = (A, A_pos, sub_fn, total_L)

            def P_u(node):
                e, iota, alpha = node
                m_e = mu(e, iota)
                if alpha > m_e:
                    # Case 1: unused slot
                    e2 = sigma(supp_layers(iota), e)
                    m_e2 = mu(e2, iota)
                    blk = [(e, iota, b) for b in range(m_e + 1, p + 1)] + [(e2, iota, b) for b in range(m_e2 + 1, p + 1)]
                    return frozenset(blk)
                if eval_m(e, iota) == 0:
                    # Case 2: used slot, m=0
                    e2 = sigma(supp_layers(iota), e)
                    m_e2 = mu(e2, iota)
                    blk = [(e, iota, b) for b in range(1, m_e + 1)] + [(e2, iota, b) for b in range(1, m_e2 + 1)]
                    return frozenset(blk)
                # Case 3: used slot, m=1
                assert e != e_star
                if is_zero_edge(e):
                    return None
                A, A_pos, sub_fn, _total_L = dp_cache[e]
                # Rank (iota, alpha)
                rank = 0
                par = 0
                for j in range(r):
                    idx_j = A_pos[j][iota[j]]
                    if idx_j > 0:
                        rank += sub_fn(j + 1, par)
                        rank += (idx_j - 1) * sub_fn(j + 1, par ^ 1)
                        par ^= 1
                rank += alpha - 1

                def unrank(k_idx):
                    out = []
                    pr = 0
                    rem = k_idx
                    for j in range(r):
                        c0 = sub_fn(j + 1, pr)
                        if rem < c0:
                            out.append(None)
                        else:
                            rem -= c0
                            c1 = sub_fn(j + 1, pr ^ 1)
                            q_i = rem // c1
                            rem %= c1
                            out.append(A[j][1 + q_i])
                            pr ^= 1
                    return (tuple(out), rem + 1)

                assert unrank(rank) == (iota, alpha)
                base = (rank // p) * p
                return frozenset((e, *unrank(base + t)) for t in range(p))

            # Verify EVERY single vertex in V_box!
            found_edges = set()
            for node in V_box:
                blk = P_u(node)
                if blk is None:
                    e = node[0]
                    assert e != e_star and is_zero_edge(e)
                    found_edges.add(e)
                else:
                    assert len(blk) == p
                    assert node in blk
                    for other in blk:
                        assert other != v_star
                        assert P_u(other) == blk
            assert found_edges, "Totality violated: no ZeroEdge solution found!"
        print(f"  [Lem 3.2] p={p} r={r} ell={ell} |V_box|={len(V_box)} (mod {p} = {len(V_box)%p}): ALL {len(test_us)} instances PASS")

    test_box(p=2, r=2, ell=3)
    test_box(p=3, r=1, ell=3)
    test_box(p=3, r=1, ell=4)

    # For larger (p=3, r=2, ell=5) and (p=5, r=1, ell=5), verify exact |V_box| mod p,
    # exact DP congruence L(e; u) == eps[e]*p_e(u) (mod p) across ALL 32 edges and all test u,
    # plus exact rank/unrank + P_u block symmetry on boundary & sampled vertices across all Cases 1/2/3a/3b!
    def test_box_large(p: int, r: int, ell: int) -> None:
        assert r * (p - 1) <= ell - 1
        E, eps, e_star, sigma = build_partite_balanced_hypergraph(ell)
        u_coord_sz = 1 + ((ell * (p - 1)) ** (p - 1))
        u_sz = u_coord_sz ** r
        v_box_sz = len(E) * u_sz * p - 1
        assert v_box_sz % p == p - 1

        def c_sign(e, iota):
            w = sum(1 for x in iota if x is not None)
            return eps[e] * ((-1) ** w)

        def mu(e, iota):
            return 1 if c_sign(e, iota) == 1 else (p - 1)

        def supp_layers(iota):
            s = set()
            for x in iota:
                if x is not None:
                    for (i, _a) in x:
                        s.add(i)
            return frozenset(s)

        v_star = (e_star, (None,) * r, 1)
        test_us = []
        for seed in range(4):
            h = {}
            for i in range(ell):
                h[(i, 0)] = (0,) * r
                h[(i, 1)] = tuple((seed * 5 + i * 2 + j + 1) % p for j in range(r))
            test_us.append(h)
        test_us.append({(i, b): ((0,) * r if b == 0 else (1,) * r) for i in range(ell) for b in (0, 1)})

        for h in test_us:
            def eval_m(e, iota):
                for j, x in enumerate(iota):
                    if x is not None:
                        for (i, a) in x:
                            if h[(i, e[i])][j] < a:
                                return 0
                return 1

            def is_zero_edge(e):
                return all(sum(h[(i, e[i])][j] for i in range(ell)) % p == 0 for j in range(r))

            dp_cache = {}
            sol_edges = 0
            for e in E:
                Q = [[(i, a) for i in range(ell) for a in range(1, p) if h[(i, e[i])][j] >= a] for j in range(r)]
                E_cnt = [0] * (r + 1)
                O_cnt = [0] * (r + 1)
                E_cnt[r] = 1
                for j in range(r - 1, -1, -1):
                    sj = len(Q[j]) ** (p - 1)
                    E_cnt[j] = E_cnt[j + 1] + sj * O_cnt[j + 1]
                    O_cnt[j] = O_cnt[j + 1] + sj * E_cnt[j + 1]
                mu_even = 1 if eps[e] == 1 else (p - 1)
                mu_odd = (p - 1) if eps[e] == 1 else 1
                total_L = mu_even * E_cnt[0] + mu_odd * O_cnt[0]
                p_e = 1 if is_zero_edge(e) else 0
                expected_mod = (eps[e] * p_e) % p
                assert total_L % p == expected_mod, f"DP congruence failed: {total_L % p} != {expected_mod}"
                if e != e_star and p_e == 1:
                    sol_edges += 1
                if e != e_star and p_e == 0:
                    def make_sub(E_c, O_c, me, mo):
                        def sub(j, par):
                            return (me * E_c[j] + mo * O_c[j]) if par == 0 else (mo * E_c[j] + me * O_c[j])
                        return sub
                    dp_cache[e] = (Q, make_sub(E_cnt, O_cnt, mu_even, mu_odd), total_L)
            assert sol_edges >= 1, "No non-special ZeroEdge solution!"

            def rank_tuple(Q_j, tup):
                base = len(Q_j)
                q_pos = {val: idx for idx, val in enumerate(Q_j)}
                val = 0
                for item in tup:
                    val = val * base + q_pos[item]
                return val

            def unrank_tuple(Q_j, idx):
                base = len(Q_j)
                out = [None] * (p - 1)
                rem = idx
                for pos in range(p - 2, -1, -1):
                    out[pos] = Q_j[rem % base]
                    rem //= base
                return tuple(out)

            def P_u(node):
                e, iota, alpha = node
                m_e = mu(e, iota)
                if alpha > m_e:
                    e2 = sigma(supp_layers(iota), e)
                    m_e2 = mu(e2, iota)
                    return frozenset(
                        [(e, iota, b) for b in range(m_e + 1, p + 1)]
                        + [(e2, iota, b) for b in range(m_e2 + 1, p + 1)]
                    )
                if eval_m(e, iota) == 0:
                    e2 = sigma(supp_layers(iota), e)
                    m_e2 = mu(e2, iota)
                    return frozenset(
                        [(e, iota, b) for b in range(1, m_e + 1)]
                        + [(e2, iota, b) for b in range(1, m_e2 + 1)]
                    )
                assert e != e_star
                if is_zero_edge(e):
                    return None
                Q, sub_fn, _total_L = dp_cache[e]
                rank = 0
                par = 0
                for j in range(r):
                    if iota[j] is not None:
                        idx_j = 1 + rank_tuple(Q[j], iota[j])
                        rank += sub_fn(j + 1, par)
                        rank += (idx_j - 1) * sub_fn(j + 1, par ^ 1)
                        par ^= 1
                rank += alpha - 1

                def unrank(k_idx):
                    out = []
                    pr = 0
                    rem = k_idx
                    for j in range(r):
                        c0 = sub_fn(j + 1, pr)
                        if rem < c0:
                            out.append(None)
                        else:
                            rem -= c0
                            c1 = sub_fn(j + 1, pr ^ 1)
                            q_i = rem // c1
                            rem %= c1
                            out.append(unrank_tuple(Q[j], q_i))
                            pr ^= 1
                    return (tuple(out), rem + 1)

                assert unrank(rank) == (iota, alpha)
                base_k = (rank // p) * p
                return frozenset((e, *unrank(base_k + t)) for t in range(p))

            # Check boundary nodes around v* and representative nodes across Cases 1, 2, 3a, 3b!
            probe_nodes = []
            # Unused slots of (e_star, bot^r) and all slots of (sigma(e_star), bot^r)
            e_partner = sigma(frozenset(), e_star)
            for a in range(2, p + 1):
                probe_nodes.append((e_star, (None,) * r, a))
            for a in range(1, p + 1):
                probe_nodes.append((e_partner, (None,) * r, a))
            # Check bot^r and non-bot tuples across all edges
            for e in E:
                for a in range(1, p + 1):
                    nd = (e, (None,) * r, a)
                    if nd != v_star:
                        probe_nodes.append(nd)
                # Build a valid m=1 non-bot tuple if possible and an m=0 tuple
                Q = [[(i, a) for i in range(ell) for a in range(1, p) if h[(i, e[i])][j] >= a] for j in range(r)]
                if all(len(Qj) > 0 for Qj in Q):
                    iota_1 = tuple((Q[j][0],) * (p - 1) for j in range(r))
                    for a in range(1, p + 1):
                        probe_nodes.append((e, iota_1, a))
                iota_0 = (((0, p - 1),) * (p - 1),) + (None,) * (r - 1)
                for a in range(1, p + 1):
                    probe_nodes.append((e, iota_0, a))
            for node in probe_nodes:
                blk = P_u(node)
                if blk is None:
                    assert node[0] != e_star and is_zero_edge(node[0])
                else:
                    assert len(blk) == p and node in blk
                    for other in blk:
                        assert other != v_star and P_u(other) == blk
        print(f"  [Lem 3.2 large] p={p} r={r} ell={ell} |V_box|={v_box_sz} (mod {p} = {v_box_sz%p}): DP+boundary PASS")

    test_box_large(p=3, r=2, ell=5)
    test_box_large(p=5, r=1, ell=5)
    print("SUITE 5 [LEMMA_32_RECTANGULAR_BOX_MOD_P]: PASS")


# =============================================================================
# SUITE 6: Theorem 3 — Exact Folded-RS Fact 2 & asymptotic parameter checks
# =============================================================================
def verify_theorem3_params() -> None:
    # 6A: Exact integer verification of Fact 2 (fact:YZcode) at ell = 4^14 = 2^28 (268,435,456)
    k = 14
    ell = 4 ** k
    q_root4 = 2 ** (k // 2)
    assert q_root4 ** 4 == ell
    s_val = q_root4 * q_root4
    assert s_val * s_val == ell
    F_sz = ell * ell
    n_val = F_sz - 1
    m_val = ell - 1
    assert n_val % m_val == 0 and n_val // m_val == ell + 1
    tau = (3 * ell) // 8
    assert 8 * tau == 3 * ell
    d_val = tau * m_val
    beta = ell
    alpha = ell ** q_root4

    # Exact integer Fact 2 Inequality 1:
    # (7 * (ell + 1) * (m - s + 1) * beta)^(s+1) >= (16 * (beta + s))^(s+1) * n * alpha * d^s
    lhs1 = pow(7 * (ell + 1) * (m_val - s_val + 1) * beta, s_val + 1)
    rhs1 = pow(16 * (beta + s_val), s_val + 1) * n_val * alpha * pow(d_val, s_val)
    assert lhs1 >= rhs1, f"Fact 2 Ineq 1 failed at ell={ell}"

    # Exact integer Fact 2 Inequality 2:
    # (beta + s)^(s+1) * n * alpha < d * |F|^(s+1)
    lhs2 = pow(beta + s_val, s_val + 1) * n_val * alpha
    rhs2 = d_val * pow(F_sz, s_val + 1)
    assert lhs2 < rhs2, f"Fact 2 Ineq 2 failed at ell={ell}"

    # 6B: Exact integer certification that W * b / p^r < 2^(-1000000) at ell = 4^14 for p in {2,3,5,7,11}:
    # Since ell = 2^(2k), W * b < ell^(q_root4 + 2*s_val) = 2^(2k * (q_root4 + 2*s_val)).
    # For each prime p, certify p^a >= 2^b with exact integer pow, then check (r // a) * b > 2k*(q_root4 + 2*s_val) + 1000000.
    num_exp_upper = 2 * k * (q_root4 + 2 * s_val)
    prime_witnesses = [(2, 1, 1), (3, 2, 3), (5, 3, 6), (7, 4, 11), (11, 2, 6)]
    for p, a_exp, b_exp in prime_witnesses:
        assert pow(p, a_exp) >= (1 << b_exp)
        r_val = tau // (p - 1)
        assert r_val >= 1
        den_exp_lower = (r_val // a_exp) * b_exp
        assert den_exp_lower > num_exp_upper + 1000000, f"Ratio bound failed for p={p}"
    print(f"  [Thm 3] ell=4^{k}: Fact 2 Ineq 1 & 2 EXACT PASS; W*b/p^r < 2^-1000000 for p in {{2,3,5,7,11}} PASS")

    # 6C: Direct unapproximated Fraction check of W * b / p^r < 2^-50 at ell = 4^8 = 65536
    ell_s = 4 ** 8
    q4_s = 16
    s_s = 256
    tau_s = (3 * ell_s) // 8
    W_s = (ell_s ** q4_s) - ell_s
    b_s = ell_s ** (2 * s_s)
    for p in (2, 3, 5, 7, 11):
        r_s = tau_s // (p - 1)
        ratio = Fraction(W_s * b_s, pow(p, r_s))
        assert ratio < Fraction(1, 1 << 50), f"Direct Fraction ratio failed at ell={ell_s}, p={p}"
    print(f"  [Thm 3] ell=4^8: direct Fraction W*b/p^r < 2^-50 for p in {{2,3,5,7,11}} PASS")
    print("SUITE 6 [THEOREM_3_FOLDED_RS_PARAMS]: PASS")


def main() -> None:
    assert_zero_floats_self()
    verify_theorem1_collapse()
    verify_prop14_ppp_collapse()
    verify_theorem2_compiler_and_razborov()
    verify_lemma31_ppa_p_in_ppa_q()
    verify_lemma32_mod_p_box()
    verify_theorem3_params()
    print("OVERALL: PASS")


if __name__ == "__main__":
    main()
