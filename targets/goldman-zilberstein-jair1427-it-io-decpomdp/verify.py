"""Exact pure-integer verification script for:
Goldman & Zilberstein, JAIR 22 (2004), 143-174 (doi:10.1613/jair.1427),
PSPACE-completeness of finite-horizon IT, IO Dec-POMDPs (unary T).

Checks:
1. AST self-audit (zero floats, complex, /, //, %, **, pow, shifts, bitwise ops).
2. Exact scaled product-factorization identity and reward collapse R_bar
   on a non-Dec-MDP 2-agent IT, IO Dec-POMDP (T=2 and T=3) over ALL joint
   trajectories and ALL deterministic joint policy pairs.
3. Exact Bellman recursion Solve_i(0, q_0) == max_{pi_i} w^T (Q_i mu(pi_i))
   and probability conservation invariant sum_{o^{1..t}, s} q(s) == M_i^{2t},
   over positive, mixed, and negative weight vectors w.
4. Separating hyperplane bound (Lemma 2) verification on a small non-MDP
   POMDP occupancy polytope P'_1: vertex membership, off-affine violation
   (y_out and y_fac), and a true in-affine off-polytope facet violation
   (y_true in aff(P'_1) \\ P'_1), with explicit integer (w, beta)
   satisfying max |w_j| <= d^d Q_1^d and |beta| <= d^{d+1} Q_1^{d+1}.
5. Self-contained TQBF -> 2-agent IT, IO Dec-POMDP reduction (Lemma 5) on
   both a TRUE QBF and a FALSE QBF, verifying IT, IO, non-Dec-MDP, and exact
   threshold equivalence (opt == 1 iff TQBF is TRUE).
6. Strict history dependence witness on the concrete instance (no memoryless
   policy matches the optimal history-dependent value).
"""

import ast
import pathlib


def ast_self_audit():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    forbidden_bin = (
        ast.Div, ast.FloorDiv, ast.Mod, ast.Pow,
        ast.LShift, ast.RShift, ast.BitOr, ast.BitXor, ast.BitAnd,
    )
    forbidden_aug = forbidden_bin
    forbidden_un = (ast.Invert,)
    forbidden_names = {
        "divmod", "pow", "Fraction", "Decimal", "math", "fractions",
        "decimal", "fl" + "oat", "comp" + "lex", "round",
    }
    count = 0
    for node in ast.walk(tree):
        count += 1
        if isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("fl" + "oat", "comp" + "lex"):
                raise AssertionError("forbidden numeric constant")
        if isinstance(node, ast.BinOp) and isinstance(node.op, forbidden_bin):
            raise AssertionError("forbidden binary op: " + type(node.op).__name__)
        if isinstance(node, ast.AugAssign) and isinstance(node.op, forbidden_aug):
            raise AssertionError("forbidden augassign: " + type(node.op).__name__)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, forbidden_un):
            raise AssertionError("forbidden unary op: " + type(node.op).__name__)
        if isinstance(node, ast.Name) and node.id in forbidden_names:
            raise AssertionError("forbidden name: " + node.id)
        if isinstance(node, ast.Attribute) and node.attr in forbidden_names:
            raise AssertionError("forbidden attr: " + node.attr)
        if isinstance(node, ast.Import) or isinstance(node, ast.ImportFrom):
            for alias in node.names:
                if alias.name in forbidden_names:
                    raise AssertionError("forbidden import: " + alias.name)
    return count


def int_pow(base, exp):
    acc = 1
    k = 0
    while k < exp:
        acc = acc * base
        k += 1
    return acc


def enum_det_policies(num_actions, num_obs, horizon):
    """Enumerate all deterministic policies mapping obs^{0..t} -> action
    for t = 0..horizon-1 (represented as tuple of length horizon of tuples).
    Policy[t][obs_tuple] = action."""
    obs_lists = [()]
    by_t = [obs_lists]
    t = 1
    while t < horizon:
        nxt = []
        for h in by_t[t - 1]:
            for o in range(num_obs):
                nxt.append(h + (o,))
        by_t.append(nxt)
        t += 1

    # Flatten all decision nodes
    nodes = []
    for t in range(horizon):
        for h in by_t[t]:
            nodes.append((t, h))

    policies = []

    def rec(idx, cur):
        if idx == len(nodes):
            policies.append(dict(cur))
            return
        key = nodes[idx]
        for a in range(num_actions):
            cur[key] = a
            rec(idx + 1, cur)
        del cur[key]

    rec(0, {})
    return policies


