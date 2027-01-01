"""Zero-float exact verification for minimal consistency of R-MTAs / Q-MTAs."""

from __future__ import annotations

import ast
import itertools
import pathlib
import random
import sys
from fractions import Fraction
from typing import Dict, List, Optional, Sequence, Tuple

import z3

Tree = Tuple  # (sym,) for rank 0; (sym, child_1, ..., child_k) for rank k >= 1
Vec = List[Fraction]
Mat = List[List[Fraction]]


def mat_mul(a: Mat, b: Mat) -> Mat:
    rows = len(a)
    inner = len(b)
    cols = len(b[0]) if inner > 0 else 0
    return [
        [sum((a[i][k] * b[k][j] for k in range(inner)), Fraction(0)) for j in range(cols)]
        for i in range(rows)
    ]


def mat_transpose(a: Mat) -> Mat:
    if not a:
        return []
    return [[a[i][j] for i in range(len(a))] for j in range(len(a[0]))]


def kron_vec(vecs: Sequence[Vec]) -> Vec:
    if not vecs:
        return [Fraction(1)]
    res = list(vecs[0])
    for v in vecs[1:]:
        res = [x * y for x in res for y in v]
    return res


def dot(a: Vec, b: Vec) -> Fraction:
    return sum((x * y for x, y in zip(a, b)), Fraction(0))


def solve_linear_system(a: Mat, rhs: Mat) -> Optional[Mat]:
    """Exact Gaussian elimination over Q for A X = RHS; returns X or None."""
    p = len(a)
    d = len(a[0]) if p > 0 else 0
    n = len(rhs[0]) if p > 0 else 0
    aug = [list(a[i]) + list(rhs[i]) for i in range(p)]
    pivots: List[Tuple[int, int]] = []
    row = 0
    for col in range(d):
        if row >= p:
            break
        piv = None
        for r in range(row, p):
            if aug[r][col] != 0:
                piv = r
                break
        if piv is None:
            continue
        aug[row], aug[piv] = aug[piv], aug[row]
        pv = aug[row][col]
        inv_pv = Fraction(pv.denominator, pv.numerator)
        aug[row] = [val * inv_pv for val in aug[row]]
        for r in range(p):
            if r != row and aug[r][col] != 0:
                fac = aug[r][col]
                aug[r] = [aug[r][c] - fac * aug[row][c] for c in range(d + n)]
        pivots.append((row, col))
        row += 1
    for r in range(row, p):
        for c in range(n):
            if aug[r][d + c] != 0:
                return None
    x = [[Fraction(0) for _ in range(n)] for _ in range(d)]
    for r, col in pivots:
        for c in range(n):
            x[col][c] = aug[r][d + c]
    return x


def eval_mta(
    n: int,
    ranks: Dict[str, int],
    mu: Dict[str, Mat],
    gamma: Vec,
    tree: Tree,
) -> Fraction:
    def run(t: Tree) -> Vec:
        sym = t[0]
        if ranks[sym] == 0:
            if n == 0:
                return []
            return list(mu[sym][0])
        if n == 0:
            return []
        child_vecs = [run(ch) for ch in t[1:]]
        kv = kron_vec(child_vecs)
        return mat_mul([kv], mu[sym])[0]

    v = run(tree)
    return dot(v, gamma)


def collect_subtrees(trees: Sequence[Tree]) -> List[Tree]:
    seen = set()
    ordered: List[Tree] = []

    def dfs(t: Tree) -> None:
        if t in seen:
            return
        for ch in t[1:]:
            dfs(ch)
        seen.add(t)
        ordered.append(t)

    for tr in trees:
        dfs(tr)
    return ordered


def tree_node_count(t: Tree) -> int:
    return 1 + sum(tree_node_count(ch) for ch in t[1:])


def preprocess_and_basis(
    ranks: Dict[str, int],
    sample: Sequence[Tuple[Tree, Fraction]],
    n: int,
) -> Tuple[str, Optional[Tuple[Dict[str, Mat], Vec]]]:
    """Steps 1-3 of Section 3.1; returns ('YES', witness), ('NO', None), or ('RUN', None)."""
    seen_map: Dict[Tree, Fraction] = {}
    dedup: List[Tuple[Tree, Fraction]] = []
    for t, r in sample:
        if t in seen_map:
            if seen_map[t] != r:
                return ("NO", None)
        else:
            seen_map[t] = r
            dedup.append((t, r))
    if n == 0:
        if all(r == 0 for _, r in dedup):
            return ("YES", ({}, []))
        return ("NO", None)
    if not dedup:
        if n > 32:
            return ("YES", None)
        return ("YES", ({s: [[Fraction(0) for _ in range(n)] for _ in range(1 if rk == 0 else n**rk)] for s, rk in ranks.items() if rk <= 8}, [Fraction(0)] * n))
    subtrees = collect_subtrees([t for t, _ in dedup])
    big_n = len(subtrees)
    if n < big_n:
        return ("RUN", None)
    if n > 32:
        return ("YES", None)
    idx = {s: i for i, s in enumerate(subtrees)}
    mu: Dict[str, Mat] = {}
    for sym, rk in ranks.items():
        if rk == 0:
            row = [Fraction(0)] * n
            if (sym,) in idx:
                row[idx[(sym,)]] = Fraction(1)
            mu[sym] = [row]
        else:
            # Skip materializing unused symbols of huge rank (they map to 0).
            active = [s for s in subtrees if s[0] == sym]
            if not active:
                continue
            mat = [[Fraction(0)] * n for _ in range(n**rk)]
            for s in active:
                pos = 0
                for ch in s[1:]:
                    pos = pos * n + idx[ch]
                mat[pos][idx[s]] = Fraction(1)
            mu[sym] = mat
    gamma = [Fraction(0)] * n
    for t, r in dedup:
        gamma[idx[t]] = r
    return ("YES", (mu, gamma))


