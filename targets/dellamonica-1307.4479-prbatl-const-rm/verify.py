"""Exact zero-float verifier for scout-3's PSPACE-completeness proof of PRBATL
model checking for constant (r, M) and variable number of agents n
(arXiv:1307.4479v1 / GandALF 2013, EPTCS 119:240-255, doi:10.4204/EPTCS.119.20).

Suites:
0. Zero-float AST audit (no floats, /, //, **).
1. Exact check of Example ex:feasible_again (2definitions.tex L485-503).
2. Lemma 1 (Until depth collapse H_{K-1} == union_t H_t & upward closure) on 100 random PGS.
3. Lemma 2 (Always paying-step collapse P_K == union_t P_t & upward closure) on 100 random PGS.
4. Section 2 QBF -> PRBATL(r=1, M=1, rho=1, $ in {0,1}, |D(q)|<=4) exact equivalence on 36 formulas.
"""

import ast
import itertools
import random

INF = None  # represents infinity in budgets


def b_le(b1, b2):
    for x, y in zip(b1, b2):
        if y is INF:
            continue
        if x is INF or x > y:
            return False
    return True


def b_sub(b, pay):
    out = []
    for x, p in zip(b, pay):
        if x is INF:
            out.append(INF)
        else:
            out.append(x - p)
    return tuple(out)


def is_paying(b, pay):
    return any(x is not INF and p > 0 for x, p in zip(b, pay))


def vec_add(u, v):
    return tuple(a + b for a, b in zip(u, v))


def vec_in_box(v, m0):
    return all(0 <= a <= b for a, b in zip(v, m0))


def consd(cost_vec):
    return tuple(-a if a < 0 else 0 for a in cost_vec)


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


class PGS:
    def __init__(self, Q, n, r, m0, pi, d, cost, delta, rho):
        self.Q = list(Q)
        self.n = n
        self.r = r
        self.m0 = tuple(m0)
        self.pi = pi      # q -> frozenset(props)
        self.d = d        # (q, a) -> int >= 1
        self.cost = cost  # (q, a, alpha) -> tuple of len r (alpha=1 -> zeros)
        self.delta = delta  # (q, profile_tuple) -> q'
        self.rho = rho    # (m, q, a) -> tuple of len r (non-neg ints)
        self.all_m = list(itertools.product(*[range(x + 1) for x in self.m0]))
        self.C = [(q, m) for q in self.Q for m in self.all_m]

    def feasible_team_actions(self, c, T):
        q, m = c
        res = []
        ranges = [range(1, self.d[(q, a)] + 1) for a in T]
        for acts in itertools.product(*ranges):
            tot = tuple(0 for _ in range(self.r))
            for a, al in zip(T, acts):
                tot = vec_add(tot, self.cost[(q, a, al)])
            if vec_in_box(vec_add(m, tot), self.m0):
                res.append((acts, tot))
        return res

    def strong_transitions(self, c, A):
        """Return list of (alpha_A, pay_vec, list_of_next_configs) for strongly A-feasible alpha_A."""
        q, m = c
        B = [a for a in range(self.n) if a not in A]
        a_list = sorted(A)
        feas_A = self.feasible_team_actions(c, a_list)
        feas_B = self.feasible_team_actions(c, B)
        out = []
        for acts_A, cost_A in feas_A:
            ok = True
            nexts = []
            for acts_B, cost_B in feas_B:
                nm = vec_add(m, vec_add(cost_A, cost_B))
                if not vec_in_box(nm, self.m0):
                    ok = False
                    break
                prof = [1] * self.n
                for a, al in zip(a_list, acts_A):
                    prof[a] = al
                for a, al in zip(B, acts_B):
                    prof[a] = al
                nq = self.delta[(q, tuple(prof))]
                nexts.append((nq, nm))
            if ok:
                pay = [0] * self.n
                for a, al in zip(a_list, acts_A):
                    pay[a] = dot(self.rho[(m, q, a)], consd(self.cost[(q, a, al)]))
                out.append((acts_A, tuple(pay), nexts))
        return out


