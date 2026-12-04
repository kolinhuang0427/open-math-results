"""Exact AST-clean verifier for targets/gwynne-1310.5746-uk-not-w2/PROOF.md.

Checks (zero floats, zero divisions '/' or '//', zero 'random'):
  Suite 0: Construction, exact padding n(H*_n) = n (n=1..120), satisfiability,
           and exponential threshold inequalities M_d, s_{k,d}.
  Suite 1: Lemma 1 & Corollary 1 (Hereditary W_2): exhaustive check of all 4,095
           subsets of F_1, deterministic subset+restriction sweeps on F_2, F_3,
           and direct W_2 restriction checks on H_1.
  Suite 2: Lemma 2 (MUS on F_1..F_4, single-literal reduction d=2..3, exhaustive
           1,585 subsets |J|<=5 of F_1 proving zero unit implicates, plus
           deterministic |J|<=11 subsets of F_2).
  Suite 3: Lemma 3 & Theorem 1: exact rk_1(ext_5(F_1)) != {bot} (789 clauses),
           exact rk_2(ext_5(F_2)) != {bot} (3562 clauses), positive-u prime-implicate
           monotonicity on H_1, and sigma-restriction verification.
"""

import ast
import time
from pysat.solvers import Cadical195


def build_G(target_lit, depth, extra_lits, next_var_box):
    if depth == 1:
        v0 = next_var_box[0]
        y, z, a, b, c = v0, v0 + 1, v0 + 2, v0 + 3, v0 + 4
        next_var_box[0] = v0 + 5
        clauses = [
            tuple([y, z, a] + list(extra_lits)),
            (-a, y),
            (-y, target_lit, b),
            (-b, -y),
            (-z, target_lit, c),
            (-c, -z),
        ]
        return clauses
    y = next_var_box[0]
    next_var_box[0] = y + 1
    c_left = build_G(y, depth - 1, [target_lit] + list(extra_lits), next_var_box)
    c_right = build_G(-y, depth - 1, [target_lit], next_var_box)
    return c_left + c_right


def build_F(depth):
    box = [2]
    c_pos = build_G(1, depth, [], box)
    c_neg = build_G(-1, depth, [], box)
    return c_pos + c_neg, box[0] - 1


def build_H(depth):
    F, nv = build_F(depth)
    clauses = []
    nxt = nv + 1
    u_pairs = []
    for cl in F:
        u0, u1 = nxt, nxt + 1
        nxt += 2
        clauses.append(tuple(list(cl) + [u0]))
        clauses.append(tuple(list(cl) + [u1]))
        u_pairs.append((u0, u1))
    return clauses, nxt - 1, F, nv, u_pairs


def build_H_padded(n):
    if n < 35:
        return [(i,) for i in range(1, n + 1)], n, 0
    d = 1
    while 9 * (1 << (d + 2)) - 1 <= n:
        d += 1
    H, n_H, _, _, _ = build_H(d)
    assert n_H == 9 * (1 << (d + 1)) - 1 <= n
    pads = [(i,) for i in range(n_H + 1, n + 1)]
    return H + pads, n, d


def check_complement_free(clauses):
    for cl in clauses:
        s = set(cl)
        assert len(s) == len(cl)
        for l in s:
            assert -l not in s


def restrict_clauses(clauses, assign):
    out = []
    for cl in clauses:
        sat = False
        nc = []
        for l in cl:
            v = abs(l)
            if v in assign:
                val = assign[v] if l > 0 else 1 - assign[v]
                if val == 1:
                    sat = True
                    break
            else:
                nc.append(l)
        if not sat:
            out.append(tuple(nc))
    return out


def is_sat(clauses):
    s = Cadical195()
    for cl in clauses:
        if len(cl) == 0:
            s.delete()
            return False
        s.add_clause(list(cl))
    res = s.solve()
    s.delete()
    return res


def two_res_refutes(clauses):
    """Exact polynomial-time 2-resolution closure check (whd <= 2)."""
    cls = {frozenset(c) for c in clauses}
    if frozenset() in cls:
        return True
    changed = True
    while changed:
        changed = False
        clist = list(cls)
        short = [c for c in clist if len(c) <= 2]
        for s in short:
            for c in clist:
                clashes = [l for l in s if -l in c]
                if len(clashes) == 1:
                    x = clashes[0]
                    res = (s | c) - {x, -x}
                    if not any(-l in res for l in res):
                        if len(res) == 0:
                            return True
                        if res not in cls and not any(old <= res for old in cls):
                            cls.add(res)
                            changed = True
    return False


def rk_1(clauses):
    cur = [tuple(c) for c in clauses]
    while True:
        units = {}
        for c in cur:
            if len(c) == 0:
                return [()]
            if len(c) == 1:
                l = c[0]
                v = abs(l)
                b = 1 if l > 0 else 0
                if v in units and units[v] != b:
                    return [()]
                units[v] = b
        if not units:
            return cur
        cur = restrict_clauses(cur, units)


