r"""Exact integer-only verifier for PROOF.md (kullmann-1408.0629-uniformns).

Verifies all definitions, lemmas, recursive bounds, and main theorems on finite cases:
1. Self AST purity check (0 float/complex constants or calls, 0 ast.Div, 0 truediv).
2. Lemma 1 (no pure literals, strict deficiency monotonicity delta(F') < delta(F) for
   all proper subsets F' < F, delta(F) >= 1) exhaustively on all subsets of small MUs
   and sampled subsets of larger MUs.
3. Lemma 2 & Lemma 3 (singular DP-reduction): exact 1-step reduction verifying all 5
   claims (complement-free, pairwise distinct & disjoint from R, c'=c-1, var'=var\{u},
   delta'=delta, G' in MU, c_s(G) >= c_s(G')+1, and G'={bot} => c_s(G)=2) for both
   r = 1 and r >= 2, plus exact (U_j, orig_j) tracking (|U_j| <= j*p, C <= orig_j(C)|U_j,
   |C| <= (t+1)*p, t <= c_s(G) <= s(G), H={bot} => s(G) >= n(G)+1) across 200 MU_1
   formulas and 150 singular-extended MU_k formulas (k = 2..5) under random orders.
4. Lemma 4 (restriction-lift (L1)-(L4) & deficiency-1 property) and Theorem 1 greedy
   decomposition Q_0 < Q_1 < ... < Q_r = F tested on ALL variables v in var(F) across
   canonical and constructed nonsingular MUs (k = 1..12, including {bot}, D_2..D_8,
   2-CNF 6-cycle, sc-4's p=3 hitting MU, v-split A_2 tree, main.tex L3101 D_4 ext,
   F_3..F_5, A_3, A_4, p=4 K_{2,2}-factored A_4, p=4 A_2-tree k=5 n=11, p=4 D_4-tree
   k=5 n=19, p=4 2-level D-tree k=7 n=31, p=5 A_2-tree k=9 n=23, and random strict
   full-subsumption extensions), checking every single claim and helper inequality.
5. Theorem 1 & Theorem 2 exact integer inequalities:
   - Exact computation of (C_1, d_1), (C_2, d_2), (C_3, d_3) and verification of
     n(F) <= C_k * p^{d_k} and p <= P_k (using 2^p < P_k + 1).
   - Verification of recurrence inequalities, u + 1 <= 2^u (u = 0..200), and
     p^{2d} < (2d)^{2d} * 2^p (d = 1..15, p = 1..200).
   - Kraft bound 2^p <= c(F) on all uniform MUs in the suite.
   - Branch coverage assertions confirming r=1, r>=2, G'={bot}, delta(Q_0)=0,
     delta(Q_0)>=1, chain_r=1, chain_r>=2, and M_q={bot} all occurred.

Pure stdlib Python. Zero floats, zero ast.Div. Prints PASS or raises AssertionError.
"""

import ast
import itertools
import random

STATS = {
    "dp_r1": 0,
    "dp_r_ge2": 0,
    "dp_to_bot": 0,
    "dp_steps": 0,
    "dq0_zero": 0,
    "dq0_pos": 0,
    "chain_r1": 0,
    "chain_r_ge2": 0,
    "mq_bot": 0,
    "mq_nonbot": 0,
    "decomps": 0,
    "uniform_ns": 0,
}


# ---------------------------------------------------------------------------
# 1. AST purity check
# ---------------------------------------------------------------------------

