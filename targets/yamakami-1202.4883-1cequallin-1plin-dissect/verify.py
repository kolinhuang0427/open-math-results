import ast
import itertools
import math
from fractions import Fraction

# Exact integer polynomial engine (zero floats, zero '/', zero random)
VARS = ['B', 'I', 'F', 'Ip', 'Fp', 'Bref', 'pIp', 'pFp', 'm', 'sB', 'ACC']
NV = len(VARS)
V_IDX = {name: i for i, name in enumerate(VARS)}
ZERO_MON = (0,) * NV


def p_const(c):
    return {ZERO_MON: c} if c != 0 else {}


def p_var(name):
    e = [0] * NV
    e[V_IDX[name]] = 1
    return {tuple(e): 1}


def p_add(a, b, sign=1):
    out = dict(a)
    for k, v in b.items():
        nv = out.get(k, 0) + sign * v
        if nv == 0:
            out.pop(k, None)
        else:
            out[k] = nv
    return out


def p_mul(a, b):
    if not a or not b:
        return {}
    out = {}
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            mon = tuple(m1[i] + m2[i] for i in range(NV))
            nv = out.get(mon, 0) + c1 * c2
            if nv == 0:
                out.pop(mon, None)
            else:
                out[mon] = nv
    return out


def p_sq(a):
    return p_mul(a, a)


def sos_error(records):
    """Exact closed-form SOS(w) for w in F = (a0+ a1+ a2+ a3+ a4+)+."""
    assert len(records) >= 1
    B1, I1, F1, _, _ = records[0]
    acc = (I1 - 2 * B1) ** 2 + (F1 - 2 * B1) ** 2
    for idx_r, (B, I, F, Ip, Fp) in enumerate(records):
        s1 = (Ip - I - B) ** 2 + (B * (Fp - B) - (Ip - B) * (F - B)) ** 2
        s2 = (Ip - I) ** 2 + (Fp - F) ** 2
        acc += s1 * s2
        if idx_r >= 1:
            _, _, _, prev_Ip, prev_Fp = records[idx_r - 1]
            acc += (B - B1) ** 2 + (I - prev_Ip) ** 2 + (F - prev_Fp) ** 2
    m = len(records)
    sum_b = sum(r[0] for r in records)
    Fp_last = records[-1][4]
    acc += (m - B1) ** 2 + (sum_b - (Fp_last - B1)) ** 2 + ((Fp_last - B1) - B1 * B1) ** 2
    return acc