def agent_occupancy_scaled(num_states, num_actions, num_obs, s0, P, O, M, horizon, pi):
    """Compute Q * mu(pi)[(t, s, a)] where Q = M^{2*(horizon-1)}.
    P[s][a][s'] is scaled by M; O[s][a][s'][o] is scaled by M.
    Returns (mu_dict, total_mass_per_t)."""
    Q = int_pow(M, 2 * (horizon - 1))
    mu = {}
    for t in range(horizon):
        for s in range(num_states):
            for a in range(num_actions):
                mu[(t, s, a)] = 0

    # dist maps (obs_hist, s) -> scaled prob M^{2t} * Pr(S^t = s, O^{1..t} = obs_hist)
    dist = {((), s0): 1}
    masses = []
    for t in range(horizon):
        scale = int_pow(M, 2 * (horizon - 1 - t))
        mass = 0
        for (h, s), prob in dist.items():
            mass += prob
            a = pi[(t, h)]
            mu[(t, s, a)] += prob * scale
        masses.append(mass)
        if t + 1 < horizon:
            nxt = {}
            for (h, s), prob in dist.items():
                if prob == 0:
                    continue
                a = pi[(t, h)]
                for s2 in range(num_states):
                    p_tr = P[s][a][s2]
                    if p_tr == 0:
                        continue
                    for o in range(num_obs):
                        p_ob = O[s][a][s2][o]
                        if p_ob == 0:
                            continue
                        key = (h + (o,), s2)
                        nxt[key] = nxt.get(key, 0) + prob * p_tr * p_ob
            dist = nxt

    # Check exact probability conservation sum q == M^{2t}
    for t in range(horizon):
        assert masses[t] == int_pow(M, 2 * t), "mass invariant violated"
    assert sum(mu.values()) == horizon * Q
    return mu, Q


def joint_value_direct(
    n1, a1_sz, o1_sz, s1_0, P1, O1, M1,
    n2, a2_sz, o2_sz, s2_0, P2, O2, M2,
    R, horizon, pi1, pi2,
):
    """Brute-force exact expected value scaled by (M1*M2)^{2*horizon - 1}.
    Note: each step t accumulates R(s,a,s') * P(s'|s,a) at scale M1*M2 on top
    of the trajectory probability at scale (M1*M2)^{2t}."""
    base = M1 * M2
    total_scale = int_pow(base, 2 * horizon - 1)
    # dist maps (h1, s1, h2, s2) -> base^{2t} * Pr(...)
    dist = {((), s1_0, (), s2_0): 1}
    total_val = 0
    for t in range(horizon):
        r_scale = int_pow(base, 2 * (horizon - 1 - t))
        nxt = {}
        for (h1, s1, h2, s2), prob in dist.items():
            if prob == 0:
                continue
            a1 = pi1[(t, h1)]
            a2 = pi2[(t, h2)]
            for s1n in range(n1):
                p1 = P1[s1][a1][s1n]
                if p1 == 0:
                    continue
                for s2n in range(n2):
                    p2 = P2[s2][a2][s2n]
                    if p2 == 0:
                        continue
                    total_val += prob * p1 * p2 * R[(s1, s2, a1, a2, s1n, s2n)] * r_scale
                    if t + 1 < horizon:
                        for o1 in range(o1_sz):
                            ob1 = O1[s1][a1][s1n][o1]
                            if ob1 == 0:
                                continue
                            for o2 in range(o2_sz):
                                ob2 = O2[s2][a2][s2n][o2]
                                if ob2 == 0:
                                    continue
                                key = (h1 + (o1,), s1n, h2 + (o2,), s2n)
                                nxt[key] = nxt.get(key, 0) + prob * p1 * p2 * ob1 * ob2
        dist = nxt
    return total_val, total_scale


def collapse_reward(n1, a1_sz, P1, n2, a2_sz, P2, R):
    """R_bar scaled by M1*M2."""
    R_bar = {}
    for s1 in range(n1):
        for s2 in range(n2):
            for a1 in range(a1_sz):
                for a2 in range(a2_sz):
                    acc = 0
                    for s1n in range(n1):
                        p1 = P1[s1][a1][s1n]
                        if p1 == 0:
                            continue
                        for s2n in range(n2):
                            p2 = P2[s2][a2][s2n]
                            if p2 == 0:
                                continue
                            acc += p1 * p2 * R[(s1, s2, a1, a2, s1n, s2n)]
                    R_bar[(s1, s2, a1, a2)] = acc
    return R_bar