def rk_k(clauses, k):
    if k == 0:
        return [()] if any(len(c) == 0 for c in clauses) else list(clauses)
    if k == 1:
        return rk_1(clauses)
    cur = rk_k(clauses, k - 1)
    if cur == [()]:
        return [()]
    while True:
        lits = sorted({l for c in cur for l in c})
        progressed = False
        for l in lits:
            v = abs(l)
            b_false = 0 if l > 0 else 1
            sub = restrict_clauses(cur, {v: b_false})
            if rk_k(sub, k - 1) == [()]:
                b_true = 1 - b_false
                cur = rk_k(restrict_clauses(cur, {v: b_true}), k - 1)
                if cur == [()]:
                    return [()]
                progressed = True
                break
        if not progressed:
            return cur


def all_resolvents_upto(clauses, max_support):
    items = {}
    for i, c in enumerate(clauses):
        cf = frozenset(c)
        items[cf] = 1 << i
    q = list(items.items())
    idx = 0
    while idx < len(q):
        c1, m1 = q[idx]
        idx += 1
        for c2, m2 in list(items.items()):
            u = m1 | m2
            if u.bit_count() > max_support:
                continue
            clashes = [l for l in c1 if -l in c2]
            if len(clashes) == 1:
                x = clashes[0]
                res = (c1 | c2) - {x, -x}
                if not any(-l in res for l in res):
                    if res not in items or u.bit_count() < items[res].bit_count():
                        items[res] = u
                        q.append((res, u))
    return items


def lcg_next(state):
    return (1664525 * state + 1013904223) & 0xFFFFFFFF


def suite_0():
    for d in range(1, 5):
        H, n_H, F, nv, u_pairs = build_H(d)
        check_complement_free(H)
        M_d = 3 * (1 << (d + 1))
        assert len(F) == M_d
        assert nv == M_d - 1
        assert len(H) == 2 * M_d
        assert n_H == 9 * (1 << (d + 1)) - 1
        assert len(u_pairs) == M_d
        assert is_sat(H)
    for n in range(1, 121):
        Hn, nn, d = build_H_padded(n)
        check_complement_free(Hn)
        used_vars = {abs(l) for c in Hn for l in c}
        assert nn == n and len(used_vars) == n
        assert is_sat(Hn)
        if n >= 35:
            M_d = 3 * (1 << (d + 1))
            assert 6 * M_d > n
    print("Suite 0 (Construction, padding n=1..120, SAT, bounds): PASS")


def suite_1():
    F1, nv1 = build_F(1)
    assert len(F1) == 12
    # Exhaustive check of ALL 4,095 non-empty subsets of F1 (Lemma 1 / Corollary 1)
    unsat_1 = 0
    for mask in range(1, 1 << len(F1)):
        sub = [F1[i] for i in range(len(F1)) if (mask >> i) & 1]
        if not is_sat(sub):
            unsat_1 += 1
            assert two_res_refutes(sub), f"F1 subset {mask} not in W_2!"
    assert unsat_1 == 1

    # Deterministic subset + restriction sweeps for F_2 (500 trials) and F_3 (400 trials)
    st = 20261204
    for d, trials in [(2, 500), (3, 400)]:
        F, nv = build_F(d)
        unsat_cnt = 0
        for _ in range(trials):
            sub = []
            for cl in F:
                st = lcg_next(st)
                if (st & 7) != 0:
                    sub.append(cl)
            phi = {}
            for v in range(1, nv + 1):
                st = lcg_next(st)
                if (st & 3) == 0:
                    phi[v] = (st >> 2) & 1
            r = restrict_clauses(sub, phi)
            if not is_sat(r):
                unsat_cnt += 1
                assert two_res_refutes(r), f"F_{d} restricted subset not in W_2!"
        assert unsat_cnt > 50

    # Direct W_2 check on H_1 under 400 deterministic mixed (X, U) partial assignments
    H1, nH1, _, _, _ = build_H(1)
    h1_unsat = 0
    for _ in range(400):
        phi = {}
        for v in range(1, nH1 + 1):
            st = lcg_next(st)
            if v <= 11:
                if (st & 7) < 2:
                    phi[v] = st & 1
            else:
                if (st & 7) < 6:
                    phi[v] = 0 if (st & 3) < 3 else 1
        r = restrict_clauses(H1, phi)
        if not is_sat(r):
            h1_unsat += 1
            assert two_res_refutes(r), "H_1 restriction not in W_2!"
    assert h1_unsat > 20
    print(f"Suite 1 (Hereditary W_2: all 4095 F1 subsets + F2/F3/H1 sweeps): PASS (h1_unsat={h1_unsat})")


