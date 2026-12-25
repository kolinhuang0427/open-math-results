#!/usr/bin/env python3
"""Exact zero-float verifier for Gimbert-Horn (2009) Algorithm 2 lower bound.

Constructs the normalized SSG family G_n (n = 1, 2, 3, 4) obtained by
encoding Fearnley's (2010) total-reward binary-counter MDP M_n with
rational discount factor gamma = 1 - 1/D, D = 16 * (n + 1)^2 * M^4,
M = (10n + 4) * 2^n.

Zero floats, zero '/', zero '//': all rational arithmetic uses
fractions.Fraction(int, int) and Fraction multiplication by
Fraction(den, num) so ZERO Div/FloorDiv AST nodes exist anywhere in
this file.
"""

from fractions import Fraction


def f_inv(x):
    """Exact reciprocal of nonzero Fraction without '/'."""
    assert x != 0
    if x.numerator > 0:
        return Fraction(x.denominator, x.numerator)
    return Fraction(-x.denominator, -x.numerator)


def f_div(a, b):
    """Exact quotient a / b of Fractions without '/'."""
    return a * f_inv(b)


def solve_linear_exact(A, b):
    """Exact Gaussian elimination over Q using Fraction, zero '/'."""
    sz = len(b)
    mat = [list(A[i]) + [b[i]] for i in range(sz)]
    for col in range(sz):
        piv = None
        for r in range(col, sz):
            if mat[r][col] != 0:
                piv = r
                break
        assert piv is not None, "Singular linear system"
        if piv != col:
            mat[col], mat[piv] = mat[piv], mat[col]
        inv_p = f_inv(mat[col][col])
        row_c = [x * inv_p for x in mat[col]]
        mat[col] = row_c
        for r in range(sz):
            if r != col and mat[r][col] != 0:
                fac = mat[r][col]
                row_r = mat[r]
                mat[r] = [row_r[c] - fac * row_c[c] for c in range(sz + 1)]
    return [mat[i][sz] for i in range(sz)]


def mdp_params(n):
    W = [((10 * n + 4) * (1 << k)) for k in range(n + 1)]
    M = W[n]
    D = 16 * (n + 1) * (n + 1) * M * M * M * M
    C = W[n - 1] + 4 * n + 1
    R_hi = W[n] + C
    return W, M, D, C, R_hi


def build_mdp(n):
    W, M, D, C, R_hi = mdp_params(n)
    q = Fraction(1, M)
    S = {}
    S[('c', n + 1)] = [('loop', Fraction(0), [(('c', n + 1), Fraction(1))])]
    S[('x',)] = (
        [(f'f{i}', Fraction(0), [(('f', i), Fraction(1))]) for i in range(1, n + 1)]
        + [(f'c{n + 1}', Fraction(-1), [(('c', n + 1), Fraction(1))])]
    )
    S[('y',)] = [(f'c{i}', Fraction(0), [(('c', i), Fraction(1))]) for i in range(1, n + 2)]
    S[('d', 0)] = [
        ('x', Fraction(4 * n + 1), [(('x',), Fraction(1))]),
        ('y', Fraction(4 * n + 1), [(('y',), Fraction(1))]),
    ]
    for k in range(1, 2 * n + 1):
        S[('d', k)] = [
            ('x', Fraction(0), [(('x',), Fraction(1))]),
            ('y', Fraction(0), [(('y',), Fraction(1))]),
            (f'd{k - 1}', Fraction(-1), [(('d', k - 1), Fraction(1))]),
        ]
    for i in range(1, n + 1):
        ab = [
            ('ai', Fraction(0), [(('g', i), q), (('b', i), 1 - q)]),
            ('y', Fraction(1), [(('y',), Fraction(1))]),
            ('x', Fraction(0), [(('x',), Fraction(1))]),
        ]
        for k in range(1, 2 * i + 1):
            ab.append((f'd{k}', Fraction(2 * k), [(('d', k), Fraction(1))]))
        for j in range(i + 1, n + 1):
            ab.append((f'f{j}', Fraction(4 * n + 1), [(('f', j), Fraction(1))]))
        S[('b', i)] = ab
        S[('g', i)] = [(f'r{i}', Fraction(W[i]), [(('r', i), Fraction(1))])]
        S[('f', i)] = [(f'b{i}', Fraction(-W[i - 1] - 4 * n), [(('b', i), Fraction(1))])]
        S[('c', i)] = [
            (f'f{i}', Fraction(4 * n + 1), [(('f', i), Fraction(1))]),
            (f'r{i}', Fraction(0), [(('r', i), Fraction(1))]),
        ]
        S[('r', i)] = [(f'c{j}', Fraction(-1), [(('c', j), Fraction(1))]) for j in range(i + 1, n + 2)]
    return S