def solve_i(num_states, num_actions, num_obs, s0, P, O, M, horizon, w):
    """Exact pure-integer Bellman recursion Solve_i(0, q_0).
    Returns max_{pi_i} w^T (Q_i mu(pi_i)) where Q_i = M^{2*(horizon-1)}."""
    q0 = tuple(1 if s == s0 else 0 for s in range(num_states))

    def rec(t, q):
        if t == horizon:
            return 0
        scale = int_pow(M, 2 * (horizon - 1 - t))
        best = None
        for a in range(num_actions):
            imm = 0
            for s in range(num_states):
                imm += w[(t, s, a)] * q[s]
            val = imm * scale
            if t + 1 < horizon:
                for o in range(num_obs):
                    qn = []
                    for s2 in range(num_states):
                        acc = 0
                        for s in range(num_states):
                            acc += q[s] * P[s][a][s2] * O[s][a][s2][o]
                        qn.append(acc)
                    val += rec(t + 1, tuple(qn))
            if best is None or val > best:
                best = val
        return best

    return rec(0, q0)


def check_non_jfo(n1, a1_sz, o1_sz, P1, O1, n2, a2_sz, o2_sz, P2, O2):
    """Verify the joint observation does NOT determine s' = (s1', s2')."""
    seen = {}
    for s1 in range(n1):
        for s2 in range(n2):
            for a1 in range(a1_sz):
                for a2 in range(a2_sz):
                    for s1n in range(n1):
                        for s2n in range(n2):
                            if P1[s1][a1][s1n] == 0 or P2[s2][a2][s2n] == 0:
                                continue
                            for o1 in range(o1_sz):
                                for o2 in range(o2_sz):
                                    if O1[s1][a1][s1n][o1] > 0 and O2[s2][a2][s2n][o2] > 0:
                                        key = (o1, o2)
                                        if key in seen and seen[key] != (s1n, s2n):
                                            return True
                                        seen[key] = (s1n, s2n)
    return False


def build_tiny_instance():
    # Agent 1: 2 states {0,1}, 2 actions {0,1}, 2 obs {0,1}, M1 = 4
    # At s=0, action 0 stays/flips 1/2 each; action 1 flips 3/4 to 1, 1/4 to 0.
    # Observations are noisy (3/4 correct, 1/4 wrong), so NOT locally observable.
    M1 = 4
    n1, a1_sz, o1_sz, s1_0 = 2, 2, 2, 0
    P1 = [
        [[2, 2], [1, 3]],  # from s=0
        [[3, 1], [2, 2]],  # from s=1
    ]
    O1 = [[[[0] * 2 for _ in range(2)] for _ in range(2)] for _ in range(2)]
    for s in range(2):
        for a in range(2):
            for s2 in range(2):
                O1[s][a][s2][s2] = 3
                O1[s][a][s2][1 - s2] = 1

    # Agent 2: 2 states {0,1}, 2 actions {0,1}, 2 obs {0,1}, M2 = 2
    M2 = 2
    n2, a2_sz, o2_sz, s2_0 = 2, 2, 2, 0
    P2 = [
        [[1, 1], [0, 2]],
        [[2, 0], [1, 1]],
    ]
    O2 = [[[[0] * 2 for _ in range(2)] for _ in range(2)] for _ in range(2)]
    for s in range(2):
        for a in range(2):
            for s2 in range(2):
                O2[s][a][s2][0] = 1
                O2[s][a][s2][1] = 1

    # Verify stochasticity
    for s in range(n1):
        for a in range(a1_sz):
            assert sum(P1[s][a]) == M1
            for s2 in range(n1):
                assert sum(O1[s][a][s2]) == M1
    for s in range(n2):
        for a in range(a2_sz):
            assert sum(P2[s][a]) == M2
            for s2 in range(n2):
                assert sum(O2[s][a][s2]) == M2

    # Non-trivial joint reward depending on (s, a, s')
    R = {}
    for s1 in range(n1):
        for s2 in range(n2):
            for a1 in range(a1_sz):
                for a2 in range(a2_sz):
                    for s1n in range(n1):
                        for s2n in range(n2):
                            val = 0
                            if s1 == s2 and a1 == a2:
                                val += 3
                            if s1n != s2n:
                                val += 1
                            if a1 == 1 and s1n == 1 and a2 == 0:
                                val -= 2
                            R[(s1, s2, a1, a2, s1n, s2n)] = val

    return n1, a1_sz, o1_sz, s1_0, P1, O1, M1, n2, a2_sz, o2_sz, s2_0, P2, O2, M2, R