def compute_H(pgs, A, sat1, sat2, b0, max_t):
    """Exact H_t(b) tables for t = 0..max_t, memoized over reachable budgets b <= b0."""
    trans = {c: pgs.strong_transitions(c, A) for c in pgs.C}
    memo = {}

    def H(t, b):
        key = (t, b)
        if key in memo:
            return memo[key]
        if t == 0:
            res = set(sat2)
        else:
            res = set(H(t - 1, b))
            for c in sat1:
                if c in res:
                    continue
                for _, pay, nexts in trans[c]:
                    if b_le(pay, b):
                        nb = b_sub(b, pay)
                        if all(nc in H(t - 1, nb) for nc in nexts):
                            res.add(c)
                            break
        memo[key] = frozenset(res)
        return memo[key]

    return [H(t, b0) for t in range(max_t + 1)]


def compute_H_converged(pgs, A, sat1, sat2, b0):
    """Iterate H_t(b) until global fixed point across all budgets <= b0 (exact limit)."""
    trans = {c: pgs.strong_transitions(c, A) for c in pgs.C}
    # Enumerate reachable budgets from b0
    reach = set()
    stack = [b0]
    while stack:
        b = stack.pop()
        if b in reach:
            continue
        reach.add(b)
        for c in pgs.C:
            for _, pay, _ in trans[c]:
                if b_le(pay, b):
                    nb = b_sub(b, pay)
                    if nb not in reach:
                        stack.append(nb)
    cur = {b: set(sat2) for b in reach}
    while True:
        changed = False
        nxt = {b: set(cur[b]) for b in reach}
        for b in reach:
            for c in sat1:
                if c in nxt[b]:
                    continue
                for _, pay, nexts in trans[c]:
                    if b_le(pay, b):
                        nb = b_sub(b, pay)
                        if all(nc in cur[nb] for nc in nexts):
                            nxt[b].add(c)
                            changed = True
                            break
        cur = nxt
        if not changed:
            return cur


def gfp_phi(trans, sat, b, prev_P):
    """Exact greatest fixed point nu X. Phi_{t, b}(X); prev_P is None for t=0."""
    X = set(sat)
    while True:
        nxt = set()
        for c in X:
            for _, pay, nexts in trans[c]:
                if not b_le(pay, b):
                    continue
                if prev_P is None:
                    if not is_paying(b, pay) and all(nc in X for nc in nexts):
                        nxt.add(c)
                        break
                else:
                    if not is_paying(b, pay):
                        if all(nc in X for nc in nexts):
                            nxt.add(c)
                            break
                    else:
                        nb = b_sub(b, pay)
                        if all(nc in prev_P[nb] for nc in nexts):
                            nxt.add(c)
                            break
        if nxt == X:
            return frozenset(X)
        X = nxt


def compute_P_all(pgs, A, sat, b0, max_t):
    trans = {c: pgs.strong_transitions(c, A) for c in pgs.C}
    reach = set()
    stack = [b0]
    while stack:
        b = stack.pop()
        if b in reach:
            continue
        reach.add(b)
        for c in pgs.C:
            for _, pay, _ in trans[c]:
                if b_le(pay, b):
                    nb = b_sub(b, pay)
                    if nb not in reach:
                        stack.append(nb)
    levels = []
    p0 = {b: gfp_phi(trans, sat, b, None) for b in reach}
    levels.append(p0)
    for _ in range(max_t):
        prev = levels[-1]
        cur = {b: gfp_phi(trans, sat, b, prev) for b in reach}
        levels.append(cur)
    return levels, reach


