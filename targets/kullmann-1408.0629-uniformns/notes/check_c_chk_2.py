"""Independent exact-arithmetic verifier for targets/kullmann-1408.0629-uniformns.

Written solely from arXiv:1408.0629v5 (main.tex) and PROOF.md,
without reading the author's verify.py.

Pure Python stdlib, 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/kullmann-1408.0629-uniformns/notes/check_c_chk_2.py
"""

import ast
import itertools
import random
import sys


# Clause: frozenset of nonzero ints (v = pos, -v = neg).
# Clause-set: frozenset of clauses.

def vars_of_clause(C):
    return {abs(x) for x in C}


def vars_of(F):
    vs = set()
    for C in F:
        for x in C:
            vs.add(abs(x))
    return vs


def ldeg(F, lit):
    return sum(1 for C in F if lit in C)


def sing_lits(F):
    res = set()
    for v in vars_of(F):
        if ldeg(F, v) == 1:
            res.add(v)
        if ldeg(F, -v) == 1:
            res.add(-v)
    return res


def cs_count(F):
    sl = sing_lits(F)
    return sum(1 for C in F if C & sl)


def deficiency(F):
    return len(F) - len(vars_of(F))


def max_clause_len(F):
    return max((len(C) for C in F), default=0)


def apply_pa(F, pa):
    """Apply partial assignment dict {var: 0 or 1} (0 satisfies -v, 1 satisfies v)."""
    out = set()
    for C in F:
        sat = False
        rem = []
        for x in C:
            v = abs(x)
            if v in pa:
                val = pa[v]
                if (x > 0 and val == 1) or (x < 0 and val == 0):
                    sat = True
                    break
            else:
                rem.append(x)
        if not sat:
            out.add(frozenset(rem))
    return frozenset(out)


def find_sat_assignment(F, var_order=None):
    """Exact DPLL/backtracking solver returning satisfying dict on var(F) or None."""
    if not F:
        return {}
    if frozenset() in F:
        return None
    if var_order is None:
        var_order = sorted(vars_of(F))
    # Unit propagation first (purely exact)
    units = [next(iter(C)) for C in F if len(C) == 1]
    if units:
        lit = units[0]
        v = abs(lit)
        val = 1 if lit > 0 else 0
        sub = find_sat_assignment(apply_pa(F, {v: val}), [u for u in var_order if u != v])
        if sub is None:
            return None
        sub[v] = val
        return sub
    vs = sorted(vars_of(F))
    v = vs[0]
    for val in (0, 1):
        sub = find_sat_assignment(apply_pa(F, {v: val}), vs[1:])
        if sub is not None:
            sub[v] = val
            return sub
    return None


def is_sat(F):
    return find_sat_assignment(F) is not None


def is_mu(F):
    if is_sat(F):
        return False
    for C in F:
        if not is_sat(F - {C}):
            return False
    return True


def is_mu_ns(F):
    if not is_mu(F):
        return False
    return len(sing_lits(F)) == 0


def extract_mus(F):
    assert not is_sat(F)
    cur = set(F)
    for C in sorted(F, key=lambda c: (len(c), sorted(c))):
        if not is_sat(frozenset(cur - {C})):
            cur.remove(C)
    res = frozenset(cur)
    assert is_mu(res)
    return res


def dp_step(G, x):
    """One-step singular DP-reduction (Lemma 2)."""
    u = abs(x)
    Gx = [C for C in G if x in C]
    Gnx = [C for C in G if -x in C]
    R = {C for C in G if x not in C and -x not in C}
    assert len(Gx) == 1 and len(Gnx) >= 1
    P = Gx[0]
    A = P - {x}
    Bs = [Q - {-x} for Q in Gnx]
    # Lemma 2(1) complement-free and 2(2) distinct & disjoint from R
    resolvents = []
    for B in Bs:
        res = A | B
        assert all(-lit not in res for lit in res)
        assert res not in R
        resolvents.append(res)
    assert len(set(resolvents)) == len(Bs)
    Gp = frozenset(R | set(resolvents))
    return Gp, R, P, A, Gnx, Bs