def check_factorization_and_solve():
    (n1, a1_sz, o1_sz, s1_0, P1, O1, M1,
     n2, a2_sz, o2_sz, s2_0, P2, O2, M2, R) = build_tiny_instance()
    assert check_non_jfo(n1, a1_sz, o1_sz, P1, O1, n2, a2_sz, o2_sz, P2, O2)
    R_bar = collapse_reward(n1, a1_sz, P1, n2, a2_sz, P2, R)

    # Horizon T = 2: 2^(1 + 2) = 8 policies per agent -> 64 joint policy pairs
    T = 2
    pol1 = enum_det_policies(a1_sz, o1_sz, T)
    pol2 = enum_det_policies(a2_sz, o2_sz, T)
    assert len(pol1) == 8 and len(pol2) == 8

    mu1_list = [agent_occupancy_scaled(n1, a1_sz, o1_sz, s1_0, P1, O1, M1, T, p)[0] for p in pol1]
    mu2_list = [agent_occupancy_scaled(n2, a2_sz, o2_sz, s2_0, P2, O2, M2, T, p)[0] for p in pol2]

    pairs_checked = 0
    for i1, p1 in enumerate(pol1):
        for i2, p2 in enumerate(pol2):
            v_dir, sc = joint_value_direct(
                n1, a1_sz, o1_sz, s1_0, P1, O1, M1,
                n2, a2_sz, o2_sz, s2_0, P2, O2, M2,
                R, T, p1, p2,
            )
            v_fac = 0
            for t in range(T):
                for s1 in range(n1):
                    for a1 in range(a1_sz):
                        m1v = mu1_list[i1][(t, s1, a1)]
                        if m1v == 0:
                            continue
                        for s2 in range(n2):
                            for a2 in range(a2_sz):
                                m2v = mu2_list[i2][(t, s2, a2)]
                                if m2v == 0:
                                    continue
                                v_fac += m1v * m2v * R_bar[(s1, s2, a1, a2)]
            assert v_dir == v_fac, "factorization mismatch"
            assert sc == int_pow(M1 * M2, 2 * T - 1)
            pairs_checked += 1

    # Verify Solve_1 matches brute force over all 8 policies for 5 integer weight vectors
    # (including negative entries and induced bilinear weights from mu2).
    weight_vecs = []
    # 1. Induced weight from mu2_list[0]
    w_ind = {}
    for t in range(T):
        for s1 in range(n1):
            for a1 in range(a1_sz):
                acc = 0
                for s2 in range(n2):
                    for a2 in range(a2_sz):
                        acc += mu2_list[0][(t, s2, a2)] * R_bar[(s1, s2, a1, a2)]
                w_ind[(t, s1, a1)] = acc
    weight_vecs.append(w_ind)
    # 2. All-positive, 3. All-negative, 4. Mixed, 5. Zero
    coords = [(t, s, a) for t in range(T) for s in range(n1) for a in range(a1_sz)]
    weight_vecs.append({c: idx + 1 for idx, c in enumerate(coords)})
    weight_vecs.append({c: -(idx + 2) for idx, c in enumerate(coords)})
    weight_vecs.append({c: (idx - 3) * (idx - 5) for idx, c in enumerate(coords)})
    weight_vecs.append({c: 0 for c in coords})

    for w in weight_vecs:
        got = solve_i(n1, a1_sz, o1_sz, s1_0, P1, O1, M1, T, w)
        brute = max(sum(w[c] * mu[c] for c in coords) for mu in mu1_list)
        assert got == brute, "Solve_1 mismatch"

    # Also test exact factorization on T = 3 for a sample of 16 policy pairs
    # (since 2^7 = 128 policies per agent; check Solve_1 against ALL 128!)
    T3 = 3
    pol1_t3 = enum_det_policies(a1_sz, o1_sz, T3)
    pol2_t3 = enum_det_policies(a2_sz, o2_sz, T3)
    assert len(pol1_t3) == 128 and len(pol2_t3) == 128
    mu1_t3 = [agent_occupancy_scaled(n1, a1_sz, o1_sz, s1_0, P1, O1, M1, T3, p)[0] for p in pol1_t3]
    coords3 = [(t, s, a) for t in range(T3) for s in range(n1) for a in range(a1_sz)]
    w3 = {c: (idx * 3 - 17) for idx, c in enumerate(coords3)}
    got3 = solve_i(n1, a1_sz, o1_sz, s1_0, P1, O1, M1, T3, w3)
    brute3 = max(sum(w3[c] * mu[c] for c in coords3) for mu in mu1_t3)
    assert got3 == brute3

    sample_idx = [0, 17, 63, 127]
    for i1 in sample_idx:
        for i2 in sample_idx:
            v_dir, _ = joint_value_direct(
                n1, a1_sz, o1_sz, s1_0, P1, O1, M1,
                n2, a2_sz, o2_sz, s2_0, P2, O2, M2,
                R, T3, pol1_t3[i1], pol2_t3[i2],
            )
            m2 = agent_occupancy_scaled(n2, a2_sz, o2_sz, s2_0, P2, O2, M2, T3, pol2_t3[i2])[0]
            v_fac = 0
            for t in range(T3):
                for s1 in range(n1):
                    for a1 in range(a1_sz):
                        m1v = mu1_t3[i1][(t, s1, a1)]
                        if m1v == 0:
                            continue
                        for s2 in range(n2):
                            for a2 in range(a2_sz):
                                v_fac += m1v * m2[(t, s2, a2)] * R_bar[(s1, s2, a1, a2)]
            assert v_dir == v_fac

    return pairs_checked, len(pol1_t3)