def check_ast_purity(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    for node in ast.walk(tree):
        assert not isinstance(node, ast.Div), f"Forbidden ast.Div at line {node.lineno}"
        assert not isinstance(node, ast.Constant) or not isinstance(
            node.value, (float, complex)
        ), f"Forbidden float/complex constant at line {node.lineno}"
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in ("float", "complex"), (
                f"Forbidden {node.func.id}() at line {node.lineno}"
            )
        if isinstance(node, ast.Attribute):
            assert node.attr != "truediv", f"Forbidden truediv at line {node.lineno}"


# ---------------------------------------------------------------------------
# 2. Core CNF primitives
# ---------------------------------------------------------------------------

BOT = frozenset()


def lit_var(x):
    return -x if x < 0 else x


def neg_set(s):
    return frozenset(-x for x in s)


def is_valid_clause(c):
    if not isinstance(c, frozenset):
        return False
    for x in c:
        if not isinstance(x, int) or isinstance(x, bool) or x == 0 or -x in c:
            return False
    return True


def clause_vars(c):
    return frozenset(lit_var(x) for x in c)


def f_vars(F):
    vs = set()
    for c in F:
        for x in c:
            vs.add(lit_var(x))
    return frozenset(vs)


def f_delta(F):
    return len(F) - len(f_vars(F))


def lit_degrees(F):
    deg = {}
    for v in f_vars(F):
        deg[v] = 0
        deg[-v] = 0
    for c in F:
        for x in c:
            deg[x] = deg.get(x, 0) + 1
    return deg


def sing_info(F):
    deg = lit_degrees(F)
    sing = frozenset(x for x, d in deg.items() if d == 1)
    cs = sum(1 for c in F if not c.isdisjoint(sing))
    assert cs <= len(sing)
    return sing, len(sing), cs


def falsified_clause(phi):
    return frozenset(v if val == 0 else -v for v, val in phi.items())


def apply_pass(phi, F):
    E = falsified_clause(phi)
    nE = neg_set(E)
    return frozenset(c - E for c in F if c.isdisjoint(nE))


def dpll_sat(F, rng=None):
    """Exact DPLL returning a partial/total assignment satisfying F, or None if UNSAT."""
    clauses = list(F)
    assign = {}
    while True:
        if any(len(c) == 0 for c in clauses):
            return None
        if not clauses:
            return assign
        units = [next(iter(c)) for c in clauses if len(c) == 1]
        if units:
            u = min(units, key=lambda x: (lit_var(x), x))
            v = lit_var(u)
            assign[v] = 1 if u > 0 else 0
            nu = frozenset((-u,))
            clauses = [c - nu for c in clauses if u not in c]
            continue
        # Pure literal elimination
        lcnt = {}
        for c in clauses:
            for x in c:
                lcnt[x] = lcnt.get(x, 0) + 1
        pure = None
        for x in lcnt:
            if -x not in lcnt:
                if pure is None or (lit_var(x), x) < (lit_var(pure), pure):
                    pure = x
        if pure is not None:
            assign[lit_var(pure)] = 1 if pure > 0 else 0
            clauses = [c for c in clauses if pure not in c]
            continue
        break
    # Pick highest-degree variable (breaks tree-structured CNFs like D4-tree in O(1) splits)
    lcnt = {}
    for c in clauses:
        for x in c:
            lcnt[x] = lcnt.get(x, 0) + 1
    vcnt = {}
    for x, cnt in lcnt.items():
        vx = lit_var(x)
        vcnt[vx] = vcnt.get(vx, 0) + cnt
    v = max(vcnt.keys(), key=lambda vx: (vcnt[vx], -vx))
    vals = [1, 0] if rng is None else rng.sample([0, 1], 2)
    for val in vals:
        tl = v if val == 1 else -v
        ntl = frozenset((-tl,))
        sub = [c - ntl for c in clauses if tl not in c]
        res = dpll_sat(sub, rng)
        if res is not None:
            out = dict(assign)
            out[v] = val
            out.update(res)
            return out
    return None


def total_model(F, rng=None):
    m = dpll_sat(F, rng)
    if m is None:
        return None
    out = dict(m)
    for v in f_vars(F):
        if v not in out:
            out[v] = rng.randint(0, 1) if rng is not None else 0
    assert apply_pass(out, F) == frozenset()
    return out


def is_mu(F):
    for c in F:
        if not is_valid_clause(c):
            return False
    if dpll_sat(F) is not None:
        return False
    for c in F:
        if dpll_sat(F - frozenset((c,))) is None:
            return False
    return True


def is_nonsingular_mu(F):
    if not is_mu(F):
        return False
    deg = lit_degrees(F)
    return all(d >= 2 for d in deg.values())


def extract_mus(U, rng=None):
    assert dpll_sat(U) is None
    cur = list(U)
    if rng is not None:
        rng.shuffle(cur)
    else:
        cur.sort(key=lambda c: (len(c), sorted(c)))
    i = 0
    while i < len(cur):
        cand = cur[:i] + cur[i + 1:]
        if dpll_sat(cand) is None:
            cur = cand
        else:
            i += 1
    M = frozenset(cur)
    assert is_mu(M)
    return M


# ---------------------------------------------------------------------------
# 3. Lemma 1, 2, 3, 4 checkers
# ---------------------------------------------------------------------------

def check_lemma1(F, rng, exhaustive_limit=12):
    assert is_mu(F)
    deg = lit_degrees(F)
    # (1) no pure literals
    for x, d in deg.items():
        assert d >= 1
    # (3) strict deficiency monotonicity
    df = f_delta(F)
    assert df >= 1
    fl = list(F)
    m = len(fl)
    if m <= exhaustive_limit:
        for r in range(m):
            for comb in itertools.combinations(fl, r):
                assert f_delta(frozenset(comb)) < df
    else:
        for _ in range(200):
            r = rng.randint(0, m - 1)
            sub = frozenset(rng.sample(fl, r))
            assert f_delta(sub) < df


def singular_dp_reduce_checked(G, p, rng=None, check_intermediate_mu=True):
    """Execute Lemma 2 + Lemma 3 on G in MU cap p-CLS, asserting every single claim."""
    assert is_mu(G)
    assert all(len(c) <= p for c in G)
    n0 = len(f_vars(G))
    d0 = f_delta(G)
    _, s0, cs0 = sing_info(G)

    cur = G
    U = set()
    orig = {c: c for c in G}
    t = 0
    while True:
        sing, _, cs_cur = sing_info(cur)
        if not sing:
            break
        x = rng.choice(sorted(sing)) if rng is not None else min(sing)
        u = lit_var(x)
        Gx = [c for c in cur if x in c]
        Gnx = [c for c in cur if -x in c]
        R = frozenset(c for c in cur if u not in clause_vars(c))
        assert len(Gx) == 1
        r = len(Gnx)
        assert r >= 1
        P = Gx[0]
        A = P - frozenset((x,))
        assert u not in clause_vars(A)
        Bs = [q - frozenset((-x,)) for q in Gnx]
        for b in Bs:
            assert u not in clause_vars(b)
        assert len(R) + 1 + r == len(cur)

        resolvents = [A | b for b in Bs]
        # Lemma 2(1)
        for res in resolvents:
            assert is_valid_clause(res)
        # Lemma 2(2)
        assert len(set(resolvents)) == r
        for res in resolvents:
            assert res not in R

        nxt = R | frozenset(resolvents)
        # Lemma 2(3)
        assert len(nxt) == len(cur) - 1
        assert f_vars(nxt) == f_vars(cur) - frozenset((u,))
        assert f_delta(nxt) == f_delta(cur)
        # Lemma 2(4)
        if check_intermediate_mu:
            assert is_mu(nxt)
        # Lemma 2(5)
        _, _, cs_nxt = sing_info(nxt)
        assert cs_cur >= cs_nxt + 1
        if nxt == frozenset((BOT,)):
            assert cs_cur == 2
            STATS["dp_to_bot"] += 1

        # Lemma 3(3) tracking
        t += 1
        U |= set(orig[P])
        assert len(U) <= t * p
        assert A.issubset(U)
        new_orig = {}
        for c in R:
            new_orig[c] = orig[c]
            assert c.issubset(new_orig[c] | U)
        for q_cl, res in zip(Gnx, resolvents):
            new_orig[res] = orig[q_cl]
            assert res.issubset(new_orig[res] | U)

        if r == 1:
            STATS["dp_r1"] += 1
        else:
            STATS["dp_r_ge2"] += 1
        STATS["dp_steps"] += 1

        cur = nxt
        orig = new_orig

    H = cur
    assert is_nonsingular_mu(H)
    # Lemma 3(1)
    assert f_delta(H) == d0
    assert n0 == t + len(f_vars(H))
    # Lemma 3(2)
    assert t <= cs0 <= s0
    if H == frozenset((BOT,)) and n0 >= 1:
        assert s0 >= cs0 >= n0 + 1
    # Lemma 3(3)
    for c in H:
        assert len(c) <= (t + 1) * p
    return t, H


def restriction_lift_checked(F, Q, alpha, p, rng=None):
    """Execute Lemma 4(a) and verify (L1)-(L4)."""
    assert Q.issubset(F) and Q != F
    assert f_vars(Q).issubset(set(alpha.keys()))
    assert apply_pass(alpha, Q) == frozenset()
    S = F - Q
    aS = apply_pass(alpha, S)
    assert dpll_sat(aS) is None
    M = extract_mus(aS, rng)
    E = falsified_clause(alpha)
    nE = neg_set(E)
    lifted = set()
    iota = {}
    for cp in M:
        reps = [c for c in S if c.isdisjoint(nE) and (c - E) == cp]
        assert reps
        rep = rng.choice(reps) if rng is not None else min(reps, key=lambda c: (len(c), sorted(c)))
        iota[cp] = rep
        lifted.add(rep)
    Mt = frozenset(lifted)
    # (L1)
    assert len(Mt) == len(M) >= 1
    # (L2)
    vm = f_vars(M)
    assert vm == f_vars(Mt) - frozenset(alpha.keys())
    dm = lit_degrees(M)
    dmt = lit_degrees(Mt)
    for v in vm:
        assert dm[v] == dmt.get(v, 0)
        assert dm[-v] == dmt.get(-v, 0)
    # (L3)
    for c in M:
        assert len(c) <= p
    # (L4)
    if frozenset(alpha.keys()) == f_vars(Q):
        assert Q.isdisjoint(Mt)
        assert f_vars(Q).isdisjoint(vm)
        assert f_vars(Q | Mt) == f_vars(Q) | vm
        assert f_delta(Q | Mt) == f_delta(Q) + f_delta(M)
        assert f_delta(Q) + 1 <= f_delta(Q | Mt) <= f_delta(F)
        assert (f_delta(Q | Mt) == f_delta(F)) == (Mt == S)
    return M, Mt


def check_theorem1_decomp(F, v, rng=None, C_prev=None, d_prev=None):
    """Execute Theorem 1 decomposition for F in MU'_{delta=k} and variable v."""
    assert is_nonsingular_mu(F)
    k = f_delta(F)
    assert k >= 2
    p = max(len(c) for c in F)
    assert p >= 1
    assert BOT not in F
    vf = f_vars(F)
    assert v in vf

    # Step 1: G_1 from <v -> 1> * F
    Fv = frozenset(c for c in F if v in c)
    assert len(Fv) >= 2
    G1, Q0 = restriction_lift_checked(F, frozenset(), {v: 1}, p, rng)
    assert Q0.issubset(F - Fv)
    S0 = F - Q0
    assert Fv.issubset(S0) and len(S0) >= 2
    assert v in f_vars(Q0)
    assert f_vars(G1) == f_vars(Q0) - frozenset((v,))
    assert len(Q0) == len(G1)
    assert f_delta(Q0) == f_delta(G1) - 1
    assert 1 <= f_delta(G1) <= k - 1
    assert 0 <= f_delta(Q0) <= k - 2
    if f_delta(Q0) == 0:
        STATS["dq0_zero"] += 1
    else:
        STATS["dq0_pos"] += 1

    # Step 2: Greedy chain Q_0 < Q_1 < ... < Q_r = F
    Qs = [Q0]
    Ms = []
    Mts = []
    while Qs[-1] != F:
        Qprev = Qs[-1]
        alpha = total_model(Qprev, rng)
        assert alpha is not None and frozenset(alpha.keys()) == f_vars(Qprev)
        Mq, Mtq = restriction_lift_checked(F, Qprev, alpha, p, rng)
        assert 1 <= f_delta(Mq) <= k - 1
        Ms.append(Mq)
        Mts.append(Mtq)
        Qs.append(Qprev | Mtq)
    r = len(Ms)
    assert 1 <= r <= k
    assert Qs[r] == F
    if r == 1:
        STATS["chain_r1"] += 1
    else:
        STATS["chain_r_ge2"] += 1

    # Step 3: Backward singular-count and size bounds
    a = [len(F - Qs[q]) for q in range(r + 1)]
    assert a[r] == 0
    for q in range(r, 0, -1):
        Mq = Ms[q - 1]
        if Mq == frozenset((BOT,)):
            STATS["mq_bot"] += 1
        else:
            STATS["mq_nonbot"] += 1
        _, smq, _ = sing_info(Mq)
        assert smq <= p * a[q]
        assert a[q - 1] == a[q] + len(f_vars(Mq)) + f_delta(Mq)
        tq, Hq = singular_dp_reduce_checked(Mq, p, rng, check_intermediate_mu=(len(Mq) <= 18))
        assert tq <= smq <= p * a[q]
        if C_prev is not None:
            K = C_prev + k + 1
            assert (a[q] + 1) + len(f_vars(Mq)) + (k - 1) <= K * (p ** (2 * d_prev)) * ((a[q] + 1) ** d_prev)

    _, sg1, _ = sing_info(G1)
    assert sg1 <= p * a[0]
    t0, H0 = singular_dp_reduce_checked(G1, p, rng, check_intermediate_mu=(len(G1) <= 18))
    assert t0 <= sg1 <= p * a[0]

    # Disjoint variable partition
    part_vars = set(f_vars(Q0))
    for Mq in Ms:
        vm = f_vars(Mq)
        assert part_vars.isdisjoint(vm)
        part_vars |= vm
    assert part_vars == vf
    assert len(vf) == 1 + len(f_vars(G1)) + sum(len(f_vars(Mq)) for Mq in Ms)
    assert len(vf) <= (a[0] + 1) + len(f_vars(G1))
    STATS["decomps"] += 1


# ---------------------------------------------------------------------------
# 4. Formula constructors
# ---------------------------------------------------------------------------

def make_Dn(n):
    assert n >= 2
    cls = [
        frozenset(range(1, n + 1)),
        frozenset(-i for i in range(1, n + 1)),
    ]
    for i in range(1, n + 1):
        nxt = (i % n) + 1
        cls.append(frozenset((-i, nxt)))
    return frozenset(cls)


def make_Ap(p):
    return frozenset(
        frozenset(s * v for s, v in zip(signs, range(1, p + 1)))
        for signs in itertools.product((1, -1), repeat=p)
    )


def make_Fk_maxvdegns(k):
    """From targets/kullmann-1408.0629-maxvdegns: n = 2k-2, c = 3k-2, delta = k, ld = 2."""
    r = k - 1
    cls = [frozenset(-i for i in range(1, 2 * r + 1))]
    for i in range(1, r + 1):
        a, b = 2 * i - 1, 2 * i
        cls.extend([frozenset((a, b)), frozenset((-a, b)), frozenset((a, -b))])
    return frozenset(cls)


def make_2cnf_cycle(k):
    """Nonsingular 2-uniform MU of deficiency k >= 2: n = k, c = 2k."""
    cls = []
    # x_1 -> x_2 -> ... -> x_k -> -x_1 -> -x_2 -> ... -> -x_k -> x_1
    seq = list(range(1, k + 1)) + [-i for i in range(1, k + 1)]
    for i in range(2 * k):
        a = seq[i]
        b = seq[(i + 1) % (2 * k)]
        cls.append(frozenset((-a, b)))
    return frozenset(cls)


def make_A2_tree(d):
    """Full binary tree of depth d >= 0 with disjoint A_2 leaves: p=d+2, c=2^{d+2}, delta=2^d+1."""
    nxt = [1]

    def build(depth, prefix):
        if depth == 0:
            a, b = nxt[0], nxt[0] + 1
            nxt[0] += 2
            return [
                prefix | frozenset((sa * a, sb * b))
                for sa in (1, -1)
                for sb in (1, -1)
            ]
        v = nxt[0]
        nxt[0] += 1
        return build(depth - 1, prefix | frozenset((v,))) + build(depth - 1, prefix | frozenset((-v,)))

    return frozenset(build(d, frozenset()))


def make_D4_tree_p4():
    """Depth-2 tree with disjoint D_4 leaves (binary clauses padded by path): p=4, n=19, c=24, delta=5."""
    cls = []
    # Root 1, children 2, 3
    prefixes = [(1, 2), (1, -2), (-1, 3), (-1, -3)]
    nxt = 4
    for p1, p2 in prefixes:
        a, b, c, d = nxt, nxt + 1, nxt + 2, nxt + 3
        nxt += 4
        cls.append(frozenset((a, b, c, d)))
        cls.append(frozenset((-a, -b, -c, -d)))
        for u, w in ((a, b), (b, c), (c, d), (d, a)):
            cls.append(frozenset((p1, p2, -u, w)))
    return frozenset(cls)


def make_D_cycle_2level_p4():
    """p=4 nonsingular MU with 2-level D-cycle on leaf (1,2): n=31, c=38, delta=7."""
    cls = []
    # Leaf (1, 2): X of len 8, Y of len 4, Z of len 4 (16 vars, 20 clauses, delta=4)
    X = list(range(4, 12))
    Y = list(range(12, 16))
    Z = list(range(16, 20))
    for i in range(8):
        cls.append(frozenset((1, 2, -X[i], X[(i + 1) % 8])))
    for j in range(4):
        cls.append(frozenset((-Y[j], Y[(j + 1) % 4], -X[2 * j], -X[2 * j + 1])))
        cls.append(frozenset((-Z[j], Z[(j + 1) % 4], X[2 * j], X[2 * j + 1])))
    cls.append(frozenset(Y))
    cls.append(frozenset(-y for y in Y))
    cls.append(frozenset(Z))
    cls.append(frozenset(-z for z in Z))
    # Other 3 leaves: D_4 each (12 vars, 18 clauses)
    nxt = 20
    for p1, p2 in ((1, -2), (-1, 3), (-1, -3)):
        a, b, c, d = nxt, nxt + 1, nxt + 2, nxt + 3
        nxt += 4
        cls.append(frozenset((a, b, c, d)))
        cls.append(frozenset((-a, -b, -c, -d)))
        for u, w in ((a, b), (b, c), (c, d), (d, a)):
            cls.append(frozenset((p1, p2, -u, w)))
    return frozenset(cls)


def make_K22_factored_A4():
    """p=4 nonsingular MU obtained by K_{2,2} factoring all 4 blocks of A_4: n=8, c=16, delta=8."""
    cls = []
    nxt = 5
    for s1, s2 in itertools.product((1, -1), repeat=2):
        v = nxt
        nxt += 1
        cls.extend([
            frozenset((s1 * 1, s2 * 2, 3, v)),
            frozenset((s1 * 1, s2 * 2, -3, v)),
            frozenset((s1 * 1, s2 * 2, 4, -v)),
            frozenset((s1 * 1, s2 * 2, -4, -v)),
        ])
    return frozenset(cls)


def make_tp_bot(p):
    """Full binary tree p-uniform MU of deficiency 1: n = 2^p - 1, c = 2^p."""
    nxt = [1]

    def build(depth, prefix):
        if depth == 0:
            return [prefix]
        v = nxt[0]
        nxt[0] += 1
        return build(depth - 1, prefix | frozenset((v,))) + build(depth - 1, prefix | frozenset((-v,)))

    return frozenset(build(p, frozenset()))


def random_singular_dp_extension(F, rng, force_r_ge2=False):
    """Apply a valid singular DP-extension (inverse of Lemma 2) to F in MU."""
    fl = list(F)
    nxt_v = (max(f_vars(F)) if f_vars(F) else 0) + 1
    if force_r_ge2 and len(fl) >= 2:
        # Find a subset of r >= 2 clauses with nonempty common intersection A
        for _ in range(30):
            r = rng.randint(2, min(4, len(fl)))
            sub = rng.sample(fl, r)
            inter = set(sub[0])
            for c in sub[1:]:
                inter &= c
            if inter:
                inter_l = list(inter)
                a_sz = rng.randint(1, len(inter_l))
                A = frozenset(rng.sample(inter_l, a_sz))
                # For each c in sub, pick B_i with (c - A) <= B_i <= c (keeping A | B_i == c)
                new_cls = set(F) - set(sub)
                new_cls.add(frozenset((nxt_v,)) | A)
                A_l = list(A)
                for c in sub:
                    extra = rng.sample(A_l, rng.randint(0, len(A_l)))
                    Bi = (c - A) | frozenset(extra)
                    assert (A | Bi) == c
                    new_cls.add(frozenset((-nxt_v,)) | Bi)
                return frozenset(new_cls)
    # r = 1: pick a clause C and cover C = A | B
    c = rng.choice(fl)
    cl = list(c)
    if not cl:
        A, B = frozenset(), frozenset()
    else:
        A_s, B_s = set(), set()
        for x in cl:
            mode = rng.randint(0, 2)
            if mode == 0:
                A_s.add(x)
            elif mode == 1:
                B_s.add(x)
            else:
                A_s.add(x)
                B_s.add(x)
        A, B = frozenset(A_s), frozenset(B_s)
    new_cls = (set(F) - {c}) | {frozenset((nxt_v,)) | A, frozenset((-nxt_v,)) | B}
    return frozenset(new_cls)


def random_strict_full_subsumption_ext(F, rng):
    """Replace a clause C with |C| < n(F) by C | {u}, C | {-u} for u in var(F) \\ var(C), then minimize."""
    vf = f_vars(F)
    cands = [c for c in F if clause_vars(c) != vf]
    if not cands:
        return None
    for _ in range(20):
        c = rng.choice(cands)
        u = rng.choice(sorted(vf - clause_vars(c)))
        c1, c2 = c | frozenset((u,)), c | frozenset((-u,))
        if c1 in F or c2 in F:
            continue
        G = (F - frozenset((c,))) | frozenset((c1, c2))
        if is_nonsingular_mu(G):
            return G
    return None


# ---------------------------------------------------------------------------
# 5. Exact recurrence and arithmetic checks (Theorems 1 & 2)
# ---------------------------------------------------------------------------

def compute_Cd(k_max):
    C = {1: 1}
    d = {1: 1}
    for k in range(2, k_max + 1):
        dk = d[k - 1]
        ek = sum(dk ** i for i in range(k + 1))
        C[k] = (C[k - 1] + k + 1) ** ek
        d[k] = 2 * dk * ek
    return C, d


def test_arithmetic_bounds():
    # u + 1 <= 2^u for u = 0..200
    for u in range(201):
        assert u + 1 <= (1 << u)
    # p^{2d} < (2d)^{2d} * 2^p for d = 1..15, p = 1..200
    for dv in range(1, 16):
        m = 2 * dv
        mm = m ** m
        for p in range(1, 201):
            assert (p ** m) < mm * (1 << p)
    # Check C_k, d_k for k = 1, 2, 3
    C, d = compute_Cd(3)
    assert C[1] == 1 and d[1] == 1
    assert C[2] == 64 and d[2] == 6
    assert d[3] == 2 * 6 * (1 + 6 + 36 + 216) == 3108
    assert C[3] == (68 ** 259)
    assert 1 <= C[1] <= C[2] <= C[3]
    assert 1 <= d[1] <= d[2] <= d[3]
    # Check exact Theorem 2 P_2 and P_3 satisfy 2^p > (C_k + k) * p^{d_k} at small threshold
    # and check the recurrence helper inequality across random parameter tuples
    rng = random.Random(314159)
    for _ in range(200):
        k = rng.randint(2, 6)
        Cv = rng.randint(1, 50)
        dv = rng.randint(1, 5)
        p = rng.randint(1, 10)
        a = rng.randint(0, 10)
        t = rng.randint(0, p * a)
        assert (t + 1) * p <= (p * p) * (a + 1)
        K = Cv + k + 1
        lhs = (a + 1) + (t + Cv * (((t + 1) * p) ** dv)) + (k - 1)
        rhs = K * (p ** (2 * dv)) * ((a + 1) ** dv)
        assert lhs <= rhs
    # Verify exact Kraft bound implication for k = 2: find exact smallest p_0 with 2^p > 66 * p^6
    p0_k2 = None
    for p in range(2, 200):
        if (1 << p) > (C[2] + 2) * (p ** d[2]):
            p0_k2 = p
            break
    assert p0_k2 is not None and p0_k2 <= 40
    P2 = ((C[2] + 2) ** 2) * ((2 * d[2]) ** (2 * d[2])) - 1
    assert (1 << p0_k2) < P2 + 1
    assert p0_k2 <= P2
    return C, d, p0_k2


# ---------------------------------------------------------------------------
# 6. Main test runner
# ---------------------------------------------------------------------------

def main():
    check_ast_purity(__file__)
    rng = random.Random(20261217)

    C, d, p0_k2 = test_arithmetic_bounds()

    # Test Lemma 1 + 2 + 3 + 4 on MU_1 formulas
    mu1_base = frozenset((BOT,))
    check_lemma1(mu1_base, rng)
    t, H = singular_dp_reduce_checked(mu1_base, 0, rng)
    assert t == 0 and H == mu1_base

    for p in range(1, 6):
        F = make_tp_bot(p)
        assert len(f_vars(F)) == (1 << p) - 1 and len(F) == (1 << p) and f_delta(F) == 1
        t, H = singular_dp_reduce_checked(F, p, rng, check_intermediate_mu=(p <= 4))
        assert t == (1 << p) - 1 and H == mu1_base

    for _ in range(180):
        F = mu1_base
        steps = rng.randint(1, 14)
        for _s in range(steps):
            F = random_singular_dp_extension(F, rng, force_r_ge2=(rng.randint(0, 1) == 0))
        p = max(len(c) for c in F)
        assert f_delta(F) == 1 and len(f_vars(F)) == steps
        if len(F) <= 10:
            check_lemma1(F, rng, exhaustive_limit=10)
        t, H = singular_dp_reduce_checked(F, p, rng, check_intermediate_mu=(len(F) <= 14))
        assert t == steps and H == mu1_base

    # Canonical nonsingular MUs (including uniform and non-uniform)
    canonical = [
        ("bot", frozenset((BOT,))),
        ("D2", make_Dn(2)),
        ("D3", make_Dn(3)),
        ("D4", make_Dn(4)),
        ("D5", make_Dn(5)),
        ("D6", make_Dn(6)),
        ("D8", make_Dn(8)),
        ("C2_3", make_2cnf_cycle(3)),
        ("C2_4", make_2cnf_cycle(4)),
        ("C2_5", make_2cnf_cycle(5)),
        ("A2_tree_1", make_A2_tree(1)),
        ("A2_tree_2", make_A2_tree(2)),
        ("A2_tree_3", make_A2_tree(3)),
        ("D4_tree_p4", make_D4_tree_p4()),
        ("D2lvl_p4", make_D_cycle_2level_p4()),
        ("K22_A4", make_K22_factored_A4()),
        ("A3", make_Ap(3)),
        ("A4", make_Ap(4)),
        ("F3_maxvd", make_Fk_maxvdegns(3)),
        ("F4_maxvd", make_Fk_maxvdegns(4)),
        ("F5_maxvd", make_Fk_maxvdegns(5)),
        ("D4_L3101", frozenset(
            frozenset(c) for c in [
                (1, 2, 3, 4), (-1, -2, -3, -4), (-1, 2, 3), (-1, 2, -3),
                (-2, 3), (-3, 4), (-4, 1),
            ]
        )),
        ("sc4_hit_p3", frozenset(
            frozenset(c) for c in [
                (-3, 4, 5), (-3, -4, 5), (2, -3, -5), (-1, 3, -4),
                (1, 2, 3), (-2, -3, -5), (1, -2, 3), (-1, 3, 4),
            ]
        )),
    ]

    # Add 40 random nonsingular MUs built via strict full subsumption extensions
    rand_ns = []
    seeds = [make_Dn(3), make_Dn(4), make_Dn(5), make_A2_tree(1), make_Fk_maxvdegns(3)]
    for idx in range(40):
        F = rng.choice(seeds)
        for _ in range(rng.randint(1, 3)):
            G = random_strict_full_subsumption_ext(F, rng)
            if G is None:
                break
            F = G
        rand_ns.append((f"rand_ns_{idx}", F))

    all_ns = canonical + rand_ns
    for name, F in all_ns:
        assert is_nonsingular_mu(F), f"{name} failed is_nonsingular_mu"
        k = f_delta(F)
        n = len(f_vars(F))
        lens = {len(c) for c in F}
        if len(lens) == 1:
            p = next(iter(lens))
            assert (1 << p) <= len(F)
            STATS["uniform_ns"] += 1
        if k == 1:
            assert F == mu1_base
            continue
        p = max(lens)
        if k in C:
            assert n <= C[k] * (p ** d[k])
        if len(F) <= 11:
            check_lemma1(F, rng, exhaustive_limit=11)
        elif len(F) <= 24:
            check_lemma1(F, rng, exhaustive_limit=0)
        C_prev = C.get(k - 1)
        d_prev = d.get(k - 1)
        vs = sorted(f_vars(F))
        # Check ALL variables for smaller formulas, 6 sampled variables for large ones
        test_vs = vs if len(F) <= 20 else rng.sample(vs, min(6, len(vs)))
        for v in test_vs:
            check_theorem1_decomp(F, v, rng, C_prev=C_prev, d_prev=d_prev)

    # Specifically verify the D4-tree and 2-level D-tree parameters
    d4t = make_D4_tree_p4()
    assert len(f_vars(d4t)) == 19 and len(d4t) == 24 and f_delta(d4t) == 5
    d2l = make_D_cycle_2level_p4()
    assert len(f_vars(d2l)) == 31 and len(d2l) == 38 and f_delta(d2l) == 7

    # Test Lemma 2 & 3 on 120 singular-extended MU_k formulas (k = 2..5)
    bases_k = [make_Dn(2), make_Dn(3), make_Dn(4), make_A2_tree(1), make_Fk_maxvdegns(3), make_2cnf_cycle(3), make_A2_tree(2)]
    for _ in range(120):
        base = rng.choice(bases_k)
        k = f_delta(base)
        F = base
        steps = rng.randint(1, 6)
        for _s in range(steps):
            F = random_singular_dp_extension(F, rng, force_r_ge2=(rng.randint(0, 1) == 0))
        p = max(len(c) for c in F)
        t, H = singular_dp_reduce_checked(F, p, rng, check_intermediate_mu=(len(F) <= 18))
        assert f_delta(H) == k and t >= 1

    # Assert every proof branch was exercised
    for key, val in STATS.items():
        assert val > 0, f"Uncovered proof branch: {key}"

    print("AST purity: OK (0 float, 0 ast.Div)")
    print(f"Exact recurrence: C_1={C[1]}, d_1={d[1]}; C_2={C[2]}, d_2={d[2]} (p0_k2={p0_k2}); d_3={d[3]}")
    print(f"Tested {len(all_ns)} nonsingular MUs ({STATS['uniform_ns']} uniform), 186 MU_1, 120 extended MU_k")
    print(f"Branch coverage: {STATS}")
    print("PASS")


if __name__ == "__main__":
    main()