def build_ssg(n):
    S = build_mdp(n)
    W, M, D, C, R_hi = mdp_params(n)
    eps = Fraction(1, D)
    gamma = Fraction(D - 1, D)
    lam = Fraction(1, 2 * D * R_hi)
    Vmax = sorted(S.keys())
    Vmin = ['wmin']
    VR = []
    E = {}
    delta = {}
    for s in Vmax:
        E[s] = []
        for aname, r, dist in S[s]:
            rv = (s, aname)
            VR.append(rv)
            E[s].append(rv)
            rp = r + C
            assert rp >= 1 and rp <= R_hi
            pT = lam * rp
            pS = eps - pT
            assert pT > 0 and pS > 0
            d_list = [('T', pT), ('S', pS)]
            for ns, p in dist:
                d_list.append((ns, gamma * p))
            assert sum((p for _, p in d_list), Fraction(0)) == 1
            delta[rv] = d_list
    sink_edge = (('x',), f'c{n + 1}')
    E['wmin'] = [sink_edge, 'T']
    V = set(Vmax) | set(Vmin) | set(VR) | {'T', 'S'}
    return {
        'n': n, 'S': S, 'V': V, 'Vmax': Vmax, 'Vmin': Vmin, 'VR': VR,
        'E': E, 'delta': delta, 'T': 'T', 'Sk': 'S',
        'W': W, 'M': M, 'D': D, 'C': C, 'R_hi': R_hi,
        'eps': eps, 'gamma': gamma, 'lam': lam,
    }


def det_att(V, Vmax_set, Vmin_set, E, X):
    att = set(X)
    strat = {}
    changed = True
    while changed:
        changed = False
        for v in V:
            if v in att:
                continue
            if v in Vmax_set:
                for w in E[v]:
                    if w in att:
                        att.add(v)
                        strat[v] = w
                        changed = True
                        break
            elif v in Vmin_set:
                if E[v] and all(w in att for w in E[v]):
                    att.add(v)
                    changed = True
    return att, strat


def compute_f_regions_and_strats(G, f):
    V = G['V']
    Vmax_set = set(G['Vmax'])
    Vmin_set = set(G['Vmin'])
    E = G['E']
    T = G['T']
    Sk = G['Sk']
    k = len(f)
    seen = {T}
    W_reg = {k + 1: {T}, 0: {Sk}}
    sigma = {}
    tau = {}
    for i in range(k, 0, -1):
        X = set(f[i - 1:]) | {T}
        att, st = det_att(V, Vmax_set, Vmin_set, E, X)
        Wi = att - seen
        W_reg[i] = Wi
        for v in Wi:
            if v in Vmax_set:
                sigma[v] = st[v]
            elif v in Vmin_set:
                chosen = None
                for w in E[v]:
                    if w not in seen:
                        chosen = w
                        break
                assert chosen is not None
                tau[v] = chosen
        seen |= Wi
    assert seen | {Sk} == V, "Unreachable vertex outside target attractor"
    fidx = {}
    for i, s in W_reg.items():
        for v in s:
            fidx[v] = i
    return W_reg, fidx, sigma, tau


def is_live(G, f, fidx):
    delta = G['delta']
    for i, r in enumerate(f, 1):
        if not any(fidx[w] > i and p > 0 for w, p in delta[r]):
            return False
    return True