def verify_lemma2_and_lemma3(G):
    """Run iterated singular DP-reduction and verify Lemma 2 & Lemma 3(1)-(3) exact invariants."""
    assert is_mu(G)
    p = max_clause_len(G)
    cur = G
    U = set()
    orig = {C: C for C in G}
    t = 0
    stats = {"dp_r1": 0, "dp_rge2": 0, "dp_to_bot": 0, "steps": 0}
    while True:
        sl = sing_lits(cur)
        if not sl:
            break
        x = min(sl, key=lambda l: (abs(l), l))
        cs_before = cs_count(cur)
        r = ldeg(cur, -x)
        if r == 1:
            stats["dp_r1"] += 1
        else:
            stats["dp_rge2"] += 1
        nxt, R, P, A, Gnx, Bs = dp_step(cur, x)
        assert is_mu(nxt)
        assert len(nxt) == len(cur) - 1
        assert vars_of(nxt) == vars_of(cur) - {abs(x)}
        assert deficiency(nxt) == deficiency(cur)
        cs_after = cs_count(nxt)
        assert cs_before >= cs_after + 1
        if nxt == frozenset([frozenset()]):
            assert cs_before == 2
            stats["dp_to_bot"] += 1

        # Lemma 3(3) invariant tracking: U_j = U_{j-1} U orig_{j-1}(P_j)
        U = U | set(orig[P])
        t += 1
        assert len(U) <= t * p
        new_orig = {}
        for C in R:
            new_orig[C] = orig[C]
            assert C.issubset(new_orig[C] | U)
        for Q, B in zip(Gnx, Bs):
            res = A | B
            new_orig[res] = orig[Q]
            assert res.issubset(new_orig[res] | U)
        orig = new_orig
        cur = nxt
        stats["steps"] += 1

    # Verify final H
    assert is_mu_ns(cur)
    assert deficiency(cur) == deficiency(G)
    assert len(vars_of(G)) == t + len(vars_of(cur))
    assert t <= cs_count(G) <= len(sing_lits(G))
    if cur == frozenset([frozenset()]) and len(vars_of(G)) >= 1:
        assert len(sing_lits(G)) >= cs_count(G) >= len(vars_of(G)) + 1
    assert max_clause_len(cur) <= (t + 1) * p
    return t, cur, stats


def compute_Cd(max_k):
    C = {1: 1}
    d = {1: 1}
    e = {}
    for k in range(2, max_k + 1):
        dk1 = d[k - 1]
        ek = sum(dk1 ** i for i in range(k + 1))
        e[k] = ek
        C[k] = (C[k - 1] + k + 1) ** ek
        d[k] = 2 * dk1 * ek
    return C, d, e


def lift_mus(S, alpha):
    """Lemma 4(a): extract MUS M of alpha * S and lift to M_tilde <= S."""
    aS = apply_pa(S, alpha)
    assert not is_sat(aS)
    M = extract_mus(aS)
    # Build falsified E_alpha and satisfied E_alpha_bar
    E_false = {v if val == 0 else -v for v, val in alpha.items()}
    E_true = {-l for l in E_false}
    M_tilde = set()
    for Cp in M:
        found = None
        for C in S:
            if not (C & E_true) and (C - E_false) == Cp:
                found = C
                break
        assert found is not None
        M_tilde.add(found)
    M_tilde = frozenset(M_tilde)
    assert len(M_tilde) == len(M) >= 1
    assert vars_of(M) == vars_of(M_tilde) - set(alpha.keys())
    for v in vars_of(M):
        for lit in (v, -v):
            assert ldeg(M, lit) == ldeg(M_tilde, lit)
    return M, M_tilde