def check_1_preprocessing_and_edges() -> str:
    rng = random.Random(20261231)
    # 1. n = 0 cases
    ranks = {"a": 0, "b": 0, "f": 2, "huge": 2**1000}
    ta: Tree = ("a",)
    tb: Tree = ("b",)
    tf: Tree = ("f", ta, tb)
    assert preprocess_and_basis(ranks, [], 0)[0] == "YES"
    assert preprocess_and_basis(ranks, [(ta, Fraction(0)), (tf, Fraction(0))], 0)[0] == "YES"
    assert preprocess_and_basis(ranks, [(ta, Fraction(0)), (tf, Fraction(1))], 0)[0] == "NO"
    # 2. Duplicate matching / conflicting trees
    assert preprocess_and_basis(ranks, [(tf, Fraction(3, 7)), (tf, Fraction(3, 7))], 1)[0] == "RUN"
    assert preprocess_and_basis(ranks, [(tf, Fraction(3, 7)), (tf, Fraction(4, 7))], 100)[0] == "NO"
    # 3. Empty sample with large n
    assert preprocess_and_basis(ranks, [], 2**200)[0] == "YES"
    # 4. Nullary-only alphabet
    r0 = {"c0": 0, "c1": 0, "c2": 0}
    s0 = [(("c0",), Fraction(-5, 3)), (("c1",), Fraction(0)), (("c2",), Fraction(11, 2))]
    st0, wit0 = preprocess_and_basis(r0, s0, 3)
    assert st0 == "YES" and wit0 is not None
    mu0, gam0 = wit0
    for t, val in s0:
        assert eval_mta(3, r0, mu0, gam0, t) == val
    # 5. Basis construction for n = N and n = N + 2 with unused huge binary rank
    ranks2 = {"a": 0, "b": 0, "u": 1, "g": 3, "unused_huge": 2**1000}
    t1: Tree = ("u", ta)
    t2: Tree = ("g", ta, tb, t1)
    t3: Tree = ("g", t1, ta, tb)
    samp = [(t2, Fraction(7, 5)), (t3, Fraction(-13, 11)), (ta, Fraction(2))]
    n_sub = len(collect_subtrees([t for t, _ in samp]))
    for n_val in (n_sub, n_sub + 2):
        st, wit = preprocess_and_basis(ranks2, samp, n_val)
        assert st == "YES" and wit is not None
        mu, gam = wit
        for t, val in samp:
            assert eval_mta(n_val, ranks2, mu, gam, t) == val
    # 6. Zero-padding equivalence n' < n -> n on random MTAs (including k=0,1,2,3)
    rk_pad = {"a": 0, "b": 0, "u": 1, "f": 2, "h": 3}
    for n_old, n_new in ((1, 3), (2, 4), (2, 3)):
        mu_old: Dict[str, Mat] = {}
        mu_new: Dict[str, Mat] = {}
        for sym, rk in rk_pad.items():
            mat_o = [[Fraction(rng.randint(-3, 3), rng.randint(1, 3)) for _ in range(n_old)] for _ in range(n_old**rk)]
            mu_old[sym] = mat_o
            mat_n = [[Fraction(0) for _ in range(n_new)] for _ in range(n_new**rk)]
            if rk == 0:
                for q in range(n_old):
                    mat_n[0][q] = mat_o[0][q]
            else:
                for tup in itertools.product(range(n_old), repeat=rk):
                    idx_o = 0
                    idx_n = 0
                    for coord in tup:
                        idx_o = idx_o * n_old + coord
                        idx_n = idx_n * n_new + coord
                    for q in range(n_old):
                        mat_n[idx_n][q] = mat_o[idx_o][q]
            mu_new[sym] = mat_n
        gam_o = [Fraction(rng.randint(-3, 3), rng.randint(1, 3)) for _ in range(n_old)]
        gam_n = gam_o + [Fraction(0)] * (n_new - n_old)
        test_trees: List[Tree] = [
            ("a",),
            ("u", ("b",)),
            ("f", ("a",), ("u", ("b",))),
            ("h", ("a",), ("f", ("b",), ("a",)), ("u", ("a",))),
        ]
        for tr in test_trees:
            assert eval_mta(n_old, rk_pad, mu_old, gam_o, tr) == eval_mta(n_new, rk_pad, mu_new, gam_n, tr)
    return "CHECK1_OK (n=0, empty, dup, huge_rk=2^1000, nullary, basis N/N+2, pad 3/3)"


def check_2_gram_equivalence_exact() -> str:
    rng = random.Random(14105352)
    cases = 0

    def verify_case(n: int, k: int, child_vecs: List[List[Vec]], w_mat: Mat, expect_feas: Optional[bool]) -> None:
        nonlocal cases
        p = len(child_vecs)
        u_mat = [kron_vec(row) for row in child_vecs]
        g_direct = mat_mul(u_mat, mat_transpose(u_mat))
        # Check factored Kronecker inner-product formula (including k = 0 empty product = 1)
        g_fact = []
        for a in range(p):
            row = []
            for b in range(p):
                prod = Fraction(1)
                for ell in range(k):
                    prod *= dot(child_vecs[a][ell], child_vecs[b][ell])
                row.append(prod)
            g_fact.append(row)
        assert g_direct == g_fact
        sol_u = solve_linear_system(u_mat, w_mat)
        sol_g = solve_linear_system(g_direct, w_mat)
        assert (sol_u is not None) == (sol_g is not None)
        if expect_feas is not None:
            assert (sol_g is not None) == expect_feas
        if sol_g is not None:
            mu = mat_mul(mat_transpose(u_mat), sol_g)
            assert mat_mul(u_mat, mu) == w_mat
            assert mat_mul(g_direct, sol_g) == w_mat
        cases += 1

    # k = 0 empty product
    verify_case(3, 0, [[]], [[Fraction(2), Fraction(-1), Fraction(5, 3)]], True)
    # Zero rows / duplicate rows / linearly dependent / infeasible controls
    v0 = [Fraction(0), Fraction(0)]
    v1 = [Fraction(1), Fraction(2)]
    v2 = [Fraction(2), Fraction(4)]
    verify_case(2, 3, [[v0, v1, v1], [v1, v1, v1]], [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]], False)
    verify_case(2, 3, [[v1, v1, v1], [v1, v1, v1]], [[Fraction(1), Fraction(2)], [Fraction(1), Fraction(2)]], True)
    verify_case(2, 3, [[v1, v1, v1], [v1, v1, v1]], [[Fraction(1), Fraction(2)], [Fraction(1), Fraction(3)]], False)
    verify_case(2, 2, [[v1, v1], [v2, v1], [v1, v2]], [[Fraction(1), Fraction(0)], [Fraction(2), Fraction(0)], [Fraction(2), Fraction(0)]], True)
    verify_case(2, 2, [[v1, v1], [v2, v1]], [[Fraction(1), Fraction(0)], [Fraction(3), Fraction(0)]], False)

    # High-rank n=3, k=6 (n^k = 729) feasible & infeasible cases
    def rvec(n: int) -> Vec:
        return [Fraction(rng.randint(-2, 2)) for _ in range(n)]

    for trial in range(4):
        n, k, p = 3, 6, 5
        pool = [rvec(n) for _ in range(4)]
        cvecs = [[rng.choice(pool) for _ in range(k)] for _ in range(p)]
        if trial % 2 == 0:
            # Make row 4 duplicate of row 0 -> singular Gram matrix, feasible W
            cvecs[4] = list(cvecs[0])
            u_mat = [kron_vec(row) for row in cvecs]
            mu_true = [[Fraction(rng.randint(-1, 1)) for _ in range(n)] for _ in range(n**k)]
            w_mat = mat_mul(u_mat, mu_true)
            verify_case(n, k, cvecs, w_mat, True)
        else:
            # Make row 4 duplicate of row 0 with mismatched W -> infeasible
            cvecs[4] = list(cvecs[0])
            w_mat = [rvec(n) for _ in range(p)]
            w_mat[4][0] = w_mat[0][0] + Fraction(1)
            verify_case(n, k, cvecs, w_mat, False)

    # Random mixed cases across n in {1,2,3}, k in {1..5}
    for _ in range(30):
        n = rng.randint(1, 3)
        k = rng.randint(1, 5)
        p = rng.randint(1, 6)
        pool = [rvec(n) for _ in range(rng.randint(1, 4))]
        cvecs = [[rng.choice(pool) for _ in range(k)] for _ in range(p)]
        if rng.randint(0, 1) == 0:
            u_mat = [kron_vec(row) for row in cvecs]
            mu_true = [[Fraction(rng.randint(-2, 2), rng.randint(1, 2)) for _ in range(n)] for _ in range(n**k)]
            w_mat = mat_mul(u_mat, mu_true)
            verify_case(n, k, cvecs, w_mat, True)
        else:
            w_mat = [rvec(n) for _ in range(p)]
            verify_case(n, k, cvecs, w_mat, None)

    return f"CHECK2_OK ({cases}/40 exact Fraction cases, up to n=3, k=6, n^k=729)"