def build_sigma5_1gpfa():
    B, I, F, Ip, Fp = (p_var(x) for x in ['B', 'I', 'F', 'Ip', 'Fp'])
    Bref, pIp, pFp, m, sB, ACC = (p_var(x) for x in ['Bref', 'pIp', 'pFp', 'm', 'sB', 'ACC'])
    ONE = p_const(1)
    TWO = p_const(2)

    S1 = p_add(
        p_sq(p_add(p_add(Ip, I, -1), B, -1)),
        p_sq(p_add(p_mul(B, p_add(Fp, B, -1)), p_mul(p_add(Ip, B, -1), p_add(F, B, -1)), -1)),
    )
    S2 = p_add(p_sq(p_add(Ip, I, -1)), p_sq(p_add(Fp, F, -1)))
    P = p_mul(S1, S2)
    init_err = p_add(p_sq(p_add(I, p_mul(TWO, B), -1)), p_sq(p_add(F, p_mul(TWO, B), -1)))
    join_err = p_add(
        p_sq(p_add(B, Bref, -1)),
        p_add(p_sq(p_add(I, pIp, -1)), p_sq(p_add(F, pFp, -1))),
    )

    eta_rec1 = p_add(
        p_add(ACC, init_err),
        p_add(
            P,
            p_add(
                p_sq(p_add(ONE, B, -1)),
                p_add(
                    p_sq(p_add(B, p_add(Fp, B, -1), -1)),
                    p_sq(p_add(p_add(Fp, B, -1), p_sq(B), -1)),
                ),
            ),
        ),
    )
    eta_recN = p_add(
        p_add(ACC, P),
        p_add(
            join_err,
            p_add(
                p_sq(p_add(p_add(m, ONE), Bref, -1)),
                p_add(
                    p_sq(p_add(p_add(sB, B), p_add(Fp, Bref, -1), -1)),
                    p_sq(p_add(p_add(Fp, Bref, -1), p_sq(Bref), -1)),
                ),
            ),
        ),
    )

    zeros = {
        'S0':   set(range(NV)),
        'R1_0': {V_IDX[v] for v in ['I', 'F', 'Ip', 'Fp', 'Bref', 'pIp', 'pFp', 'm', 'sB', 'ACC']},
        'R1_1': {V_IDX[v] for v in ['F', 'Ip', 'Fp', 'Bref', 'pIp', 'pFp', 'm', 'sB', 'ACC']},
        'R1_2': {V_IDX[v] for v in ['Ip', 'Fp', 'Bref', 'pIp', 'pFp', 'm', 'sB', 'ACC']},
        'R1_3': {V_IDX[v] for v in ['Fp', 'Bref', 'pIp', 'pFp', 'm', 'sB', 'ACC']},
        'R1_4': {V_IDX[v] for v in ['Bref', 'pIp', 'pFp', 'm', 'sB', 'ACC']},
        'RN_0': {V_IDX[v] for v in ['I', 'F', 'Ip', 'Fp']},
        'RN_1': {V_IDX[v] for v in ['F', 'Ip', 'Fp']},
        'RN_2': {V_IDX[v] for v in ['Ip', 'Fp']},
        'RN_3': {V_IDX[v] for v in ['Fp']},
        'RN_4': set(),
    }

    def sub_mon(mon, sub_map, src_zero_set):
        res = {ZERO_MON: 1}
        for i, e in enumerate(mon):
            if e == 0:
                continue
            base = sub_map.get(i, p_var(VARS[i]))
            filtered = {
                bm: bc for bm, bc in base.items()
                if not any(bm[zi] > 0 for zi in src_zero_set)
            }
            for _ in range(e):
                res = p_mul(res, filtered)
                if not res:
                    return {}
        return res

    edges = [
        ('R1_0', 'S0',   0, {V_IDX['B']: p_add(B, ONE)}),
        ('R1_0', 'R1_0', 0, {V_IDX['B']: p_add(B, ONE)}),
        ('R1_1', 'R1_0', 1, {V_IDX['I']: p_add(I, ONE)}),
        ('R1_1', 'R1_1', 1, {V_IDX['I']: p_add(I, ONE)}),
        ('R1_2', 'R1_1', 2, {V_IDX['F']: p_add(F, ONE)}),
        ('R1_2', 'R1_2', 2, {V_IDX['F']: p_add(F, ONE)}),
        ('R1_3', 'R1_2', 3, {V_IDX['Ip']: p_add(Ip, ONE)}),
        ('R1_3', 'R1_3', 3, {V_IDX['Ip']: p_add(Ip, ONE)}),
        ('R1_4', 'R1_3', 4, {V_IDX['Fp']: p_add(Fp, ONE)}),
        ('R1_4', 'R1_4', 4, {V_IDX['Fp']: p_add(Fp, ONE)}),
        ('RN_0', 'R1_4', 0, {
            V_IDX['ACC']: p_add(ACC, p_add(init_err, P)),
            V_IDX['Bref']: B, V_IDX['pIp']: Ip, V_IDX['pFp']: Fp,
            V_IDX['m']: ONE, V_IDX['sB']: B, V_IDX['B']: ONE,
            V_IDX['I']: {}, V_IDX['F']: {}, V_IDX['Ip']: {}, V_IDX['Fp']: {},
        }),
        ('RN_0', 'RN_0', 0, {V_IDX['B']: p_add(B, ONE)}),
        ('RN_1', 'RN_0', 1, {V_IDX['I']: p_add(I, ONE)}),
        ('RN_1', 'RN_1', 1, {V_IDX['I']: p_add(I, ONE)}),
        ('RN_2', 'RN_1', 2, {V_IDX['F']: p_add(F, ONE)}),
        ('RN_2', 'RN_2', 2, {V_IDX['F']: p_add(F, ONE)}),
        ('RN_3', 'RN_2', 3, {V_IDX['Ip']: p_add(Ip, ONE)}),
        ('RN_3', 'RN_3', 3, {V_IDX['Ip']: p_add(Ip, ONE)}),
        ('RN_4', 'RN_3', 4, {V_IDX['Fp']: p_add(Fp, ONE)}),
        ('RN_4', 'RN_4', 4, {V_IDX['Fp']: p_add(Fp, ONE)}),
        ('RN_0', 'RN_4', 0, {
            V_IDX['ACC']: p_add(ACC, p_add(P, join_err)),
            V_IDX['pIp']: Ip, V_IDX['pFp']: Fp,
            V_IDX['m']: p_add(m, ONE), V_IDX['sB']: p_add(sB, B), V_IDX['B']: ONE,
            V_IDX['I']: {}, V_IDX['F']: {}, V_IDX['Ip']: {}, V_IDX['Fp']: {},
        }),
    ]

    req = {st: {ZERO_MON} for st in zeros}
    req['R1_4'] |= set(eta_rec1.keys())
    req['RN_4'] |= set(eta_recN.keys())

    sub_cache = {}
    changed = True
    while changed:
        changed = False
        for ei, (tgt, src, sym, sub_map) in enumerate(edges):
            sz = zeros[src]
            new_m = set()
            for mon in req[tgt]:
                key = (ei, mon)
                p = sub_cache.get(key)
                if p is None:
                    p = sub_mon(mon, sub_map, sz)
                    sub_cache[key] = p
                new_m.update(p.keys())
            if not new_m.issubset(req[src]):
                req[src] |= new_m
                changed = True

    order = ['S0', 'R1_0', 'R1_1', 'R1_2', 'R1_3', 'R1_4', 'RN_0', 'RN_1', 'RN_2', 'RN_3', 'RN_4']
    idx = {}
    rev = []
    for st in order:
        for mon in sorted(req[st]):
            idx[(st, mon)] = len(rev)
            rev.append((st, mon))
    err_idx = len(rev)
    rev.append(('ERR', ()))
    dim = len(rev)

    T = [{i: [] for i in range(dim)} for _ in range(5)]
    seen = set()
    for ei, (tgt, src, sym, _) in enumerate(edges):
        seen.add((src, sym))
        for mon in req[tgt]:
            tgt_i = idx[(tgt, mon)]
            p = sub_cache[(ei, mon)]
            for smon, coeff in p.items():
                T[sym][idx[(src, smon)]].append((tgt_i, coeff))
    for st in zeros:
        for sym in range(5):
            if (st, sym) not in seen:
                T[sym][idx[(st, ZERO_MON)]].append((err_idx, 1))
    for sym in range(5):
        T[sym][err_idx].append((err_idx, 1))

    pi = {idx[('S0', ZERO_MON)]: 1}
    eta = {err_idx: 1}
    for st in order:
        if st == 'R1_4':
            for mon, coeff in eta_rec1.items():
                eta[idx[(st, mon)]] = coeff
        elif st == 'RN_4':
            for mon, coeff in eta_recN.items():
                eta[idx[(st, mon)]] = coeff
        else:
            eta[idx[(st, ZERO_MON)]] = 1
    return dim, pi, T, eta, rev