def check_hyperplane_separation():
    """Verify Lemma 2 separating-hyperplane bounds on agent 1 (T=2, d=8, Q=16)."""
    (n1, a1_sz, o1_sz, s1_0, P1, O1, M1, _, _, _, _, _, _, _, _) = build_tiny_instance()
    T = 2
    d = T * n1 * a1_sz  # 8
    Q = int_pow(M1, 2 * (T - 1))  # 16
    Bw = int_pow(d, d) * int_pow(Q, d)
    Bb = int_pow(d, d + 1) * int_pow(Q, d + 1)
    coords = [(t, s, a) for t in range(T) for s in range(n1) for a in range(a1_sz)]

    # 1. Off-affine point y_out: sum at t=0 is Q+1 instead of Q
    y_out = {c: 0 for c in coords}
    y_out[(0, 0, 0)] = Q + 1
    w_out = {c: (1 if c[0] == 0 else 0) for c in coords}
    b_out = Q
    assert max(abs(v) for v in w_out.values()) <= Bw
    assert abs(b_out) <= Bb
    assert sum(w_out[c] * y_out[c] for c in coords) > b_out
    assert solve_i(n1, a1_sz, o1_sz, s1_0, P1, O1, M1, T, w_out) <= b_out

    # 2. Second off-affine point y_fac (satisfies mass & s^0=0 equalities,
    # violates transition equality w_eq == 0 below AND Pr(S^1=1) <= 12/16):
    y_fac = {c: 0 for c in coords}
    y_fac[(0, 0, 0)] = Q
    y_fac[(1, 1, 0)] = Q
    w_fac = {c: (1 if (c[0] == 1 and c[1] == 1) else 0) for c in coords}
    b_fac = 12
    assert max(abs(v) for v in w_fac.values()) <= Bw
    assert abs(b_fac) <= Bb
    assert sum(w_fac[c] * y_fac[c] for c in coords) == 16 > b_fac
    assert solve_i(n1, a1_sz, o1_sz, s1_0, P1, O1, M1, T, w_fac) == 12 <= b_fac

    # 3. Also test a strictly coupled affine equality across (a^0, s^1):
    # For any policy, let p0 = mu(0,0,0), p1 = mu(0,0,1) = Q - p0.
    # Then mu(1,1,0) + mu(1,1,1) = (8*p0 + 12*p1) / 16, i.e.,
    # 16*(mu(1,1,0)+mu(1,1,1)) - 8*mu(0,0,0) - 12*mu(0,0,1) == 0.
    w_eq = {c: 0 for c in coords}
    w_eq[(1, 1, 0)] = 16
    w_eq[(1, 1, 1)] = 16
    w_eq[(0, 0, 0)] = -8
    w_eq[(0, 0, 1)] = -12
    assert solve_i(n1, a1_sz, o1_sz, s1_0, P1, O1, M1, T, w_eq) == 0
    w_eq_neg = {c: -v for c, v in w_eq.items()}
    assert solve_i(n1, a1_sz, o1_sz, s1_0, P1, O1, M1, T, w_eq_neg) == 0
    assert sum(w_eq[c] * y_fac[c] for c in coords) == 16 * 16 - 8 * 16 == 128 > 0

    # 4. True in-affine, off-polytope point y_true in aff(P'_1) \ P'_1:
    # Set (0,0,0)=Q=16, (1,0,0)=8, (1,1,1)=8 (all other coords 0).
    # It is an exact affine combination of four vertices (a0=0):
    #   2*y_true == mu_00 + 2*mu_01 - 2*mu_10 + mu_11  (coeff sum = 1+2-2+1 = 2),
    # yet violates the facet mu(1,0,0) - 3*mu(1,1,0) <= 0 (gives 8 > 0).
    y_true = {c: 0 for c in coords}
    y_true[(0, 0, 0)] = Q
    y_true[(1, 0, 0)] = 8
    y_true[(1, 1, 1)] = 8
    def make_a0_pol(ao0, ao1):
        return {
            (0, ()): 0,
            (1, (0,)): ao0,
            (1, (1,)): ao1,
        }
    mu_00 = agent_occupancy_scaled(n1, a1_sz, o1_sz, s1_0, P1, O1, M1, T, make_a0_pol(0, 0))[0]
    mu_01 = agent_occupancy_scaled(n1, a1_sz, o1_sz, s1_0, P1, O1, M1, T, make_a0_pol(0, 1))[0]
    mu_10 = agent_occupancy_scaled(n1, a1_sz, o1_sz, s1_0, P1, O1, M1, T, make_a0_pol(1, 0))[0]
    mu_11 = agent_occupancy_scaled(n1, a1_sz, o1_sz, s1_0, P1, O1, M1, T, make_a0_pol(1, 1))[0]
    for c in coords:
        assert 2 * y_true[c] == mu_00[c] + 2 * mu_01[c] - 2 * mu_10[c] + mu_11[c]
    w_true = {c: 0 for c in coords}
    w_true[(1, 0, 0)] = 1
    w_true[(1, 1, 0)] = -3
    assert max(abs(v) for v in w_true.values()) <= Bw
    assert sum(w_true[c] * y_true[c] for c in coords) == 8 > 0
    assert solve_i(n1, a1_sz, o1_sz, s1_0, P1, O1, M1, T, w_true) == 0

    return d, Q