def eval_g_sigma(G, sigma):
    """Exact values val_{sigma} in the 1-player game G[sigma]."""
    Vmax = G['Vmax']
    Vmin = G['Vmin']
    VR = G['VR']
    E = G['E']
    delta = G['delta']
    T = G['T']
    Sk = G['Sk']
    sidx = {s: i for i, s in enumerate(Vmax)}
    sz = len(Vmax)
    A = [[Fraction(0)] * sz for _ in range(sz)]
    b = [Fraction(0)] * sz
    for i, s in enumerate(Vmax):
        A[i][i] = Fraction(1)
        for w, p in delta[sigma[s]]:
            if w == T:
                b[i] += p
            elif w != Sk:
                A[i][sidx[w]] -= p
    sol = solve_linear_exact(A, b)
    vals = {T: Fraction(1), Sk: Fraction(0)}
    for s, v in zip(Vmax, sol):
        vals[s] = v
    for rv in VR:
        acc = Fraction(0)
        for w, p in delta[rv]:
            acc += p * vals[w]
        vals[rv] = acc
    for u in Vmin:
        vals[u] = min(vals[w] for w in E[u])
    # Verify Bellman equations for every vertex in G[sigma]
    for s in Vmax:
        assert vals[s] == vals[sigma[s]]
    for u in Vmin:
        assert vals[u] == min(vals[w] for w in E[u])
    for rv in VR:
        assert vals[rv] == sum((p * vals[w] for w, p in delta[rv]), Fraction(0))
    return vals


def eval_mdp(S, n, pi, gamma):
    states = sorted(S.keys())
    idx = {s: i for i, s in enumerate(states)}
    sz = len(states)
    A = [[Fraction(0)] * sz for _ in range(sz)]
    b = [Fraction(0)] * sz
    for i, s in enumerate(states):
        if s == ('c', n + 1) and gamma == 1:
            A[i][i] = Fraction(1)
            continue
        aname = pi[s]
        _, r, dist = next(a for a in S[s] if a[0] == aname)
        A[i][i] += 1
        b[i] += r
        for ns, p in dist:
            A[i][idx[ns]] -= gamma * p
    sol = solve_linear_exact(A, b)
    return {s: sol[i] for i, s in enumerate(states)}


def pi_B_base(n, B):
    pi = {('c', n + 1): 'loop'}
    for k in range(1, n + 1):
        pi[('g', k)] = f'r{k}'
        pi[('f', k)] = f'b{k}'
        pi[('c', k)] = f'f{k}' if k in B else f'r{k}'
        gt = [m for m in B if m > k]
        pi[('r', k)] = f'c{min(gt)}' if gt else f'c{n + 1}'
    pi[('y',)] = f'c{min(B)}' if B else f'c{n + 1}'
    pi[('x',)] = f'f{min(B)}' if B else f'c{n + 1}'
    return pi


def pi_B_j(n, B, j):
    pi = pi_B_base(n, B)
    for k in range(2 * n + 1):
        pi[('d', k)] = f'd{k - 1}' if (1 <= k <= j) else 'y'
    for l in range(1, n + 1):
        if l in B:
            pi[('b', l)] = 'ai'
        elif j == 0:
            pi[('b', l)] = 'y'
        elif j == 1:
            pi[('b', l)] = f'd{2 * l}'
        else:
            pi[('b', l)] = f'd{min(j - 1, 2 * l)}'
    return pi


def pi_B_R1(n, B, i):
    pi = pi_B_j(n, B, 2 * i + 2)
    pi[('b', i)] = 'ai'
    return pi


def pi_B_R2(n, B, i):
    pi = pi_B_j(n, B, min(2 * i + 3, 2 * n))
    for l in range(i + 1, n + 1):
        if l not in B:
            pi[('b', l)] = f'd{2 * i + 2}'
    pi[('b', i)] = 'ai'
    pi[('c', i)] = f'f{i}'
    pi[('x',)] = f'f{i}'
    for j in range(1, i):
        pi[('b', j)] = f'f{i}'
    return pi


def pi_B_R3(n, B, i):
    pi = pi_B_base(n, B)
    pi[('b', i)] = 'ai'
    pi[('c', i)] = f'f{i}'
    pi[('x',)] = f'f{i}'
    pi[('y',)] = f'c{i}'
    for j in range(1, i):
        pi[('r', j)] = f'c{i}'
        pi[('b', j)] = f'f{i}'
        pi[('c', j)] = f'f{j}'
    for k in range(2 * n + 1):
        pi[('d', k)] = 'x'
    for l in range(i + 1, n + 1):
        pi[('b', l)] = 'ai' if l in B else 'x'
    return pi