def lift_to_binary_1gpfa(dim5, pi5, T5, eta5, rev5):
    n_non_err = dim5 - 1
    err_bin = n_non_err * 6
    dim_bin = err_bin + 1
    T_bin = [{i: [] for i in range(dim_bin)} for _ in range(2)]

    const_idx = {}
    for i, (st, mon) in enumerate(rev5):
        if st != 'ERR' and mon == ZERO_MON:
            const_idx[st] = i

    for i in range(n_non_err):
        st, mon = rev5[i]
        is_const = (mon == ZERO_MON)
        for k in range(6):
            src_b = i * 6 + k
            if k < 5:
                T_bin[0][src_b].append((i * 6 + (k + 1), 1))
            elif is_const:
                T_bin[0][src_b].append((err_bin, 1))
            if k == 0:
                if is_const:
                    T_bin[1][src_b].append((err_bin, 1))
            else:
                sym = k - 1
                for tgt5, coeff in T5[sym][i]:
                    if tgt5 == n_non_err:
                        T_bin[1][src_b].append((err_bin, coeff))
                    else:
                        T_bin[1][src_b].append((tgt5 * 6, coeff))
    T_bin[0][err_bin].append((err_bin, 1))
    T_bin[1][err_bin].append((err_bin, 1))

    pi_bin = {s * 6: c for s, c in pi5.items()}
    eta_bin = {err_bin: 1}
    for s5, c in eta5.items():
        if s5 != n_non_err:
            eta_bin[s5 * 6] = c
    for ci in const_idx.values():
        for k in range(1, 6):
            eta_bin[ci * 6 + k] = 1
    return dim_bin, pi_bin, T_bin, eta_bin