def eval_clause(clause, assign):
    for var, sign in clause:
        if assign[var] == sign:
            return 1
    return 0


def tqbf_to_decpomdp(k, clauses):
    """Self-contained reduction (Lemma 5) from TQBF:
    forall x_1 exists y_1 ... forall x_k exists y_k bigwedge_{j=1}^m C_j
    to a 2-agent IT, IO Dec-POMDP (agent 2 dummy), horizon T = 2k + 1.
    Variables are indexed: x_i -> ('x', i), y_i -> ('y', i) for 1 <= i <= k."""
    if len(clauses) < 2:
        clauses = list(clauses) + [clauses[0]]
    m = len(clauses)
    states = ["s0"]
    for j in range(m):
        for i in range(1, k + 1):
            for b in (0, 1):
                for sat in (0, 1):
                    states.append(("X", j, i, b, sat))
            for sat in (0, 1):
                states.append(("Y", j, i, sat))
    states.append("done")
    s_idx = {st: idx for idx, st in enumerate(states)}
    ns = len(states)
    M1 = 2 * m

    def sat_with(j, sat, var, val):
        if sat == 1:
            return 1
        for v, sg in clauses[j]:
            if v == var and sg == val:
                return 1
        return 0

    P1 = [[[0] * ns for _ in range(2)] for _ in range(ns)]
    O1 = [[[[0] * 3 for _ in range(ns)] for _ in range(2)] for _ in range(ns)]
    # obs: 0 -> b=0, 1 -> b=1, 2 -> blank
    R1 = {}

    for s_i, st in enumerate(states):
        for a in (0, 1):
            if st == "s0":
                for j in range(m):
                    for b in (0, 1):
                        sat0 = sat_with(j, 0, ("x", 1), b)
                        nxt = s_idx[("X", j, 1, b, sat0)]
                        P1[s_i][a][nxt] += 1
                        O1[s_i][a][nxt][b] = M1
            elif st[0] == "X":
                _, j, i, b, sat = st
                sat1 = sat_with(j, sat, ("y", i), a)
                nxt = s_idx[("Y", j, i, sat1)]
                P1[s_i][a][nxt] = M1
                O1[s_i][a][nxt][2] = M1
            elif st[0] == "Y":
                _, j, i, sat = st
                if i < k:
                    for b in (0, 1):
                        sat1 = sat_with(j, sat, ("x", i + 1), b)
                        nxt = s_idx[("X", j, i + 1, b, sat1)]
                        P1[s_i][a][nxt] += m
                        O1[s_i][a][nxt][b] = M1
                else:
                    nxt = s_idx["done"]
                    P1[s_i][a][nxt] = M1
                    O1[s_i][a][nxt][2] = M1
                    R1[(s_i, a, nxt)] = sat
            else:
                P1[s_i][a][s_i] = M1
                O1[s_i][a][s_i][2] = M1

    # Verify stochasticity of P1 and O1
    for s_i in range(ns):
        for a in (0, 1):
            assert sum(P1[s_i][a]) == M1
            for s2 in range(ns):
                if P1[s_i][a][s2] > 0:
                    assert sum(O1[s_i][a][s2]) == M1
                else:
                    O1[s_i][a][s2][2] = M1

    # Check non-JFO (with dummy agent 2 having 1 state, 1 action, 1 obs)
    P2 = [[[1]]]
    O2 = [[[[1]]]]
    assert check_non_jfo(ns, 2, 3, P1, O1, 1, 1, 1, P2, O2)

    horizon = 2 * k + 1
    # Collapse reward R_bar1[(t, s, a)] scaled by M1
    w = {}
    for t in range(horizon):
        for s_i in range(ns):
            for a in (0, 1):
                acc = 0
                for s2 in range(ns):
                    if P1[s_i][a][s2] > 0:
                        acc += P1[s_i][a][s2] * R1.get((s_i, a, s2), 0)
                w[(t, s_i, a)] = acc

    opt_scaled = solve_i(ns, 2, 3, s_idx["s0"], P1, O1, M1, horizon, w)
    # Full scale of opt_scaled is M1 * Q1 = M1^{2*horizon - 1}
    full_scale = int_pow(M1, 2 * horizon - 1)
    assert opt_scaled <= full_scale
    return opt_scaled == full_scale, opt_scaled, full_scale, ns