def compute_P_converged(pgs, A, sat, b0):
    trans = {c: pgs.strong_transitions(c, A) for c in pgs.C}
    reach = set()
    stack = [b0]
    while stack:
        b = stack.pop()
        if b in reach:
            continue
        reach.add(b)
        for c in pgs.C:
            for _, pay, _ in trans[c]:
                if b_le(pay, b):
                    nb = b_sub(b, pay)
                    if nb not in reach:
                        stack.append(nb)
    prev = {b: gfp_phi(trans, sat, b, None) for b in reach}
    while True:
        cur = {b: gfp_phi(trans, sat, b, prev) for b in reach}
        if cur == prev:
            return cur, reach
        prev = cur


def eval_formula(pgs, phi):
    kind = phi[0]
    if kind == "prop":
        p = phi[1]
        return frozenset(c for c in pgs.C if p in pgs.pi[c[0]])
    if kind == "true":
        return frozenset(pgs.C)
    if kind == "not":
        s = eval_formula(pgs, phi[1])
        return frozenset(c for c in pgs.C if c not in s)
    if kind == "and":
        return eval_formula(pgs, phi[1]) & eval_formula(pgs, phi[2])
    if kind == "next":
        _, A, b, sub = phi
        sat = eval_formula(pgs, sub)
        out = set()
        for c in pgs.C:
            for _, pay, nexts in pgs.strong_transitions(c, A):
                if b_le(pay, b) and all(nc in sat for nc in nexts):
                    out.add(c)
                    break
        return frozenset(out)
    if kind == "until":
        _, A, b, f1, f2 = phi
        s1, s2 = eval_formula(pgs, f1), eval_formula(pgs, f2)
        return compute_H(pgs, A, s1, s2, b, len(pgs.C) - 1)[-1]
    if kind == "always":
        _, A, b, sub = phi
        s = eval_formula(pgs, sub)
        lvls, _ = compute_P_all(pgs, A, s, b, len(pgs.C))
        return lvls[-1][b]
    raise ValueError(kind)


def random_pgs(rng, n, r, m0):
    nQ = rng.randint(2, 4)
    Q = list(range(nQ))
    pi = {q: (frozenset({"p"}) if rng.randrange(100) < 35 else frozenset()) for q in Q}
    d = {(q, a): rng.randint(1, 2) for q in Q for a in range(n)}
    # Keep profile size small
    for q in Q:
        while True:
            prod = 1
            for a in range(n):
                prod *= d[(q, a)]
            if prod <= 6:
                break
            a_pick = rng.randrange(n)
            d[(q, a_pick)] = 1
    cost = {}
    for q in Q:
        for a in range(n):
            cost[(q, a, 1)] = tuple(0 for _ in range(r))
            for al in range(2, d[(q, a)] + 1):
                cost[(q, a, al)] = tuple(rng.randint(-1, 1) for _ in range(r))
    delta = {}
    for q in Q:
        ranges = [range(1, d[(q, a)] + 1) for a in range(n)]
        for prof in itertools.product(*ranges):
            delta[(q, prof)] = rng.randrange(nQ)
    all_m = list(itertools.product(*[range(x + 1) for x in m0]))
    rho = {(m, q, a): tuple(rng.randint(0, 3) for _ in range(r)) for m in all_m for q in Q for a in range(n)}
    return PGS(Q, n, r, m0, pi, d, cost, delta, rho)


def eval_qbf(k, clauses):
    def rec(i, asgn):
        if i > k:
            return all(any(asgn[(l[0], l[1])] == l[2] for l in cl) for cl in clauses)
        for bx in (False, True):
            a2 = dict(asgn)
            a2[("x", i)] = bx
            ok = True
            for by in (False, True):
                a3 = dict(a2)
                a3[("y", i)] = by
                if not rec(i + 1, a3):
                    ok = False
                    break
            if ok:
                return True
        return False
    return rec(1, {})