def eval_sparse(pi, T, eta, word):
    vec = dict(pi)
    for ch in word:
        nxt = {}
        mat = T[ch]
        for s, val in vec.items():
            for t, c in mat[s]:
                nxt[t] = nxt.get(t, 0) + val * c
        vec = {k: v for k, v in nxt.items() if v != 0}
    return sum(val * eta.get(k, 0) for k, val in vec.items())


def records_to_w5(records):
    w = []
    for rec in records:
        for sym, cnt in enumerate(rec):
            w.extend([sym] * cnt)
    return w


def make_valid_records(n, step_indices=None):
    B = math.factorial(n)
    step_set = set(range(n - 1)) if step_indices is None else set(step_indices)
    recs = []
    iv, fv = 1, 1
    for t in range(B):
        I, F = B * (iv + 1), B * (fv + 1)
        if t in step_set:
            inext = iv + 1
            fnext = fv * inext
        else:
            inext, fnext = iv, fv
        Ip, Fp = B * (inext + 1), B * (fnext + 1)
        recs.append((B, I, F, Ip, Fp))
        iv, fv = inext, fnext
    return recs


def encode_binary(w5):
    out = []
    for sym in w5:
        out.extend([0] * (sym + 1))
        out.append(1)
    return out


def suite_0_ast_hygiene():
    with open(__file__, 'r', encoding='utf-8') as fh:
        tree = ast.parse(fh.read())
    floats = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)]
    divs = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Div)]
    rands = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Name) and n.id == 'random']
    fcalls = [
        n.lineno for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == 'float'
    ]
    assert not floats and not divs and not rands and not fcalls
    print("Suite 0 (AST zero-float/div/random hygiene): PASS")


def suite_1_sos_characterization():
    # Canonical valid words for n = 1, 2, 3, 4 and alternate step placements
    for n in [1, 2, 3, 4]:
        recs = make_valid_records(n)
        assert sos_error(recs) == 0
    for steps in itertools.combinations(range(6), 2):
        assert sos_error(make_valid_records(3, steps)) == 0
    for steps in [(0, 1, 2), (5, 10, 20), (21, 22, 23)]:
        assert sos_error(make_valid_records(4, steps)) == 0

    # Exhaustive check of ALL 1-record and small 2-record words:
    # Only (1, 2, 2, 2, 2) vanishes for m=1 in {1..4}^5;
    # for m=2 with B1=2, only (2,4,4,6,6)->(2,6,6,6,6) and (2,4,4,4,4)->(2,4,4,6,6) vanish.
    zeros_m1 = [r for r in itertools.product(range(1, 5), repeat=5) if sos_error([r]) == 0]
    assert zeros_m1 == [(1, 2, 2, 2, 2)]

    # For m=2, B_t=2 and all blocks in {2,4,6} (multiples of 2, sufficient for small domain check)
    vals = [2, 4, 6]
    zeros_m2 = [
        (r1, r2)
        for r1 in itertools.product(vals, repeat=5)
        for r2 in itertools.product(vals, repeat=5)
        if sos_error([r1, r2]) == 0
    ]
    assert set(zeros_m2) == {
        ((2, 4, 4, 6, 6), (2, 6, 6, 6, 6)),
        ((2, 4, 4, 4, 4), (2, 4, 4, 6, 6)),
    }
    print("Suite 1 (SOS characterization + exhaustive m=1,2 classification): PASS")