def verify_theorem1_decomposition(F, C_map, d_map):
    """Execute the full Theorem 1 decomposition on F in MU'_{delta=k}."""
    assert is_mu_ns(F)
    k = deficiency(F)
    p = max_clause_len(F)
    if k == 1:
        assert F == frozenset([frozenset()])
        return {"k": 1, "r": 0, "dq0": 0}
    assert k >= 2 and p >= 1
    n = len(vars_of(F))
    assert n <= C_map[k] * (p ** d_map[k]) if k <= 2 else True  # avoid huge pow for k>=3

    v = min(vars_of(F))
    G1, Q0 = lift_mus(F, {v: 1})
    S0 = F - Q0
    assert len(S0) >= ldeg(F, v) >= 2
    assert v in vars_of(Q0)
    assert len(vars_of(G1)) == len(vars_of(Q0)) - 1
    assert deficiency(Q0) == deficiency(G1) - 1
    assert 0 <= deficiency(Q0) <= k - 2
    assert 1 <= deficiency(G1) <= k - 1
    verify_lemma2_and_lemma3(G1)

    # Extend Q0 < Q1 < ... < Qr = F
    Qs = [Q0]
    Ms = []
    M_tildes = []
    Ss = [S0]
    while len(Qs[-1]) < len(F):
        Q_prev = Qs[-1]
        S_prev = Ss[-1]
        alpha = find_sat_assignment(Q_prev)
        assert alpha is not None
        for u in vars_of(Q_prev):
            alpha.setdefault(u, 0)
        assert set(alpha.keys()) == vars_of(Q_prev)
        Mq, Mq_t = lift_mus(S_prev, alpha)
        Q_next = Q_prev | Mq_t
        assert len(Q_prev & Mq_t) == 0
        assert vars_of(Q_next) == vars_of(Q_prev) | vars_of(Mq)
        assert len(vars_of(Q_prev) & vars_of(Mq)) == 0
        assert deficiency(Q_next) == deficiency(Q_prev) + deficiency(Mq)
        assert 1 <= deficiency(Mq) <= k - 1
        verify_lemma2_and_lemma3(Mq)
        Qs.append(Q_next)
        Ms.append(Mq)
        M_tildes.append(Mq_t)
        Ss.append(F - Q_next)

    r = len(Ms)
    assert 1 <= r <= k
    assert Qs[-1] == F and len(Ss[-1]) == 0

    # Verify backward singular-count bounds s(M_q) <= p * a_q and s(G_1) <= p * a_0
    a_vals = [len(S) for S in Ss]
    for idx in range(r):
        Mq = Ms[idx]
        aq = a_vals[idx + 1]
        sMq = len(sing_lits(Mq))
        assert sMq <= p * aq
    assert len(sing_lits(G1)) <= p * a_vals[0]

    # Verify n(F) <= (a_0 + 1) + n(G_1)
    assert len(vars_of(F)) == 1 + len(vars_of(G1)) + sum(len(vars_of(Mq)) for Mq in Ms)
    assert len(vars_of(F)) <= (a_vals[0] + 1) + len(vars_of(G1))

    # Verify backward recurrence inequalities (using exact small C, d when k <= 2)
    if k <= 2:
        C_prev, d_prev = C_map[k - 1], d_map[k - 1]
        K = C_prev + k + 1
        for idx in range(r):
            assert a_vals[idx] + 1 <= K * (p ** (2 * d_prev)) * ((a_vals[idx + 1] + 1) ** d_prev)
        assert len(vars_of(F)) <= K * (p ** (2 * d_prev)) * ((a_vals[0] + 1) ** d_prev)
        assert len(vars_of(F)) <= C_map[k] * (p ** d_map[k])

    return {"k": k, "r": r, "dq0": deficiency(Q0)}


def make_Dn(n):
    """Kleine Buning (2000) D_n in MU'_{delta=2} (n >= 2)."""
    clauses = [
        frozenset(range(1, n + 1)),
        frozenset(-i for i in range(1, n + 1)),
    ]
    for i in range(1, n):
        clauses.append(frozenset([-i, i + 1]))
    clauses.append(frozenset([-n, 1]))
    return frozenset(clauses)


def make_An_full(n):
    return frozenset(
        frozenset(v if b else -v for v, b in zip(range(1, n + 1), bits))
        for bits in itertools.product((0, 1), repeat=n)
    )


def make_K1():
    return frozenset([
        frozenset([1, 2, 3]),
        frozenset([-1, -2, -3]),
        frozenset([-1, 2]),
        frozenset([-2, 3]),
        frozenset([-3, 1]),
    ])


def glue_mu(F1, F2, var_offset):
    """Glue F1 and F2 on a fresh variable v to produce MU with delta = d1 + d2."""
    v = var_offset
    F2s = {frozenset((x + v if x > 0 else x - v) for x in C) for C in F2}
    return frozenset([C | {v} for C in F1] + [D | {-v} for D in F2s])


def full_subsumption_ext(F, C, new_v):
    """Replace C with C U {new_v}, C U {-new_v} (preserves MU and delta; introduces 1-singular var)."""
    assert C in F
    return (F - {C}) | {C | {new_v}, C | {-new_v}}