def expected_sequence(n):
    seq = []
    B = set()
    while len(B) < n:
        i = min(k for k in range(1, n + 1) if k not in B)
        for j in range(2 * i + 2):
            seq.append((f'B={sorted(B)},j={j}', pi_B_j(n, B, j)))
        seq.append((f'B={sorted(B)},R1', pi_B_R1(n, B, i)))
        seq.append((f'B={sorted(B)},R2', pi_B_R2(n, B, i)))
        seq.append((f'B={sorted(B)},R3', pi_B_R3(n, B, i)))
        B = (B | {i}) - set(range(1, i))
    for j in range(2 * n + 1):
        seq.append((f'FULL,j={j}', pi_B_j(n, B, j)))
    return seq


def suite1_alg2_exact():
    print('=== Suite 1: Exact Gimbert-Horn Algorithm 2 on G_1..G_3 ===')
    for n in [1, 2, 3]:
        G = build_ssg(n)
        exp_seq = expected_sequence(n)
        exp_iters = 9 * (1 << n) - 8
        assert len(exp_seq) == exp_iters

        # Verify normalization bounds (delta_0 <= val(v) <= 1 - eta_0 for all v not in {T, S})
        min_pT = min(dict(G['delta'][r])['T'] for r in G['VR'])
        min_pS = min(dict(G['delta'][r])['S'] for r in G['VR'])
        assert min_pT == G['lam'] and min_pT > 0
        assert min_pS >= G['eps'] * Fraction(1, 2) and min_pS > 0

        # Test two opposite adversarial tie-breaking orders on Line 6
        trajectories = []
        for mode in ['asc', 'desc']:
            pi0 = exp_seq[0][1]
            chosen = [rv for rv in G['VR'] if rv[1] == pi0[rv[0]]]
            rest = [rv for rv in G['VR'] if rv[1] != pi0[rv[0]]]
            f = tuple(rest + chosen)
            seen_strats = []
            for t in range(exp_iters + 5):
                _, fidx, sigma, tau = compute_f_regions_and_strats(G, f)
                assert is_live(G, f, fidx)
                # Confirm exact reduction identity for sigma_f and tau_f
                for s in G['Vmax']:
                    best_rv = max(G['E'][s], key=lambda rv: fidx[rv])
                    assert sigma[s] == best_rv
                assert tau['wmin'] == (('x',), f'c{n + 1}')

                vals = eval_g_sigma(G, sigma)
                # Since wmin points to (x, c_{n+1}) (not pointed to by anything else),
                # phi_f == val_{sigma_f} everywhere.
                assert all(min_pT <= vals[v] <= 1 - min_pS for v in G['V'] if v not in ('T', 'S'))
                # Record strategy as MDP policy
                pi_cur = {s: sigma[s][1] for s in G['Vmax']}
                seen_strats.append(pi_cur)
                if t < exp_iters:
                    assert pi_cur == exp_seq[t][1], f'Mismatch n={n} mode={mode} t={t}: {exp_seq[t][0]}'
                else:
                    # Once optimal strategy pi^* is reached at t = exp_iters - 1,
                    # any extra loop stays at pi^* until f becomes self-consistent.
                    assert pi_cur == exp_seq[-1][1], f'Left optimal n={n} mode={mode} t={t}'

                self_cons = all(vals[f[idx]] <= vals[f[idx + 1]] for idx in range(len(f) - 1))
                if self_cons:
                    # Confirm optimality via Bellman check
                    for s in G['Vmax']:
                        assert vals[sigma[s]] == max(vals[rv] for rv in G['E'][s])
                    assert t + 1 >= exp_iters
                    break
                # Strict unique argmax on every Max vertex with >= 2 outgoing edges
                for s in G['Vmax']:
                    if len(G['E'][s]) >= 2:
                        vs = sorted((vals[rv] for rv in G['E'][s]), reverse=True)
                        assert vs[0] > vs[1], f'Non-strict argmax n={n} t={t} s={s}'
                if mode == 'asc':
                    g = tuple(sorted(G['VR'], key=lambda rv: (vals[rv], rv)))
                else:
                    g = tuple(sorted(G['VR'], key=lambda rv: (vals[rv], tuple(-ord(ch) for ch in str(rv)))))
                # Confirm g is live and self-consistent in G[sigma_f]
                assert all(vals[g[idx]] <= vals[g[idx + 1]] for idx in range(len(g) - 1))
                f = g
            assert len(seen_strats) >= exp_iters
            trajectories.append(seen_strats[:exp_iters])
        assert trajectories[0] == trajectories[1]
        print(f'  G_{n}: |V|={len(G["V"])}, |V_R|={len(G["VR"])}, Alg2 loops={len(seen_strats)} >= {exp_iters}, asc==desc, strict_argmax=PASS')