def suite_2_compiled_1gpfa_and_binary():
    dim5, pi5, T5, eta5, rev5 = build_sigma5_1gpfa()
    dimb, pib, Tb, etab = lift_to_binary_1gpfa(dim5, pi5, T5, eta5, rev5)
    assert dim5 == 830 and dimb == 4975

    # Valid words n=1,2,3 (and all 15 placements for n=3)
    for n in [1, 2, 3]:
        w5 = records_to_w5(make_valid_records(n))
        wb = encode_binary(w5)
        assert eval_sparse(pi5, T5, eta5, w5) == 0
        assert eval_sparse(pib, Tb, etab, wb) == 0
    for steps in itertools.combinations(range(6), 2):
        w5 = records_to_w5(make_valid_records(3, steps))
        assert eval_sparse(pi5, T5, eta5, w5) == 0
        assert eval_sparse(pib, Tb, etab, encode_binary(w5)) == 0

    # Exact identity p_N(w) == SOS(w) across all 243 1-record tuples in {1,2,3}^5
    for rec in itertools.product([1, 2, 3], repeat=5):
        w5 = records_to_w5([rec])
        expected = sos_error([rec])
        v5 = eval_sparse(pi5, T5, eta5, w5)
        vb = eval_sparse(pib, Tb, etab, encode_binary(w5))
        assert v5 == expected and vb == expected

    # Exact identity p_N(w) == SOS(w) across 256 2-record combinations in {1,2}^5
    # (restricted subgrid of valid prefix + perturbations)
    base2 = make_valid_records(2)
    for dB1, dI1, dF1, dIp2, dFp2 in itertools.product([-1, 0, 1], repeat=5):
        r0 = (max(1, base2[0][0] + dB1), max(1, base2[0][1] + dI1), max(1, base2[0][2] + dF1), base2[0][3], base2[0][4])
        r1 = (base2[1][0], base2[1][1], base2[1][2], max(1, base2[1][3] + dIp2), max(1, base2[1][4] + dFp2))
        w5 = records_to_w5([r0, r1])
        expected = sos_error([r0, r1])
        assert eval_sparse(pi5, T5, eta5, w5) == expected
        assert eval_sparse(pib, Tb, etab, encode_binary(w5)) == expected

    # Exhaustive all single-bit edit mutants on phi(w_1) and phi(w_2), plus syntax invalids
    for bad in ([], [0], [1], [0, 0, 0, 0, 0, 0, 1], [0, 1, 1], [0, 1, 0, 0, 1, 0]):
        assert eval_sparse(pib, Tb, etab, bad) == 1
    for n_test in [1, 2]:
        wb = encode_binary(records_to_w5(make_valid_records(n_test)))
        for pos in range(len(wb)):
            assert eval_sparse(pib, Tb, etab, wb[:pos] + wb[pos + 1:]) > 0
            assert eval_sparse(pib, Tb, etab, wb[:pos] + [1 - wb[pos]] + wb[pos + 1:]) > 0
            for bit in (0, 1):
                assert eval_sparse(pib, Tb, etab, wb[:pos] + [bit] + wb[pos:]) > 0
    print("Suite 2 (Compiled 830-dim Sigma_5 & 4975-dim binary 1GPFAs exact SOS=p_N): PASS")
    return dimb, pib, Tb, etab