def suite_2():
    # Minimal unsatisfiability of F_1..F_4
    for d in [1, 2, 3, 4]:
        F, _ = build_F(d)
        assert not is_sat(F)
        for j in range(len(F)):
            assert is_sat(F[:j] + F[j + 1 :]), f"F_{d} clause {j} redundant!"

    # Minimum support of unit implicates for F_1: exhaustive over all 1,585 subsets of size <= 5
    F1, nv1 = build_F(1)
    checked_sub1 = 0
    from itertools import combinations
    for sz in range(1, 6):
        for comb in combinations(range(len(F1)), sz):
            checked_sub1 += 1
            sub = [F1[i] for i in comb]
            assert is_sat(sub)
            # Check no unit clause {l} is implied by sub
            for v in range(1, nv1 + 1):
                for b in (0, 1):
                    assert is_sat(sub + [(v if b == 1 else -v,)]), f"Unit implied in F1 sz={sz}"
    assert checked_sub1 == 1585

    # Minimum support of unit implicates for F_2: deterministic subsets of size 11 (< 12 = M_2 / 2)
    F2, nv2 = build_F(2)
    st = 987654321
    for _ in range(150):
        idxs = list(range(len(F2)))
        # deterministic Fisher-Yates shuffle taking first 11
        for i in range(len(idxs) - 1, 0, -1):
            st = lcg_next(st)
            j = st % (i + 1)
            idxs[i], idxs[j] = idxs[j], idxs[i]
        sub = [F2[i] for i in idxs[:11]]
        assert is_sat(sub)
        for v in range(1, nv2 + 1):
            for b in (0, 1):
                assert is_sat(sub + [(v if b == 1 else -v,)])
    print("Suite 2 (MUS F1..F4 + exhaustive 1585 F1 unit-free + F2 11-subsets): PASS")


def suite_3():
    # Exact Support-Bounded Hardness checks (Lemma 3)
    F1, _ = build_F(1)
    it1 = all_resolvents_upto(F1, 5)
    ext1 = [tuple(sorted(c)) for c in it1]
    assert len(ext1) == 789
    assert all(len(c) >= 2 for c in ext1)
    assert rk_k(ext1, 1) != [()]

    F2, _ = build_F(2)
    it2 = all_resolvents_upto(F2, 5)
    ext2 = [tuple(sorted(c)) for c in it2]
    assert len(ext2) == 3562
    assert all(len(c) >= 2 for c in ext2)
    assert rk_k(ext2, 2) != [()]

    # Check H_1 sigma-projections = F_1 and positive-u prime implicate property
    H1, nH1, _, nv1, u_pairs = build_H(1)
    for sigma_mask in range(16):
        assign = {}
        for j, (u0, u1) in enumerate(u_pairs):
            bit = (sigma_mask >> (j % 4)) & 1
            if bit == 0:
                assign[u0] = 0
                assign[u1] = 1
            else:
                assign[u0] = 1
                assign[u1] = 0
        proj = restrict_clauses(H1, assign)
        assert sorted(tuple(sorted(c)) for c in proj) == sorted(tuple(sorted(c)) for c in F1)
    # Positive-u prime-implicate monotonicity & dummy-variable restriction regression
    assert is_sat(H1)
    for idx, (u0, u1) in enumerate(u_pairs[:4]):
        # Setting all u outside pair idx to 0 leaves both copies of C_idx needed for UNSAT (F1 in MU)
        assign_pos = {u: 0 for i, pair in enumerate(u_pairs) if i != idx for u in pair}
        assert not is_sat(restrict_clauses(H1, {**assign_pos, u0: 0, u1: 0}))
        assert is_sat(restrict_clauses(H1, {**assign_pos, u0: 1, u1: 1}))
    z_dummy = 999
    g_dummy = [c + (z_dummy,) for c in H1] + [c + (-z_dummy,) for c in H1]
    assert len(restrict_clauses(g_dummy, {z_dummy: 0})) == len(H1)
    assert nH1 == 35 and nv1 == 11
    print("Suite 3 (Lemma 3 exact ext_5(F1)=789 rk1=False, ext_5(F2)=3562 rk2=False, H1 proj+pos-u): PASS")


def check_ast():
    with open(__file__, "r") as fh:
        src = fh.read()
    tree = ast.parse(src)
    floats = [n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)]
    divs = [type(n.op).__name__ for n in ast.walk(tree) if isinstance(n, ast.BinOp) and isinstance(n.op, (ast.Div, ast.FloorDiv))]
    imports = [a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names]
    assert not floats, f"Floats found: {floats}"
    assert not divs, f"Divs found: {divs}"
    assert "random" not in imports, f"random imported: {imports}"


def main():
    t0 = time.time()
    check_ast()
    suite_0()
    suite_1()
    suite_2()
    suite_3()
    elapsed_ms = int((time.time() - t0) * 1000)
    print(f"ALL VERIFICATION SUITES PASS (elapsed_ms={elapsed_ms})")


if __name__ == "__main__":
    main()