def suite2_closed_forms_and_bounds():
    print('=== Suite 2: Closed forms, perturbation bound, and pi_{R2}^B identity (n=1..4) ===')
    for n in [1, 2, 3, 4]:
        G = build_ssg(n)
        S = G['S']
        W, M, D, C, gamma, lam = G['W'], G['M'], G['D'], G['C'], G['gamma'], G['lam']
        eps = G['eps']
        q = Fraction(1, M)
        # Check affine shift identity V_G(s) = lam * C / (1 - gamma) + lam * V_M(s)
        # and perturbation bound |V_gamma(s) - V_1(s)| <= (n+1)^2 * M^3 * eps
        # and |Q_gamma(s,a) - Q_1(s,a)| <= 2 * (n+1)^2 * M^3 * eps = 1/(8M).
        pert_v_bound = (n + 1) * (n + 1) * M * M * M * eps
        pert_q_bound = 2 * pert_v_bound
        assert pert_q_bound == Fraction(1, 8 * M)

        max_v1_abs = Fraction(0)
        r2_checked = 0
        seq = expected_sequence(n)
        for label, pi in seq:
            V1 = eval_mdp(S, n, pi, Fraction(1))
            Vg = eval_mdp(S, n, pi, gamma)
            # Check exact integer values of V1
            for s, v in V1.items():
                assert v.denominator == 1, f'Non-integer V1 at {label} {s}: {v}'
                if abs(v) > max_v1_abs:
                    max_v1_abs = abs(v)
                assert abs(Vg[s] - v) <= pert_v_bound
            # Verify exact affine correspondence on G_n for sample/all R2 and terminal, plus full n<=2
            if n <= 2 or label.endswith('R2') or label == 'FULL,j=0':
                sigma = {s: (s, pi[s]) for s in G['Vmax']}
                VG = eval_g_sigma(G, sigma)
                shift = lam * C * D
                for s in G['Vmax']:
                    assert VG[s] == shift + lam * Vg[s]
            # Verify Q-perturbation bound and exact strict argmax for next policy
            for s, acts in S.items():
                for aname, r, dist in acts:
                    q1 = r + sum((p * V1[ns] for ns, p in dist), Fraction(0))
                    qg = r + gamma * sum((p * Vg[ns] for ns, p in dist), Fraction(0))
                    assert abs(qg - q1) <= pert_q_bound
            # Verify exact algebraic identity at R2 for b_j (1 <= j <= i-2)
            if label.endswith(',R2'):
                B_str = label.split(',R2')[0][2:]
                B = set() if B_str == '[]' else set(int(t) for t in B_str.strip('[]').split(','))
                i = min(k for k in range(1, n + 1) if k not in B)
                for j in range(1, i - 1):
                    lhs = Vg[('b', j)] - gamma * Vg[('g', j)]
                    g2 = gamma * gamma
                    g3 = g2 * gamma
                    g4 = g3 * gamma
                    g5 = g4 * gamma
                    rhs = (
                        (1 - g5) * Vg[('b', j)]
                        - gamma * (1 - g3) * W[j]
                        + g2
                        - g3 * (4 * n + 1)
                        + g4 * (4 * n)
                    )
                    assert lhs == rhs
                    assert lhs > 0
                    q_fi = (4 * n + 1) + gamma * Vg[('f', i)]
                    q_aj = gamma * (1 - q) * Vg[('b', j)] + gamma * q * Vg[('g', j)]
                    assert q_fi - q_aj == eps * (1 - q) * Vg[('b', j)] + q * lhs
                    assert q_fi > q_aj
                    r2_checked += 1
        assert max_v1_abs == M - 1
        # Check exact closed-form vertex counts of G_n
        # |Vmax| = 1 (c_{n+1}) + 2 (x,y) + (2n+1) (d_k) + 5n (b,g,f,c,r) = 7n + 4
        assert len(G['Vmax']) == 7 * n + 4
        # |VR| = sum of out-degrees:
        #   c_{n+1}: 1; x: n+1; y: n+1; d_0: 2; d_1..d_{2n}: 6n;
        #   b_i: 3 + 2i + (n-i) = n+i+3 -> sum = n^2 + 3n + n(n+1)/2
        #   g_i: n; f_i: n; c_i: 2n; r_i: n(n+1)/2
        # Total = 2n^2 + 16n + 5
        assert len(G['VR']) == 2 * n * n + 16 * n + 5
        assert len(G['V']) == 2 * n * n + 23 * n + 12
        # Verify exact sequence transitions for all n=1..4 with gamma = 1 - 1/D
        for idx in range(len(seq) - 1):
            label, pi = seq[idx]
            _, exp_nxt = seq[idx + 1]
            Vg = eval_mdp(S, n, pi, gamma)
            for s, acts in S.items():
                if len(acts) == 1:
                    assert exp_nxt[s] == acts[0][0]
                    continue
                qs = sorted(
                    ((r + gamma * sum((p * Vg[ns] for ns, p in dist), Fraction(0)), aname)
                     for aname, r, dist in acts),
                    reverse=True,
                )
                assert qs[0][0] > qs[1][0], f'Non-strict at {n} {label} {s}'
                assert qs[0][1] == exp_nxt[s], f'Wrong next at {n} {label} {s}: {qs[0][1]} != {exp_nxt[s]}'
        # Terminal optimality
        _, pf = seq[-1]
        Vf = eval_mdp(S, n, pf, gamma)
        for s, acts in S.items():
            q_cur = next(
                r + gamma * sum((p * Vf[ns] for ns, p in dist), Fraction(0))
                for aname, r, dist in acts if aname == pf[s]
            )
            assert q_cur == max(
                r + gamma * sum((p * Vf[ns] for ns, p in dist), Fraction(0))
                for _, r, dist in acts
            )
        print(f'  n={n}: max|V1|={max_v1_abs}=M-1, |V_R|={len(G["VR"])}, |V|={len(G["V"])}, R2_identities={r2_checked}, {len(seq)} steps PASS')