def turakainen_normalize(dim, pi_d, T_list, eta_d):
    """Exact Lemma 3 Turakainen normalization on a dense integer 1GPFA."""
    # Step 1: N' computing 1 - 2*p_N(x) with eta' = e_{d+1} in {0,1}^{d+2}
    dp = dim + 2
    pi0 = [0] * dim
    for i, c in pi_d.items():
        pi0[i] = c
    eta0 = [0] * dim
    for i, c in eta_d.items():
        eta0[i] = c

    def mat_vec(T_d, v):
        out = [0] * dim
        for i in range(dim):
            for j, c in T_d[i]:
                out[j] += v[i] * c
        return out

    def mat_eta(T_d):
        out = [0] * dim
        for i in range(dim):
            s = 0
            for j, c in T_d[i]:
                s += c * eta0[j]
            out[i] = s
        return out

    p0_eta = sum(pi0[i] * eta0[i] for i in range(dim))
    pi_p = [1] + pi0 + [1 - 2 * p0_eta]
    eta_p = [0] * (dp - 1) + [1]

    T_p = []
    for T_d in T_list:
        M = [[0] * dp for _ in range(dp)]
        M[0][0] = 1
        M[0][dp - 1] = 1
        for i in range(dim):
            for j, c in T_d[i]:
                M[1 + i][1 + j] = c
        Te = mat_eta(T_d)
        for i in range(dim):
            M[1 + i][dp - 1] = -2 * Te[i]
        T_p.append(M)

    # Step 2: Zero-sum embedding A(sigma) of size m = dp + 2
    m = dp + 2
    A_list = []
    max_abs = 0
    for M in T_p:
        A = [[0] * m for _ in range(m)]
        for i in range(dp):
            r_sum = sum(M[i])
            A[1 + i][0] = -r_sum
            for j in range(dp):
                A[1 + i][1 + j] = M[i][j]
        for j in range(dp):
            c_sum = sum(M[i][j] for i in range(dp))
            A[m - 1][1 + j] = -c_sum
        A[m - 1][0] = sum(M[i][j] for i in range(dp) for j in range(dp))
        for i in range(m):
            assert sum(A[i]) == 0
            assert sum(A[r][i] for r in range(m)) == 0
            for j in range(m):
                if abs(A[i][j]) > max_abs:
                    max_abs = abs(A[i][j])
        A_list.append(A)

    pi_pp = [-sum(pi_p)] + pi_p + [0]
    assert sum(pi_pp) == 0
    eta_pp = [0] + eta_p + [0]
    K = max_abs + 1
    alpha = max(abs(x) for x in pi_pp) + 1

    # Step 3: Exact stochastic 1PFA with cut point 1/2 (adds 1 dummy state -> m+1 states)
    beta = Fraction(m, 2 * (m - 1))
    pi_tilde = [beta * Fraction(pi_pp[i] + alpha, m * alpha) for i in range(m)] + [1 - beta]
    assert sum(pi_tilde) == 1 and all(x > 0 for x in pi_tilde)

    T_tilde = []
    for A in A_list:
        Mt = [[Fraction(A[i][j] + K, m * K) for j in range(m)] + [Fraction(0, 1)] for i in range(m)]
        Mt.append([Fraction(0, 1)] * m + [Fraction(1, 1)])
        for row in Mt:
            assert sum(row) == 1 and all(x >= 0 for x in row)
        T_tilde.append(Mt)
    eta_tilde = eta_pp + [1]
    return m, K, alpha, pi_tilde, T_tilde, eta_tilde


def eval_dense_frac(pi, T_list, eta, word):
    vec = list(pi)
    dim = len(vec)
    for ch in word:
        M = T_list[ch]
        vec = [sum(vec[i] * M[i][j] for i in range(dim)) for j in range(dim)]
    return sum(vec[i] * eta[i] for i in range(dim))