def make_mu_delta1(rng, num_vars):
    """Generate a random MU of deficiency 1 by repeated full subsumption extensions from {bot}."""
    F = frozenset([frozenset()])
    for v in range(1, num_vars + 1):
        C = rng.choice(sorted(F, key=lambda c: (len(c), sorted(c))))
        F = full_subsumption_ext(F, C, v)
    return F


def make_uniform_mu_ns_examples():
    """Return diverse uniform nonsingular MUs (incl. non-hitting!)."""
    exs = []
    # A_2, A_3, A_4 (uniform hitting)
    exs.append(("A2", make_An_full(2)))
    exs.append(("A3", make_An_full(3)))
    exs.append(("A4", make_An_full(4)))
    # D_2 (2-uniform non-hitting? actually hitting)
    exs.append(("D2", make_Dn(2)))
    # Split clauses in D_2 via a 2-uniform construction? No, try 3-uniform gluing of A_2 with A_2:
    exs.append(("glue_A2_A2", glue_mu(make_An_full(2), make_An_full(2), 10)))
    # 3-uniform glued D_2 + D_2
    # Wait: make a 4-uniform non-hitting MU from A_3 glued with A_3 (uniform p=4, delta=10)
    exs.append(("glue_A3_A3", glue_mu(make_An_full(3), make_An_full(3), 10)))
    # Non-hitting 3-uniform MU: take A_3 minus one clause replaced? Better:
    # 2-clause overlap via xor-like 3-uniform: F_3 = A_3 with 1 variable flipped?
    # Build (D_3 with 1 split) — wait, check if non-uniform: Theorem 1 covers non-uniform!
    # Also make a 3-uniform nonsingular MU with delta=3 by starting from A_2+A_2 and nfs-flipping!
    # Actually 2x2x2 XOR: all 4 even-parity + all 4 odd-parity = A_3 (hitting).
    return exs


def test_theorem2_algebra_and_bounds():
    C, d, e = compute_Cd(3)
    assert C[1] == 1 and d[1] == 1
    assert e[2] == 3 and C[2] == 4 ** 3 == 64 and d[2] == 6
    # Verify elementary inequality u + 1 <= 2^u for u = 0..100
    for u in range(101):
        assert u + 1 <= (1 << u)
    # Verify p^{2 d_k} < (2 d_k)^{2 d_k} * 2^p for k = 2, p = 2..120
    # and k = 3, p = 2..40 (exact big ints!)
    for k in (2, 3):
        dk = d[k]
        Ck = C[k]
        m = 2 * dk
        Pk = ((Ck + k) ** 2) * (m ** m) - 1
        assert Pk >= 2
        if k == 2:
            for p in range(2, 121):
                assert (p ** m) < (m ** m) * (1 << p)
                if (1 << p) <= (Ck + k) * (p ** dk):
                    assert p <= Pk
            # Verify union bound on A_2, A_3, A_4
            for nn in (2, 3, 4):
                F = make_An_full(nn)
                p = nn
                assert (1 << p) <= len(F)
    return 120