def suite3_closed_form_V1_table():
    print('=== Suite 3: Closed-form V_1 formulas across all 2^n subsets and Phases A-D (n=1..4) ===')
    for n in [1, 2, 3, 4]:
        S = build_mdp(n)
        W, M, _, _, _ = mdp_params(n)
        for mask in range(1 << n):
            B = {k for k in range(1, n + 1) if (mask >> (k - 1)) & 1}
            # Phase A: pi_B_j for j=0 and max j
            js = [0, 2 * n] if len(B) == n else [0, 1, 2 * min(k for k in range(1, n + 1) if k not in B) + 1]
            for j in js:
                V1 = eval_mdp(S, n, pi_B_j(n, B, j), Fraction(1))
                assert all(-(M - 1) <= v <= M - 1 for v in V1.values())
                sumB = sum(W[m - 1] for m in B)
                assert V1[('y',)] == sumB
                assert V1[('x',)] == (sumB - (4 * n + 1) if B else -1)
                for k in range(1, n + 1):
                    r_exp = -1 + sum(W[m - 1] for m in B if m > k)
                    assert V1[('r', k)] == r_exp
                    if k in B:
                        assert V1[('b', k)] == W[k] + r_exp
                        assert V1[('c', k)] == sum(W[m - 1] for m in B if m >= k)
                        assert V1[('f', k)] == V1[('c', k)] - (4 * n + 1)
                    else:
                        assert V1[('c', k)] == r_exp
                for k in range(2 * n + 1):
                    if k <= j:
                        assert V1[('d', k)] == sumB + (4 * n + 1) - k
                    else:
                        assert V1[('d', k)] == sumB
            if len(B) == n:
                continue
            i = min(k for k in range(1, n + 1) if k not in B)
            U = sum(W[m - 1] for m in B if m > i)
            # Phase B: pi_B_R1
            V1B = eval_mdp(S, n, pi_B_R1(n, B, i), Fraction(1))
            assert all(-(M - 1) <= v <= M - 1 for v in V1B.values())
            assert V1B[('r', i)] == -1 + U
            assert V1B[('b', i)] == W[i] - 1 + U
            assert V1B[('g', i)] == W[i] - 1 + U
            assert V1B[('f', i)] == W[i - 1] - 4 * n - 1 + U
            assert V1B[('c', i)] == -1 + U
            for j in range(1, i):
                assert V1B[('b', j)] == W[i - 1] - 1 + U
                assert V1B[('c', j)] == W[i - 1] - W[j - 1] + U
                assert V1B[('r', j)] == W[i - 1] - W[j] - 1 + U
            assert V1B[('y',)] == W[i - 1] - W[0] + U
            assert V1B[('x',)] <= V1B[('y',)] - 1
            # Phase C: pi_B_R2
            V1C = eval_mdp(S, n, pi_B_R2(n, B, i), Fraction(1))
            assert all(-(M - 1) <= v <= M - 1 for v in V1C.values())
            assert V1C[('r', i)] == -1 + U
            assert V1C[('b', i)] == W[i] - 1 + U
            assert V1C[('f', i)] == W[i - 1] - 4 * n - 1 + U
            assert V1C[('c', i)] == W[i - 1] + U
            assert V1C[('x',)] == W[i - 1] - 4 * n - 1 + U
            for j in range(1, i):
                assert V1C[('b', j)] == W[i - 1] + U
                assert V1C[('f', j)] == W[i - 1] - W[j - 1] - 4 * n + U
                assert V1C[('c', j)] == W[i - 1] - W[j - 1] + 1 + U
                if j == i - 1:
                    assert V1C[('r', j)] == -1 + U
                    assert V1C[('g', j)] == W[i - 1] - 1 + U
                else:
                    assert V1C[('r', j)] == W[i - 1] - W[j] + U
                    assert V1C[('g', j)] == W[i - 1] + U
            assert V1C[('y',)] == (W[i - 1] - W[0] + 1 + U if i > 1 else U)
            # Phase D: pi_B_R3
            V1D = eval_mdp(S, n, pi_B_R3(n, B, i), Fraction(1))
            assert all(-(M - 1) <= v <= M - 1 for v in V1D.values())
            assert V1D[('y',)] == W[i - 1] + U
            assert V1D[('x',)] == W[i - 1] - 4 * n - 1 + U
            assert V1D[('c', i)] == W[i - 1] + U
            for j in range(1, i):
                assert V1D[('r', j)] == W[i - 1] - 1 + U
                assert V1D[('b', j)] == W[i - 1] + U
                assert V1D[('f', j)] == W[i - 1] - W[j - 1] - 4 * n + U
                assert V1D[('c', j)] == W[i - 1] - W[j - 1] + 1 + U
            assert V1D[('d', 0)] == W[i - 1] + U
            for k in range(1, 2 * n + 1):
                assert V1D[('d', k)] == W[i - 1] - 4 * n - 1 + U
        print(f'  n={n}: ALL Phase A-D closed-form V_1 identities and |V_1|<=M-1 verified on {1 << n} subsets')


def suite4_ast_purity():
    import ast
    with open(__file__, 'r', encoding='utf-8') as fh:
        tree = ast.parse(fh.read())
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == 'fl' + 'oat':
            bad.append(('fl' + 'oat_const', node.lineno))
        if isinstance(node, ast.Name) and node.id == 'fl' + 'oat':
            bad.append(('fl' + 'oat_name', node.lineno))
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            bad.append(('div_op', node.lineno))
    assert not bad, f'AST purity violation: {bad}'
    print('=== Suite 4: AST purity (0 floats, 0 float names, 0 Div/FloorDiv) PASS ===')


if __name__ == '__main__':
    suite1_alg2_exact()
    suite2_closed_form_check = suite2_closed_forms_and_bounds()
    suite3_closed_form_V1_table()
    suite4_ast_purity()
    print('ALL_CHECKS_PASSED')