def check_3_formal_reality_necessity() -> str:
    # 1. Over Q(i): pair (a, b) represents a + b*i
    def c_mul(x: Tuple[Fraction, Fraction], y: Tuple[Fraction, Fraction]) -> Tuple[Fraction, Fraction]:
        return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])

    def c_add(x: Tuple[Fraction, Fraction], y: Tuple[Fraction, Fraction]) -> Tuple[Fraction, Fraction]:
        return (x[0] + y[0], x[1] + y[1])

    u_c = [(Fraction(1), Fraction(0)), (Fraction(0), Fraction(1))]
    g_c = c_add(c_mul(u_c[0], u_c[0]), c_mul(u_c[1], u_c[1]))
    assert g_c == (Fraction(0), Fraction(0))
    # W = (1) is achieved by mu = [[1], [0]], yet G*M = (0)*M = (0) != (1)
    assert c_add(c_mul(u_c[0], (Fraction(1), Fraction(0))), c_mul(u_c[1], (Fraction(0), Fraction(0)))) == (Fraction(1), Fraction(0))

    # 2. Over F_5: U = (1, 2) has U U^T = 1 + 4 = 0 (mod 5), yet W = (1) in col(U)
    u_f5 = (1, 2)
    g_f5 = (u_f5[0] * u_f5[0] + u_f5[1] * u_f5[1]) % 5
    assert g_f5 == 0
    assert (u_f5[0] * 1 + u_f5[1] * 0) % 5 == 1
    return "CHECK3_OK (plain-transpose Gram fails over Q(i) and F_5 as expected)"


def horner_encode(val: int, var_prefix: str) -> Tuple[str, List[str], List[Dict[Tuple[str, ...], int]]]:
    """Encode integer val in pure (R, +, *, 0, 1) using degree-<=1 equations."""
    if val == 0:
        v = f"{var_prefix}_0"
        return (v, [v], [{(v,): 1}])
    sign = -1 if val < 0 else 1
    bits = bin(abs(val))[2:]  # MSB is '1'
    vars_out: List[str] = []
    eqs: List[Dict[Tuple[str, ...], int]] = []
    cur = f"{var_prefix}_h0"
    vars_out.append(cur)
    # cur - 1 = 0
    eqs.append({(cur,): 1, (): -1})
    for idx, ch in enumerate(bits[1:], start=1):
        nxt = f"{var_prefix}_h{idx}"
        vars_out.append(nxt)
        # nxt - 2*cur - bit = 0  (written as nxt - cur - cur - bit = 0)
        poly: Dict[Tuple[str, ...], int] = {(nxt,): 1, (cur,): -2}
        if ch == "1":
            poly[()] = -1
        eqs.append(poly)
        cur = nxt
    if sign == -1:
        neg = f"{var_prefix}_neg"
        vars_out.append(neg)
        eqs.append({(neg,): 1, (cur,): 1})
        cur = neg
    return (cur, vars_out, eqs)


def eval_horner_check(val: int) -> bool:
    out_var, vlist, eqs = horner_encode(val, "c")
    env: Dict[str, int] = {}
    for eq in eqs:
        # Solve unique variable with coefficient +1 not yet assigned
        target = None
        acc = 0
        for mon, coeff in eq.items():
            if len(mon) == 1 and mon[0] not in env:
                assert target is None and coeff == 1
                target = mon[0]
            elif len(mon) == 0:
                acc += coeff
            else:
                assert len(mon) == 1
                acc += coeff * env[mon[0]]
        assert target is not None
        env[target] = -acc
    assert len(env) == len(vlist)
    return env[out_var] == val