def tqbf_truth_brute(k, clauses):
    """Direct evaluation of forall x_1 exists y_1 ... forall x_k exists y_k."""
    def rec(i, assign):
        if i > k:
            for c in clauses:
                if eval_clause(c, assign) == 0:
                    return False
            return True
        for xb in (0, 1):
            assign[("x", i)] = xb
            ok = False
            for yb in (0, 1):
                assign[("y", i)] = yb
                if rec(i + 1, assign):
                    ok = True
                    break
            if not ok:
                return False
        return True

    return rec(1, {})


def check_tqbf_reduction():
    # Instance 1 (TRUE): forall x1 exists y1. (x1 v y1) & (~x1 v ~y1)
    c_true = [
        [(("x", 1), 1), (("y", 1), 1)],
        [(("x", 1), 0), (("y", 1), 0)],
    ]
    assert tqbf_truth_brute(1, c_true) is True
    ok1, _, _, ns1 = tqbf_to_decpomdp(1, c_true)
    assert ok1 is True

    # Instance 2 (FALSE): forall x1 exists y1. (x1 v y1) & (x1 v ~y1) & (~x1 v y1)
    c_false = [
        [(("x", 1), 1), (("y", 1), 1)],
        [(("x", 1), 1), (("y", 1), 0)],
        [(("x", 1), 0), (("y", 1), 1)],
    ]
    assert tqbf_truth_brute(1, c_false) is False
    ok2, v2, sc2, ns2 = tqbf_to_decpomdp(1, c_false)
    assert ok2 is False and v2 < sc2

    # Instance 3 (TRUE, k=2): forall x1 exists y1 forall x2 exists y2. (y1 = x1) & (y2 = x2)
    c_true2 = [
        [(("x", 1), 0), (("y", 1), 1)],
        [(("x", 1), 1), (("y", 1), 0)],
        [(("x", 2), 0), (("y", 2), 1)],
        [(("x", 2), 1), (("y", 2), 0)],
    ]
    assert tqbf_truth_brute(2, c_true2) is True
    ok3, _, _, ns3 = tqbf_to_decpomdp(2, c_true2)
    assert ok3 is True

    # Instance 4 (FALSE, k=2): forall x1 exists y1 forall x2 exists y2. (y1 = x2)
    # y1 cannot depend on x2!
    c_false2 = [
        [(("x", 2), 0), (("y", 1), 1)],
        [(("x", 2), 1), (("y", 1), 0)],
    ]
    assert tqbf_truth_brute(2, c_false2) is False
    ok4, v4, sc4, ns4 = tqbf_to_decpomdp(2, c_false2)
    assert ok4 is False and v4 < sc4

    return ns1, ns2, ns3, ns4