def qbf_to_prbatl(k, clauses):
    """Exact Section 2 reduction with r=1, M=1, rho=1, $ in {0,1}, |D(q)|<=4."""
    # Agents: 0=d_0, 1..k=t_i, k+1..2k=f_i, 2k+1..3k=ty_i, 3k+1..4k=fy_i, 4k+1=e
    n = 4 * k + 2
    d0 = 0
    ag_t = lambda i: i
    ag_f = lambda i: k + i
    ag_ty = lambda i: 2 * k + i
    ag_fy = lambda i: 3 * k + i
    env = 4 * k + 1
    A = frozenset(range(4 * k + 1))

    Q = ["win", "bot"]
    for i in range(1, k + 1):
        Q += [("qx", i), ("rx", i), ("qy", i), ("ft", i), ("ff", i), ("ry", i)]
    m = len(clauses)
    for l in range(m):
        Q.append(("chk", l))
        if len(clauses[l]) == 0:
            Q.append(("cl", l, 0))
        else:
            for s in range(len(clauses[l])):
                Q.append(("cl", l, s))

    pi = {q: frozenset() for q in Q}
    pi["win"] = frozenset({"p"})
    d = {(q, a): 1 for q in Q for a in range(n)}
    cost = {(q, a, 1): (0,) for q in Q for a in range(n)}
    delta = {}

    def set_act2(q, a, c):
        d[(q, a)] = 2
        cost[(q, a, 2)] = (c,)

    def fill_default(q, target):
        ranges = [range(1, d[(q, a)] + 1) for a in range(n)]
        for prof in itertools.product(*ranges):
            delta[(q, prof)] = target

    fill_default("win", "win")
    fill_default("bot", "bot")

    def lit_agent(lit):
        kind, idx, pol = lit
        if kind == "x":
            return ag_t(idx) if pol else ag_f(idx)
        return ag_ty(idx) if pol else ag_fy(idx)

    for i in range(1, k + 1):
        q = ("qx", i)
        set_act2(q, ag_t(i), -1)
        set_act2(q, ag_f(i), -1)
        ranges = [range(1, d[(q, a)] + 1) for a in range(n)]
        for prof in itertools.product(*ranges):
            at, af = prof[ag_t(i)], prof[ag_f(i)]
            delta[(q, prof)] = ("rx", i) if (at + af == 3) else "bot"

        q = ("rx", i)
        set_act2(q, d0, 1)
        ranges = [range(1, d[(q, a)] + 1) for a in range(n)]
        for prof in itertools.product(*ranges):
            delta[(q, prof)] = ("qy", i) if prof[d0] == 2 else "bot"

        q = ("qy", i)
        set_act2(q, env, 0)
        ranges = [range(1, d[(q, a)] + 1) for a in range(n)]
        for prof in itertools.product(*ranges):
            delta[(q, prof)] = ("ft", i) if prof[env] == 1 else ("ff", i)

        for tag, ag in [("ft", ag_ty(i)), ("ff", ag_fy(i))]:
            q = (tag, i)
            set_act2(q, ag, -1)
            ranges = [range(1, d[(q, a)] + 1) for a in range(n)]
            for prof in itertools.product(*ranges):
                delta[(q, prof)] = ("ry", i) if prof[ag] == 2 else "bot"

        q = ("ry", i)
        set_act2(q, d0, 1)
        nxt = ("qx", i + 1) if i < k else ("chk", 0)
        ranges = [range(1, d[(q, a)] + 1) for a in range(n)]
        for prof in itertools.product(*ranges):
            delta[(q, prof)] = nxt if prof[d0] == 2 else "bot"

    for l in range(m):
        q = ("chk", l)
        if l < m - 1:
            set_act2(q, env, 0)
            ranges = [range(1, d[(q, a)] + 1) for a in range(n)]
            for prof in itertools.product(*ranges):
                delta[(q, prof)] = ("cl", l, 0) if prof[env] == 1 else ("chk", l + 1)
        else:
            fill_default(q, ("cl", l, 0))

        cl = clauses[l]
        if not cl:
            fill_default(("cl", l, 0), "bot")
        else:
            for s, lit in enumerate(cl):
                q = ("cl", l, s)
                ag = lit_agent(lit)
                set_act2(q, ag, -1)
                nxt = ("cl", l, s + 1) if s + 1 < len(cl) else "bot"
                ranges = [range(1, d[(q, a)] + 1) for a in range(n)]
                for prof in itertools.product(*ranges):
                    delta[(q, prof)] = "win" if prof[ag] == 2 else nxt

    # Check |D(q)| <= 4 everywhere!
    for q in Q:
        prod = 1
        for a in range(n):
            prod *= d[(q, a)]
        assert prod <= 4, f"|D({q})| = {prod} > 4"

    rho = {(mm, q, a): (1,) for mm in ((0,), (1,)) for q in Q for a in range(n)}
    b = tuple(0 if a == d0 else 1 for a in range(n))
    pgs = PGS(Q, n, 1, (1,), pi, d, cost, delta, rho)
    return pgs, A, b, (("qx", 1), (1,))