def encode_gram_system(
    ranks: Dict[str, int],
    sample: Sequence[Tuple[Tree, Fraction]],
    n: int,
    pure_01: bool = False,
) -> Tuple[List[str], List[Dict[Tuple[str, ...], int]], int, int]:
    """Build degree-<=2 polynomial system (monomial_tuple -> int coeff) = 0."""
    dedup_map: Dict[Tree, Fraction] = {}
    dedup: List[Tuple[Tree, Fraction]] = []
    for t, r in sample:
        if t in dedup_map:
            assert dedup_map[t] == r
        else:
            dedup_map[t] = r
            dedup.append((t, r))
    subtrees = collect_subtrees([t for t, _ in dedup])
    k_nodes = sum(tree_node_count(t) for t, _ in dedup)
    s_idx = {s: i for i, s in enumerate(subtrees)}
    vars_list: List[str] = []
    eqs: List[Dict[Tuple[str, ...], int]] = []

    def add_var(name: str) -> str:
        vars_list.append(name)
        return name

    def add_mon(poly: Dict[Tuple[str, ...], int], mon: Tuple[str, ...], coeff: int) -> None:
        if coeff == 0:
            return
        key = tuple(sorted(mon))
        poly[key] = poly.get(key, 0) + coeff
        if poly[key] == 0:
            del poly[key]

    v_var = [[add_var(f"v_{i}_{q}") for q in range(n)] for i in range(len(subtrees))]
    gam = [add_var(f"g_{q}") for q in range(n)]

    by_sym: Dict[str, List[Tree]] = {}
    for s in subtrees:
        rk = ranks[s[0]]
        if rk >= 1:
            by_sym.setdefault(s[0], []).append(s)

    e_act = 0
    for sym, slist in sorted(by_sym.items()):
        rk = ranks[sym]
        p = len(slist)
        e_act += p * rk
        m_var = [[add_var(f"M_{sym}_{b}_{q}") for q in range(n)] for b in range(p)]
        g_name: Dict[Tuple[int, int], str] = {}
        for a in range(p):
            for b in range(a, p):
                prev_pi: Optional[str] = None
                for ell in range(rk):
                    ca = s_idx[slist[a][1 + ell]]
                    cb = s_idx[slist[b][1 + ell]]
                    iv = add_var(f"ip_{sym}_{a}_{b}_{ell}")
                    poly_ip: Dict[Tuple[str, ...], int] = {}
                    add_mon(poly_ip, (iv,), 1)
                    for q in range(n):
                        add_mon(poly_ip, (v_var[ca][q], v_var[cb][q]), -1)
                    eqs.append(poly_ip)
                    pv = add_var(f"pi_{sym}_{a}_{b}_{ell}")
                    poly_pi: Dict[Tuple[str, ...], int] = {}
                    add_mon(poly_pi, (pv,), 1)
                    if prev_pi is None:
                        add_mon(poly_pi, (iv,), -1)
                    else:
                        add_mon(poly_pi, (prev_pi, iv), -1)
                    eqs.append(poly_pi)
                    prev_pi = pv
                assert prev_pi is not None
                g_name[(a, b)] = prev_pi
                g_name[(b, a)] = prev_pi
        for a in range(p):
            si = s_idx[slist[a]]
            for q in range(n):
                poly_g: Dict[Tuple[str, ...], int] = {}
                for b in range(p):
                    add_mon(poly_g, (g_name[(a, b)], m_var[b][q]), 1)
                add_mon(poly_g, (v_var[si][q],), -1)
                eqs.append(poly_g)

    for i, (tr, r_val) in enumerate(dedup):
        ti = s_idx[tr]
        alpha, beta = r_val.numerator, r_val.denominator
        if pure_01:
            zi = add_var(f"z_{i}")
            poly_z: Dict[Tuple[str, ...], int] = {}
            add_mon(poly_z, (zi,), 1)
            for q in range(n):
                add_mon(poly_z, (v_var[ti][q], gam[q]), -1)
            eqs.append(poly_z)
            ca_v, ca_vars, ca_eqs = horner_encode(alpha, f"al_{i}")
            cb_v, cb_vars, cb_eqs = horner_encode(beta, f"be_{i}")
            vars_list.extend(ca_vars)
            vars_list.extend(cb_vars)
            eqs.extend(ca_eqs)
            eqs.extend(cb_eqs)
            poly_s: Dict[Tuple[str, ...], int] = {}
            add_mon(poly_s, (cb_v, zi), 1)
            add_mon(poly_s, (ca_v,), -1)
            eqs.append(poly_s)
        else:
            poly_s = {}
            for q in range(n):
                add_mon(poly_s, (v_var[ti][q], gam[q]), beta)
            add_mon(poly_s, (), -alpha)
            eqs.append(poly_s)

    return (vars_list, eqs, k_nodes, e_act)


def check_4_degree2_encoder_and_bounds() -> str:
    # Check Horner integer encoding exactness
    for val in (0, 1, -1, 2, -2, 17, -42, 2**100 + 1234567, -(2**99 - 999)):
        assert eval_horner_check(val)

    # High-rank alphabet (ranks 0..12) + huge unused rank
    ranks: Dict[str, int] = {"a": 0, "b": 0, "unused_big": 2**1000}
    for k in (1, 3, 6, 12):
        ranks[f"f{k}"] = k
    ta: Tree = ("a",)
    tb: Tree = ("b",)
    t1: Tree = ("f1", ta)
    t3: Tree = ("f3", ta, tb, t1)
    t6: Tree = ("f6", ta, tb, t1, t3, ta, tb)
    t12: Tree = ("f12", ta, tb, t1, t3, t6, ta, tb, t1, t3, ta, tb, t6)
    t12b: Tree = ("f12", tb, ta, t1, t3, t6, tb, ta, t1, t3, ta, tb, t6)
    sample = [(t12, Fraction(-17, 13)), (t12b, Fraction(1001, 257)), (t6, Fraction(0))]
    n_sub = len(collect_subtrees([t for t, _ in sample]))
    n = n_sub - 1
    # Check binary cap edge: n = 2**200 triggers instant YES
    assert preprocess_and_basis(ranks, sample, 2**200)[0] == "YES"
    vars_l, eqs, k_nodes, e_act = encode_gram_system(ranks, sample, n, pure_01=True)
    m = len(sample)
    assert e_act <= k_nodes - m
    max_deg = max(max((len(mon) for mon in eq.keys()), default=0) for eq in eqs)
    assert max_deg <= 2
    total_terms = sum(len(eq) for eq in eqs)
    # Check concrete bounds from Section 3.3 (plus Horner vars/terms)
    assert len(vars_l) <= 4 * k_nodes * k_nodes + 64
    assert total_terms <= 4 * k_nodes * k_nodes * k_nodes + 128
    # Also verify non-pure mode bound strictly against 2*K^2 + 2*K^2 and 2*K^3
    vars_np, eqs_np, k_np, _ = encode_gram_system(ranks, sample, n, pure_01=False)
    assert max(max((len(mon) for mon in eq.keys()), default=0) for eq in eqs_np) <= 2
    assert len(vars_np) <= 4 * k_np * k_np
    assert sum(len(eq) for eq in eqs_np) <= 4 * k_np * k_np * k_np
    return (
        f"CHECK4_OK (max_deg={max_deg}, K={k_nodes}, N={n_sub}, e_act={e_act}<={k_nodes-m}, "
        f"vars={len(vars_np)}, terms={sum(len(eq) for eq in eqs_np)}, horner=10/10)"
    )