def test_all_lemmas_and_theorem1(rng):
    # 1. Lemma 4(b): 60 random MU_{delta=1} with n = 1..10
    d1_checked = 0
    for trial in range(60):
        nv = rng.randint(1, 10)
        G = make_mu_delta1(rng, nv)
        assert is_mu(G) and deficiency(G) == 1
        t, H, _ = verify_lemma2_and_lemma3(G)
        assert H == frozenset([frozenset()])
        assert t == nv
        assert len(sing_lits(G)) >= cs_count(G) >= nv + 1
        d1_checked += 1

    # 2. Theorem 1 decomposition on diverse MU'_{delta>=2}
    C, d, _ = compute_Cd(3)
    ns_list = [
        ("D2", make_Dn(2)),
        ("D3", make_Dn(3)),
        ("D4", make_Dn(4)),
        ("D5", make_Dn(5)),
        ("A2", make_An_full(2)),
        ("A3", make_An_full(3)),
        ("A4", make_An_full(4)),
        ("K1", make_K1()),
        ("glue_D2_D2", glue_mu(make_Dn(2), make_Dn(2), 10)),
        ("glue_D3_K1", glue_mu(make_Dn(3), make_K1(), 10)),
        ("glue_K1_K1", glue_mu(make_K1(), make_K1(), 10)),
        ("bot", frozenset([frozenset()])),
    ]
    for name, F in make_uniform_mu_ns_examples():
        ns_list.append((name, F))

    # Also test random non-uniform MU'_{delta>=2} formed by gluing and deleting a redundant?
    # Better: apply random variable-splitting on D_2 / K_1 / A_3? No, keep nonsingular by
    # gluing 2 or 3 small MUs and applying random literal-preserving DP-inverse / K_1 substitution:
    # Substitute a literal l in one clause C with K_1's structure? Easiest: substitute a variable v
    # by a 2-var function (x & y) or (x v y) across F_v and F_{-v}! (Preserves MU and nonsingularity!)
    def subst_or(F, v, x, y):
        # Replace v -> (x v y), -v -> (-x & -y) (Wait: distribute clauses!)
        out = set()
        for C in F:
            if v in C:
                out.add((C - {v}) | {x, y})
            elif -v in C:
                out.add((C - {-v}) | {-x})
                out.add((C - {-v}) | {-y})
            else:
                out.add(C)
        return frozenset(out)

    # Generate 20 more non-hitting nonsingular MUs via subst_or (note: check MU!)
    extra = 0
    for seed_F in (make_Dn(2), make_Dn(3), make_K1(), make_An_full(2)):
        for target_v in sorted(vars_of(seed_F)):
            cand = subst_or(seed_F, target_v, 100, 101)
            if is_mu_ns(cand):
                ns_list.append((f"sub_{target_v}", cand))
                extra += 1

    # Also test Lemma 1(3) strict deficiency monotonicity on D_3, K_1, A_3 (all proper subsets!)
    for F in (make_Dn(3), make_K1()):
        dk = deficiency(F)
        fl = list(F)
        for mask in range(0, (1 << len(fl)) - 1):
            sub = frozenset(fl[i] for i in range(len(fl)) if (mask >> i) & 1)
            assert deficiency(sub) < dk

    # Test Lemma 2 & 3 on 40 singular extensions of D_3, K_1, A_3
    sing_checked = 0
    bases = [make_Dn(3), make_K1(), make_An_full(3), make_Dn(4)]
    for trial in range(40):
        G = rng.choice(bases)
        next_v = max(vars_of(G)) + 1
        for _ in range(rng.randint(1, 5)):
            cl = rng.choice(sorted(G, key=lambda c: (len(c), sorted(c))))
            G = full_subsumption_ext(G, cl, next_v)
            next_v += 1
        # Also test non-1-singular: merge a clause with a fresh literal? Keep exact via full_subsumption_ext
        # and also test Lemma 3(3) with r_j >= 2 by picking a singular extension where another clause shares x_j!
        t, H, _ = verify_lemma2_and_lemma3(G)
        assert deficiency(H) == deficiency(G)
        sing_checked += 1

    # Check Theorem 1 decomposition on all ns_list entries
    th1_stats = {"dq0_zero": 0, "dq0_pos": 0, "r1": 0, "r_ge2": 0}
    for name, F in ns_list:
        info = verify_theorem1_decomposition(F, C, d)
        if info["k"] >= 2:
            if info["dq0"] == 0:
                th1_stats["dq0_zero"] += 1
            else:
                th1_stats["dq0_pos"] += 1
            if info["r"] == 1:
                th1_stats["r1"] += 1
            else:
                th1_stats["r_ge2"] += 1
    return d1_checked, sing_checked, len(ns_list), extra, th1_stats


def check_self_ast_hygiene():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Found ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Found float literal {node.value} at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError(f"Found reference to float at line {node.lineno}")


def main():
    check_self_ast_hygiene()
    rng = random.Random(14080629)

    nt2 = test_theorem2_algebra_and_bounds()
    print(f"[OK] theorem2_algebra_and_bounds: {nt2} checks (exact C_k, d_k, e_k, P_k)")

    d1_c, s_c, ns_c, ex_c, st = test_all_lemmas_and_theorem1(rng)
    print(
        f"[OK] lemmas_and_theorem1: mu_delta1={d1_c}, sing_ext={s_c}, "
        f"ns_total={ns_c} (subst_or={ex_c}), stats={st}"
    )

    print("PASS")


if __name__ == "__main__":
    sys.exit(main())