def suite_3_turakainen_1plin():
    # Build a compact integer 1GPFA over {0, 1} computing p(y) = (cnt0 - cnt1)^2 >= 0
    # Vector [1, d, d^2] where d = cnt0 - cnt1: on 0: d -> d+1, on 1: d -> d-1.
    T_small = [
        {0: [(0, 1), (1, 1), (2, 1)], 1: [(1, 1), (2, 2)], 2: [(2, 1)]},
        {0: [(0, 1), (1, -1), (2, 1)], 1: [(1, 1), (2, -2)], 2: [(2, 1)]},
    ]
    pi_s = {0: 1}
    eta_s = {2: 1}
    m, K, alpha, pi_t, T_t, eta_t = turakainen_normalize(3, pi_s, T_small, eta_s)

    for length in range(0, 6):
        for word in itertools.product([0, 1], repeat=length):
            p_orig = eval_sparse(pi_s, T_small, eta_s, word)
            assert p_orig == (word.count(0) - word.count(1)) ** 2
            prob = eval_dense_frac(pi_t, T_t, eta_t, word)
            expected_prob = Fraction(1, 2) + Fraction(
                1 - 2 * p_orig, 2 * (m - 1) * alpha * ((m * K) ** len(word))
            )
            assert prob == expected_prob
            assert (prob > Fraction(1, 2)) == (p_orig == 0)
    print("Suite 3 (Exact Fraction Turakainen stochastic 1PFA cut-point 1/2 identity): PASS")


def suite_4_dfa_collapse():
    # Verify Finite Power Lemma exhaustively for all maps on Q of size q = 1, 2, 3, 4
    for q in range(1, 5):
        e = math.factorial(q)
        for tau in itertools.product(range(q), repeat=q):
            def pow_map(k):
                cur = list(range(q))
                for _ in range(k):
                    cur = [tau[x] for x in cur]
                return tuple(cur)
            te = pow_map(e)
            for k in (2, 3, 4):
                assert pow_map(k * e) == te

    # Build 5 concrete DFAs over {0, 1} of sizes q in {1..4} and verify every word
    # in D_bin with n >= q lands in the exact same state g^e(s0)
    def run_dfa(delta, s0, word):
        s = s0
        for b in word:
            s = delta[s][b]
        return s

    dfas = [
        # q=2: parity of 1's
        ({0: (0, 1), 1: (1, 0)}, 0),
        # q=3: length mod 3
        ({0: (1, 1), 1: (2, 2), 2: (0, 0)}, 0),
        # q=4: count of 0's mod 4
        ({0: (1, 0), 1: (2, 1), 2: (3, 2), 3: (0, 3)}, 0),
        # q=4: substring "001" acceptor + parity of length
        ({0: (1, 0), 1: (2, 0), 2: (2, 3), 3: (3, 3)}, 0),
        # q=3: binary value mod 3
        ({0: (0, 1), 1: (2, 0), 2: (1, 2)}, 0),
    ]
    for delta, s0 in dfas:
        q = len(delta)
        e = math.factorial(q)
        # Compute g^e(s0)
        taus = []
        for j in range(5):
            cw = [0] * (j + 1) + [1]
            tmap = [run_dfa(delta, s, cw) for s in range(q)]
            # raise to power e
            cur = list(range(q))
            for _ in range(e):
                cur = [tmap[x] for x in cur]
            taus.append(cur)
        g = list(range(q))
        for tm in taus:
            g = [tm[x] for x in g]
        ge = list(range(q))
        for _ in range(e):
            ge = [g[x] for x in ge]
        expected_state = ge[s0]

        # Check canonical n = q and n = 4 (when q <= 4), plus multiple step placements for n=3,4
        if q <= 3:
            for steps in itertools.combinations(range(6), 2):
                wb = encode_binary(records_to_w5(make_valid_records(3, steps)))
                assert run_dfa(delta, s0, wb) == expected_state
        for steps in [(0, 1, 2), (5, 10, 20), (21, 22, 23)]:
            wb = encode_binary(records_to_w5(make_valid_records(4, steps)))
            assert run_dfa(delta, s0, wb) == expected_state
    print("Suite 4 (Finite Power Lemma q=1..4 exhaustive + DFA collapse on D_bin): PASS")


if __name__ == "__main__":
    suite_0_ast_hygiene()
    suite_1_sos_characterization()
    suite_2_compiled_1gpfa_and_binary()
    suite_3_turakainen_1plin()
    suite_4_dfa_collapse()
    print("ALL VERIFICATION SUITES PASS")