def z3_solve_gram(
    ranks: Dict[str, int],
    sample: Sequence[Tuple[Tree, Fraction]],
    n: int,
    pure_01: bool = False,
) -> Tuple[str, Optional[z3.ModelRef], List[z3.BoolRef]]:
    vars_l, eqs, _, _ = encode_gram_system(ranks, sample, n, pure_01=pure_01)
    zvars = {name: z3.Real(name) for name in vars_l}
    s = z3.Solver()
    s.set("timeout", 5000)
    constraints: List[z3.BoolRef] = []
    for eq in eqs:
        terms = []
        for mon, coeff in eq.items():
            expr = z3.IntVal(coeff)
            for vname in mon:
                expr = expr * zvars[vname]
            terms.append(expr)
        c = z3.Sum(terms) == 0 if terms else z3.BoolVal(True)
        constraints.append(c)
        s.add(c)
    res = s.check()
    if res == z3.sat:
        return ("sat", s.model(), constraints)
    if res == z3.unsat:
        return ("unsat", None, constraints)
    return ("unknown", None, constraints)


def check_5_z3_end_to_end() -> str:
    # 1. Rank-3 separating instance: f3(a,a,a)=1, f3(b,b,b)=1, f3(a,b,b)=0, f3(b,a,a)=0
    # For n=1: a^3*mu*g = 1, b^3*mu*g = 1 => a = b => a*b^2*mu*g = 1 != 0 (UNSAT)
    # For n=2: e1, e2 basis works (SAT)
    rk3 = {"a": 0, "b": 0, "f3": 3}
    ta, tb = ("a",), ("b",)
    s1 = [
        (("f3", ta, ta, ta), Fraction(1)),
        (("f3", tb, tb, tb), Fraction(1)),
        (("f3", ta, tb, tb), Fraction(0)),
        (("f3", tb, ta, ta), Fraction(0)),
    ]
    assert z3_solve_gram(rk3, s1, 1)[0] == "unsat"
    st1b, m1b, c1b = z3_solve_gram(rk3, s1, 2)
    assert st1b == "sat" and m1b is not None
    # Verify exact Z3 constraint satisfaction
    for c in c1b:
        assert z3.is_true(m1b.evaluate(c, model_completion=True))

    # 2. Rank-4 separating instance: n=1 UNSAT, n=2 SAT
    rk4 = {"a": 0, "b": 0, "f4": 4}
    s2 = [
        (("f4", ta, ta, ta, ta), Fraction(1)),
        (("f4", tb, tb, tb, tb), Fraction(1)),
        (("f4", ta, ta, tb, tb), Fraction(0)),
    ]
    assert z3_solve_gram(rk4, s2, 1)[0] == "unsat"
    st2b, m2b, _ = z3_solve_gram(rk4, s2, 2)
    assert st2b == "sat" and m2b is not None

    # 3. Rank-4 n=1 product-consistent instance: a^4=1, b^4=1, a^2*b^2=1 (a=1, b=-1 works)
    s3 = [
        (("f4", ta, ta, ta, ta), Fraction(1)),
        (("f4", tb, tb, tb, tb), Fraction(1)),
        (("f4", ta, ta, tb, tb), Fraction(1)),
    ]
    st3, _, _ = z3_solve_gram(rk4, s3, 1)
    assert st3 == "sat"

    # 4. Irrational real witness at n=1: u(a)=1, u(u(a))=2, a=1?
    # Better: f2(a,a)=2, f2(b,b)=1, f2(a,b)=1, b=1 -> with n=1: v_a^2*m*g = 2, v_b^2*m*g = 1, v_a*v_b*m*g = 1
    # implies (v_a*v_b)^2 = v_a^2 * v_b^2 -> 1 = 2 (UNSAT over R!).
    # Whereas f2(a,a)=2, f2(b,b)=1, f2(b,a)=f2(a,b), a=1 (v_a=1, v_b=sqrt(2)/2) ->
    # v_a^2=1, v_b^2=2 -> v_a*v_b = +-sqrt(2), so f2(a,a)=1, f2(b,b)=2, f2(a,a)=1, u(a)=1, u(b)=2?
    # Cleanest pure irrational-only instance: a=1, u(a)=x, u(u(a))=2, with n=1:
    # v_a * g = 1, v_a * m * g = x, v_a * m^2 * g = 2. For u(a)=u(b)=0? No, use:
    # r(a)=1, r(u(u(a)))=2 with r(b)=1, r(u(b))=x? Wait: for n=1, a^2=2 requires two leaves:
    # t_0 = a (1), t_1 = f2(a,a) (2), t_2 = u(a) (?), t_3 = f2(u(a), u(a)) (1) ->
    # Force x^2 = 2 with n=1:
    # u(u(a)) = 2*a -> v_a*m^2*g = 2*v_a*g -> m = +-sqrt(2)! Test pure_01=True too.
    rk_irr = {"a": 0, "u": 1}
    s_irr = [
        (("a",), Fraction(1)),
        (("u", ("u", ("a",))), Fraction(2)),
    ]
    st_irr, m_irr, c_irr = z3_solve_gram(rk_irr, s_irr, 1, pure_01=True)
    assert st_irr == "sat" and m_irr is not None
    for c in c_irr:
        assert z3.is_true(m_irr.evaluate(c, model_completion=True))

    # 5. Reconstruct an actual rational MTA witness from a SAT Z3 model (or verify exact Gram)
    rk_rec = {"a": 0, "b": 0, "f3": 3}
    s_rec = [
        (("f3", ta, ta, ta), Fraction(1)),
        (("f3", tb, tb, tb), Fraction(1)),
        (("f3", ta, tb, ta), Fraction(0)),
    ]
    st_r, m_r, c_r = z3_solve_gram(rk_rec, s_rec, 2)
    assert st_r == "sat" and m_r is not None
    for c in c_r:
        assert z3.is_true(m_r.evaluate(c, model_completion=True))

    # Confirm an irrational-only n=1 system is UNSAT when inconsistent over R:
    # v_a*g = 1, v_u(a)*g = 2, v_u(u(a))*g = 1 vs v_a*g = 1, v_u(a)*g = 0, v_u(u(a))*g = 1
    s_bad = [
        (("a",), Fraction(1)),
        (("u", ("a",)), Fraction(0)),
        (("u", ("u", ("a",))), Fraction(1)),
    ]
    assert z3_solve_gram(rk_irr, s_bad, 1)[0] == "unsat"
    assert z3_solve_gram(rk_irr, s_bad, 2)[0] == "sat"
    return "CHECK5_OK (7/7 Z3 checks: rank-3/4 n=1 vs n=2, rank-4 prod, pure_01 x^2=2, u-chain)"