def main():
    # Suite 0: Zero-float AST audit
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            bad.append(("float", node.lineno))
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow)):
            bad.append((type(node).__name__, getattr(node, "lineno", -1)))
    assert not bad, f"AST_BAD: {bad}"
    print("AST_BAD: []")

    # Suite 1: Example ex:feasible_again (2definitions.tex L485-503)
    Q = [0, 1, 2, 3, 4]
    pi = {0: frozenset({"p"}), 1: frozenset({"p"}), 2: frozenset({"p"}), 3: frozenset(), 4: frozenset()}
    d = {(q, a): 1 for q in Q for a in range(2)}
    d[(0, 0)] = 2
    d[(1, 1)] = 2
    cost = {(q, a, 1): (0,) for q in Q for a in range(2)}
    cost[(0, 0, 2)] = (-1,)
    cost[(1, 1, 2)] = (-1,)
    delta = {
        (0, (1, 1)): 4, (0, (2, 1)): 1,
        (1, (1, 1)): 2, (1, (1, 2)): 3,
        (2, (1, 1)): 2, (3, (1, 1)): 3, (4, (1, 1)): 3,
    }
    rho = {(m, q, a): (1,) for m in ((0,), (1,), (2,)) for q in Q for a in range(2)}
    pgs_ex = PGS(Q, 2, 1, (2,), pi, d, cost, delta, rho)
    phi_ex = ("next", frozenset({0, 1}), (10, 10),
              ("always", frozenset({0}), (10, 10), ("prop", "p")))
    sat_ex = eval_formula(pgs_ex, phi_ex)
    assert (0, (1,)) in sat_ex
    assert (0, (2,)) not in sat_ex
    assert (0, (0,)) not in sat_ex
    print("SUITE 1 PASS: Example ex:feasible_again (<q0,<1>>|=psi, <q0,<2>>|/=, <q0,<0>>|/=)")

    # Suite 2: Lemma 1 (Until depth collapse H_{K-1} == converged limit & upward closure)
    rng = random.Random(13074479)
    checked_u = 0
    for idx in range(100):
        r = 1 if idx < 75 else 2
        m0 = (rng.randint(1, 2),) if r == 1 else (1, 1)
        n = rng.randint(2, 3)
        pgs = random_pgs(rng, n, r, m0)
        A = frozenset(range(rng.randint(1, n)))
        b0 = tuple((INF if rng.randrange(4) == 0 else rng.randint(0, 5)) for _ in range(n))
        sat1 = frozenset(c for c in pgs.C if rng.randrange(100) < 70)
        sat2 = frozenset(c for c in pgs.C if "p" in pgs.pi[c[0]])
        lim = compute_H_converged(pgs, A, sat1, sat2, b0)
        K = len(pgs.C)
        h_km1 = compute_H(pgs, A, sat1, sat2, b0, K - 1)[-1]
        assert h_km1 == lim[b0], f"Until mismatch idx={idx}: K={K}, h={h_km1}, lim={lim[b0]}"
        for b1 in lim:
            for b2 in lim:
                if b_le(b1, b2):
                    assert lim[b1].issubset(lim[b2])
        checked_u += 1
    print(f"SUITE 2 PASS: Lemma 1 Until collapse H_{{K-1}}==limit & upward closure ({checked_u}/100 random PGS)")

    # Suite 3: Lemma 2 (Always paying-step collapse P_K == converged limit & upward closure)
    checked_a = 0
    for idx in range(100):
        r = 1 if idx < 75 else 2
        m0 = (rng.randint(1, 2),) if r == 1 else (1, 1)
        n = rng.randint(2, 3)
        pgs = random_pgs(rng, n, r, m0)
        A = frozenset(range(rng.randint(1, n)))
        b0 = tuple((INF if rng.randrange(4) == 0 else rng.randint(0, 5)) for _ in range(n))
        sat = frozenset(c for c in pgs.C if rng.randrange(100) < 75)
        lim, reach = compute_P_converged(pgs, A, sat, b0)
        K = len(pgs.C)
        lvls, _ = compute_P_all(pgs, A, sat, b0, K)
        assert lvls[K][b0] == lim[b0], f"Always mismatch idx={idx}: K={K}, pK={lvls[K][b0]}, lim={lim[b0]}"
        for b1 in reach:
            for b2 in reach:
                if b_le(b1, b2):
                    assert lim[b1].issubset(lim[b2])
        checked_a += 1
    print(f"SUITE 3 PASS: Lemma 2 Always collapse P_K==limit & upward closure ({checked_a}/100 random PGS)")

    # Suite 4: Section 2 QBF -> PRBATL(r=1, M=1, rho=1, $ in {0,1}, |D(q)|<=4)
    crafted = [
        (1, [[("x", 1, True), ("y", 1, True)], [("x", 1, False), ("y", 1, False)]]),  # False
        (1, [[("x", 1, True), ("x", 1, False)]]),  # True (tautology)
        (1, [[("y", 1, True)], [("y", 1, False)]]),  # False
        (1, [[]]),  # False (empty clause)
        (2, [[("x", 1, True), ("y", 1, False), ("x", 2, True)],
             [("x", 1, True), ("y", 1, True), ("x", 2, False)],
             [("y", 2, True), ("x", 2, False), ("x", 2, True)]]),  # True
        (2, [[("x", 1, True), ("y", 1, True)], [("x", 1, False), ("y", 1, False)],
             [("x", 2, True), ("y", 2, True)]]),  # False
    ]
    all_lits_1 = [("x", 1, True), ("x", 1, False), ("y", 1, True), ("y", 1, False)]
    all_lits_2 = all_lits_1 + [("x", 2, True), ("x", 2, False), ("y", 2, True), ("y", 2, False)]
    cases = list(crafted)
    for _ in range(18):
        m = rng.randint(1, 4)
        cases.append((1, [rng.sample(all_lits_1, rng.randint(1, 2)) for _ in range(m)]))
    for _ in range(12):
        m = rng.randint(1, 4)
        cases.append((2, [rng.sample(all_lits_2, rng.randint(1, 3)) for _ in range(m)]))

    nt = nf = 0
    for k, cls in cases:
        qbf_val = eval_qbf(k, cls)
        pgs, A, b, c0 = qbf_to_prbatl(k, cls)
        phi = ("until", A, b, ("true",), ("prop", "p"))
        prb_val = c0 in eval_formula(pgs, phi)
        assert prb_val == qbf_val, f"QBF mismatch k={k}, cls={cls}: qbf={qbf_val}, prb={prb_val}"
        if qbf_val:
            nt += 1
        else:
            nf += 1
    print(f"SUITE 4 PASS: QBF -> PRBATL(r=1,M=1,rho=1,$ in {{0,1}},|D|<=4) exact ({len(cases)}/{len(cases)}, T={nt}, F={nf})")
    print("PASS")


if __name__ == "__main__":
    main()