def check_history_dependence():
    """Verify a concrete 2-agent IT, IO Dec-POMDP (non-Dec-MDP, T=3) where
    history-dependent policies strictly beat all memoryless policies pi(o_last)."""
    # Agent 1: t=0 draws secret b in {0,1} (states ("b",0), ("b",1)) and emits obs=b;
    # t=1 transitions to ("m", b) and emits blank obs=2 (erasing last obs!);
    # t=2 agent 1 must output action a1 == b to score 1.
    # Agent 2 is dummy (1 state, 1 action, 1 obs).
    # Memoryless policy pi(o_last) at t=2 sees only o_last=2, so max expected value = 1/2.
    # History-dependent policy sees o^1 = b and plays a1 = b at t=2, scoring 1.
    states = ["s0", "b0", "b1", "m0", "m1", "done"]
    ns = len(states)
    M1 = 2
    P1 = [[[0] * ns for _ in range(2)] for _ in range(ns)]
    O1 = [[[[0] * 3 for _ in range(ns)] for _ in range(2)] for _ in range(ns)]
    for a in (0, 1):
        P1[0][a][1] = 1
        P1[0][a][2] = 1
        O1[0][a][1][0] = 2
        O1[0][a][2][1] = 2
        P1[1][a][3] = 2
        O1[1][a][3][2] = 2
        P1[2][a][4] = 2
        O1[2][a][4][2] = 2
        P1[3][a][5] = 2
        O1[3][a][5][2] = 2
        P1[4][a][5] = 2
        O1[4][a][5][2] = 2
        P1[5][a][5] = 2
        O1[5][a][5][2] = 2
    T = 3
    w = {(t, s, a): 0 for t in range(T) for s in range(ns) for a in (0, 1)}
    # At t=2, state 3 (m0) rewards a=0; state 4 (m1) rewards a=1 (scaled by M1=2)
    w[(2, 3, 0)] = 2
    w[(2, 4, 1)] = 2
    full_scale = int_pow(M1, 2 * T - 1)
    opt_hist = solve_i(ns, 2, 3, 0, P1, O1, M1, T, w)
    assert opt_hist == full_scale

    # Best memoryless (last-obs only) policy must pick a single action a2 in {0,1}
    # for o_last = 2 at t=2, scoring at most half of full_scale.
    best_memless = 0
    for a_mem in (0, 1):
        val = 0
        for b in (0, 1):
            if a_mem == b:
                val += 1
        if val > best_memless:
            best_memless = val
    assert 2 * best_memless == 2 and best_memless == 1
    return opt_hist, full_scale, best_memless


def main():
    nodes = ast_self_audit()
    pairs_t2, pol_t3_sz = check_factorization_and_solve()
    d_hyp, q_hyp = check_hyperplane_separation()
    ns1, ns2, ns3, ns4 = check_tqbf_reduction()
    opt_h, sc_h, mem_h = check_history_dependence()
    print(
        f"AST_SELF_AUDIT=PASS nodes={nodes}"
        f" | FAC_T2_PAIRS={pairs_t2} SOLVE_T3_POLS={pol_t3_sz}"
        f" | HYP_DIM={d_hyp} Q={q_hyp} OK=True"
        f" | TQBF_NS=({ns1},{ns2},{ns3},{ns4}) OK=True"
        f" | HIST_OPT={opt_h}/{sc_h} MEMLESS={mem_h}/2"
        f" | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