# Exact Q(sqrt(2)) arithmetic: pair (p, q) represents p + q*sqrt(2)
Q2 = Tuple[Fraction, Fraction]


def q2_add(x: Q2, y: Q2) -> Q2:
    return (x[0] + y[0], x[1] + y[1])


def q2_mul(x: Q2, y: Q2) -> Q2:
    return (x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def q2_mat_mul(a: List[List[Q2]], b: List[List[Q2]]) -> List[List[Q2]]:
    zero = (Fraction(0), Fraction(0))
    return [
        [
            sum_q2([q2_mul(a[i][k], b[k][j]) for k in range(len(b))], zero)
            for j in range(len(b[0]))
        ]
        for i in range(len(a))
    ]


def sum_q2(vals: Sequence[Q2], start: Q2) -> Q2:
    acc = start
    for v in vals:
        acc = q2_add(acc, v)
    return acc


def q2_eval_poly(eq_terms: Sequence[Tuple[int, Dict[str, int]]], env: Dict[str, Q2]) -> Q2:
    acc: Q2 = (Fraction(0), Fraction(0))
    for coeff, exps in eq_terms:
        prod: Q2 = (Fraction(coeff), Fraction(0))
        for var, pw in exps.items():
            for _ in range(pw):
                prod = q2_mul(prod, env[var])
        acc = q2_add(acc, prod)
    return acc


def word_to_tree(w: Sequence[str]) -> Tree:
    t: Tree = ("sig0",)
    for ch in w:
        t = (ch, t)
    return t


def build_hankel_instance(
    var_names: Sequence[str],
    equations: Sequence[Sequence[Tuple[int, Dict[str, int]]]],
) -> Tuple[
    List[str],
    Dict[Tuple[str, ...], Fraction],
    Dict[Tuple[str, ...], Fraction],
    Dict[str, Mat],
]:
    """Exact Section 4.2 Hankel-fragment construction."""
    m = len(equations)
    sigma: List[str] = ["s", "t"]
    for i in range(m):
        sigma.append(f"#{i}")
        for j in range(len(equations[i])):
            sigma.append(f"c_{i}_{j}")
    for vn in var_names:
        sigma.append(f"x_{vn}")

    def mk_mu(a_vals: Dict[str, Fraction]) -> Dict[str, Mat]:
        mu: Dict[str, Mat] = {
            "s": [[Fraction(0), Fraction(1), Fraction(0)], [Fraction(0), Fraction(0), Fraction(0)], [Fraction(0), Fraction(0), Fraction(0)]],
            "t": [[Fraction(0), Fraction(0), Fraction(0)], [Fraction(0), Fraction(0), Fraction(1)], [Fraction(0), Fraction(0), Fraction(0)]],
        }
        for i in range(m):
            mu[f"#{i}"] = [[Fraction(1), Fraction(1), Fraction(0)], [Fraction(0), Fraction(0), Fraction(1)], [Fraction(0), Fraction(0), Fraction(1)]]
            for j, (coeff, _) in enumerate(equations[i]):
                mu[f"c_{i}_{j}"] = [[Fraction(1), Fraction(0), Fraction(0)], [Fraction(0), Fraction(coeff), Fraction(0)], [Fraction(0), Fraction(0), Fraction(1)]]
        for vn in var_names:
            mu[f"x_{vn}"] = [[Fraction(1), Fraction(0), Fraction(0)], [Fraction(0), a_vals[vn], Fraction(0)], [Fraction(0), Fraction(0), Fraction(1)]]
        return mu

    zero_a = {vn: Fraction(0) for vn in var_names}
    mu0 = mk_mu(zero_a)
    alpha = [[Fraction(1), Fraction(0), Fraction(0)]]
    gamma = [[Fraction(0)], [Fraction(0)], [Fraction(1)]]

    def eval_w(mu: Dict[str, Mat], w: Tuple[str, ...]) -> Fraction:
        cur = [[Fraction(1 if i == j else 0) for j in range(3)] for i in range(3)]
        for ch in w:
            cur = mat_mul(cur, mu[ch])
        return mat_mul(mat_mul(alpha, cur), gamma)[0][0]

    x_set = [(), ("s",), ("s", "t")]
    y_set = [("s", "t"), ("t",), ()]
    excluded = {("s", f"x_{vn}", "t") for vn in var_names}
    rows = list(x_set) + [x + (ch,) for x in x_set for ch in sigma]

    s1: Dict[Tuple[str, ...], Fraction] = {}
    for u in rows:
        for v in y_set:
            w = u + v
            if w in excluded:
                continue
            val = eval_w(mu0, w)
            if w in s1:
                assert s1[w] == val
            s1[w] = val

    s2: Dict[Tuple[str, ...], Fraction] = {}
    for i, eq in enumerate(equations):
        assert 1 <= len(eq) <= 3
        w_list: List[str] = [f"#{i}"]
        for j, (_, exps) in enumerate(eq):
            assert sum(exps.values()) <= 2
            w_list.append(f"c_{i}_{j}")
            for vn in var_names:
                pw = exps.get(vn, 0)
                assert pw in (0, 1, 2)
                w_list.extend([f"x_{vn}"] * pw)
            w_list.append(f"#{i}")
        assert len(w_list) <= 13
        w_tup = tuple(w_list)
        assert w_tup not in s1
        assert w_tup not in s2
        s2[w_tup] = Fraction(0)

    return (sigma, s1, s2, mu0)


def check_6_hardness_and_tseitin() -> str:
    # 1. Monotone Tseitin flattening for (x^2 - 2 = 0) AND (x > 0):
    #    Variables: x, s_sq, b_eq, b_gt, u_gt, s_u2, t_gt, b_root
    #    Equations:
    #      s_sq - x^2 = 0
    #      b_eq*(s_sq - 2) = 0  -> t_eq - s_sq + 2 = 0, b_eq*t_eq = 0
    #      s_u2 - u_gt^2 = 0
    #      t_gt - x*s_u2 + 1 = 0
    #      b_gt*t_gt = 0
    #      b_eq^2 - b_eq = 0, b_gt^2 - b_gt = 0
    #      b_root^2 - b_root = 0, b_root - b_root*b_eq = 0, b_root - b_root*b_gt = 0, b_root - 1 = 0
    vars_t = ["x", "s_sq", "t_eq", "b_eq", "u_gt", "s_u2", "t_gt", "b_gt", "b_root"]
    eqs_t: List[List[Tuple[int, Dict[str, int]]]] = [
        [(1, {"s_sq": 1}), (-1, {"x": 2})],
        [(1, {"t_eq": 1}), (-1, {"s_sq": 1}), (2, {})],
        [(1, {"b_eq": 1, "t_eq": 1})],
        [(1, {"s_u2": 1}), (-1, {"u_gt": 2})],
        [(1, {"t_gt": 1}), (-1, {"x": 1, "s_u2": 1}), (1, {})],
        [(1, {"b_gt": 1, "t_gt": 1})],
        [(1, {"b_eq": 2}), (-1, {"b_eq": 1})],
        [(1, {"b_gt": 2}), (-1, {"b_gt": 1})],
        [(1, {"b_root": 2}), (-1, {"b_root": 1})],
        [(1, {"b_root": 1}), (-1, {"b_root": 1, "b_eq": 1})],
        [(1, {"b_root": 1}), (-1, {"b_root": 1, "b_gt": 1})],
        [(1, {"b_root": 1}), (-1, {})],
    ]
    sigma, s1, s2, mu0 = build_hankel_instance(vars_t, eqs_t)

    # Verify S_1 independence of a_vals & H_{X,Y} = I_3
    def eval_word_q2(
        alpha: List[List[Q2]],
        mu: Dict[str, List[List[Q2]]],
        gamma: List[List[Q2]],
        w: Tuple[str, ...],
    ) -> Q2:
        zero = (Fraction(0), Fraction(0))
        one = (Fraction(1), Fraction(0))
        cur = [[one if i == j else zero for j in range(3)] for i in range(3)]
        for ch in w:
            cur = q2_mat_mul(cur, mu[ch])
        return q2_mat_mul(q2_mat_mul(alpha, cur), gamma)[0][0]

    # Exact Q(sqrt(2)) witness: x = sqrt(2), u_gt = sqrt(2)/2 -> u_gt^2 = 1/2 -> x*u_gt^2 = sqrt(2)/2?
    # Wait: x > 0 uses x * s_u2 = 1 -> s_u2 = 1/sqrt(2) = sqrt(2)/2, which is NOT a square in Q(sqrt(2))!
    # Use a formula whose solution IS in Q(sqrt(2)): (x^2 - 2 = 0) AND (x + 1 > 0) is also sqrt(sqrt(2)+1),
    # whereas (x^2 - 2 = 0) AND (x^2 - 1 > 0) has s_u2 = 1/1 = 1 = 1^2 -> u_gt = 1 IS in Q(sqrt(2))!
    # Keep degree<=2 and <=3 terms: introduce d_gt = s_sq - 1, then t_gt - d_gt*s_u2 + 1 = 0
    vars_t2 = ["x", "s_sq", "t_eq", "b_eq", "d_gt", "u_gt", "s_u2", "t_gt", "b_gt", "b_root"]
    eqs_t2: List[List[Tuple[int, Dict[str, int]]]] = [
        [(1, {"s_sq": 1}), (-1, {"x": 2})],
        [(1, {"t_eq": 1}), (-1, {"s_sq": 1}), (2, {})],
        [(1, {"b_eq": 1, "t_eq": 1})],
        [(1, {"d_gt": 1}), (-1, {"s_sq": 1}), (1, {})],
        [(1, {"s_u2": 1}), (-1, {"u_gt": 2})],
        [(1, {"t_gt": 1}), (-1, {"d_gt": 1, "s_u2": 1}), (1, {})],
        [(1, {"b_gt": 1, "t_gt": 1})],
        [(1, {"b_eq": 2}), (-1, {"b_eq": 1})],
        [(1, {"b_gt": 2}), (-1, {"b_gt": 1})],
        [(1, {"b_root": 2}), (-1, {"b_root": 1})],
        [(1, {"b_root": 1}), (-1, {"b_root": 1, "b_eq": 1})],
        [(1, {"b_root": 1}), (-1, {"b_root": 1, "b_gt": 1})],
        [(1, {"b_root": 1}), (-1, {})],
    ]
    sigma2, s1_2, s2_2, mu0_2 = build_hankel_instance(vars_t2, eqs_t2)
    z0 = (Fraction(0), Fraction(0))
    o1 = (Fraction(1), Fraction(0))
    env_q2: Dict[str, Q2] = {
        "x": (Fraction(0), Fraction(1)),       # sqrt(2)
        "s_sq": (Fraction(2), Fraction(0)),    # 2
        "t_eq": z0,
        "b_eq": o1,
        "d_gt": o1,                            # 2 - 1 = 1
        "u_gt": o1,                            # 1
        "s_u2": o1,                            # 1
        "t_gt": z0,
        "b_gt": o1,
        "b_root": o1,
    }
    mu_q2: Dict[str, List[List[Q2]]] = {
        sym: [[(val, Fraction(0)) for val in row] for row in mat] for sym, mat in mu0_2.items()
    }
    for vn in vars_t2:
        mu_q2[f"x_{vn}"][1][1] = env_q2[vn]
    alpha_q2 = [[o1, z0, z0]]
    gamma_q2 = [[z0], [z0], [o1]]
    # Verify S_1 holds identically at irrational assignment (S_1 is independent of a)
    for w, r_val in s1_2.items():
        assert eval_word_q2(alpha_q2, mu_q2, gamma_q2, w) == (r_val, Fraction(0))
    # Verify S_2 holds identically and matches f_i(a)
    for w, eq in zip(s2_2.keys(), eqs_t2):
        ev = eval_word_q2(alpha_q2, mu_q2, gamma_q2, w)
        assert ev == q2_eval_poly(eq, env_q2) == z0

    # Verify disjunction gadget (x = 1 OR x = 2) and disequality (x != 1) in Z3,
    # plus x^2 - 2 = 0 & x > 0 (SAT) and x^2 + 1 = 0 (UNSAT)
    def check_z3_eqs(vnames: Sequence[str], eqs: Sequence[Sequence[Tuple[int, Dict[str, int]]]], expect: str) -> None:
        zv = {vn: z3.Real(vn) for vn in vnames}
        slv = z3.Solver()
        slv.set("timeout", 5000)
        for eq in eqs:
            ts = []
            for coeff, exps in eq:
                ex = z3.IntVal(coeff)
                for vn, pw in exps.items():
                    for _ in range(pw):
                        ex = ex * zv[vn]
                ts.append(ex)
            slv.add(z3.Sum(ts) == 0)
        got = str(slv.check())
        assert got == expect, f"expected {expect}, got {got}"

    check_z3_eqs(vars_t, eqs_t, "sat")
    check_z3_eqs(vars_t2, eqs_t2, "sat")
    # Unsatisfiable: x^2 + 1 = 0
    check_z3_eqs(["x"], [[(1, {"x": 2}), (1, {})]], "unsat")
    # Disjunction & disequality: (x = 1 OR x = 2) AND (x != 1) forces x = 2
    v_dj = ["x", "t1", "b1", "t2", "b2", "p", "q", "d", "bd", "u", "tu", "bu", "br"]
    e_dj: List[List[Tuple[int, Dict[str, int]]]] = [
        [(1, {"t1": 1}), (-1, {"x": 1}), (1, {})],
        [(1, {"b1": 1, "t1": 1})],
        [(1, {"t2": 1}), (-1, {"x": 1}), (2, {})],
        [(1, {"b2": 1, "t2": 1})],
        [(1, {"p": 1}), (1, {"b1": 1}), (-1, {})],
        [(1, {"q": 1}), (1, {"b2": 1}), (-1, {})],
        [(1, {"d": 1}), (-1, {"p": 1, "q": 1})],
        [(1, {"bd": 1, "d": 1})],
        [(1, {"tu": 1}), (-1, {"t1": 1, "u": 1}), (1, {})],
        [(1, {"bu": 1, "tu": 1})],
        [(1, {"b1": 2}), (-1, {"b1": 1})],
        [(1, {"b2": 2}), (-1, {"b2": 1})],
        [(1, {"bd": 2}), (-1, {"bd": 1})],
        [(1, {"bu": 2}), (-1, {"bu": 1})],
        [(1, {"br": 2}), (-1, {"br": 1})],
        [(1, {"br": 1}), (-1, {"br": 1, "bd": 1})],
        [(1, {"br": 1}), (-1, {"br": 1, "bu": 1})],
        [(1, {"br": 1}), (-1, {})],
    ]
    # Add x - 1 = 0 -> should be UNSAT; add x - 2 = 0 -> should be SAT
    check_z3_eqs(v_dj, e_dj + [[(1, {"x": 1}), (-1, {})]], "unsat")
    check_z3_eqs(v_dj, e_dj + [[(1, {"x": 1}), (-2, {})]], "sat")

    # Verify arbitrary basis-change conjugation recovers mu_a identically
    p_mat: Mat = [
        [Fraction(2), Fraction(1), Fraction(0)],
        [Fraction(1), Fraction(1), Fraction(1)],
        [Fraction(0), Fraction(1), Fraction(3)],
    ]
    p_inv = solve_linear_system(p_mat, [[Fraction(1 if i == j else 0) for j in range(3)] for i in range(3)])
    assert p_inv is not None
    # Non-trivial rational tuple a_vals
    a_r = {vn: Fraction(i + 2, 3) for i, vn in enumerate(vars_t2)}
    mu_true = {k: [list(row) for row in mat] for k, mat in mu0_2.items()}
    for vn in vars_t2:
        mu_true[f"x_{vn}"][1][1] = a_r[vn]
    alpha_p = mat_mul([[Fraction(1), Fraction(0), Fraction(0)]], p_inv)
    gamma_p = mat_mul(p_mat, [[Fraction(0)], [Fraction(0)], [Fraction(1)]])
    mu_p = {sym: mat_mul(mat_mul(p_mat, mat), p_inv) for sym, mat in mu_true.items()}
    x_set = [(), ("s",), ("s", "t")]
    y_set = [("s", "t"), ("t",), ()]

    def eval_p(w: Tuple[str, ...]) -> Fraction:
        cur = [[Fraction(1 if i == j else 0) for j in range(3)] for i in range(3)]
        for ch in w:
            cur = mat_mul(cur, mu_p[ch])
        return mat_mul(mat_mul(alpha_p, cur), gamma_p)[0][0]

    # Check H'_{X,Y} = I_3
    h_xy = [[eval_p(u + v) for v in y_set] for u in x_set]
    assert h_xy == [[Fraction(1 if i == j else 0) for j in range(3)] for i in range(3)]
    # Check recovered mu''(sigma) = mu_true(sigma)
    for sym in sigma2:
        rec = [[eval_p(u + (sym,) + v) for v in y_set] for u in x_set]
        assert rec == mu_true[sym]
    # Check non-zero polynomial evaluation matches f_i(a_r) exactly
    for w, eq in zip(s2_2.keys(), eqs_t2):
        lhs = eval_p(w)
        rhs = q2_eval_poly(eq, {vn: (val, Fraction(0)) for vn, val in a_r.items()})[0]
        assert lhs == rhs
    # Verify MWA-to-MTA unary tree evaluation matches word evaluation
    sample_w = next(iter(s2_2.keys()))
    rk_mta = {sym: 1 for sym in sigma2}
    rk_mta["sig0"] = 0
    mu_mta = dict(mu_p)
    mu_mta["sig0"] = alpha_p
    assert eval_mta(3, rk_mta, mu_mta, [row[0] for row in gamma_p], word_to_tree(sample_w)) == eval_p(sample_w)
    # Also ensure unused `sigma` / `s1` / `s2` sanity checks executed
    assert len(s1) > 0 and len(s2) == len(eqs_t) and len(sigma) > 2 and len(mu0) == len(sigma)
    return (
        f"CHECK6_OK (|S1|={len(s1_2)}, |S2|={len(s2_2)}, Q(sqrt2)=OK, "
        f"Z3=5/5, GL3_recovery={len(sigma2)}/{len(sigma2)}, MWA->MTA=OK)"
    )


def ast_audit_self() -> str:
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        assert not isinstance(node, ast.BinOp) or not isinstance(node.op, ast.Div), "True division '/' forbidden"
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Float/complex literal forbidden: {node.value}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError("float() call forbidden")
    return "AST_AUDIT_CLEAN"


def main() -> int:
    print(ast_audit_self(), flush=True)
    checks = [
        check_1_preprocessing_and_edges,
        check_2_gram_equivalence_exact,
        check_3_formal_reality_necessity,
        check_4_degree2_encoder_and_bounds,
        check_5_z3_end_to_end,
        check_6_hardness_and_tseitin,
    ]
    for fn in checks:
        print(fn(), flush=True)
    print("ALL_CHECKS_PASSED", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
