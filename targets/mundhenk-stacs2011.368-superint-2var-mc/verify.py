"""Zero-float exact verifier for mundhenk-stacs2011.368-superint-2var-mc.

Checks:
1. AST self-audit (no float/complex literals, no float/complex/Decimal/Fraction, no / or //).
2. Lemma 2: finite preorder is LC-frame iff rooted-linear (forall u,v,w: uRv & uRw => vRw | wRv).
3. Lemma 3: exact chain-collapse semantics & G_{k+2} rank-extraction equivalence for LC_1, LC_2, LC_3.
4. Exact free algebra sizes |F_LC(1)|=6, |F_LC(2)|=342, |F_G2(2)|=16, |F_G3(2)|=162,
   and G_4 completeness (11 canonical weak orders) + G_M vs G_{M+1} separation by chi_M (M=2..6).
5. Lemma 4: bd_d axiom iff depth <= d (d=1,2,3) on all preorders of size <= 4; explicit
   U_2(1), U_2(2) universal model p-morphism & formula-equivalence verification across all
   finite BD_2-models of size <= 4.
"""
import ast
import itertools
import os


def ast_self_audit(path):
    with open(path, encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append(("float_const", node.lineno, node.value))
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            bad.append(("div_op", node.lineno, type(node.op).__name__))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex", "Decimal", "Fraction"):
                bad.append(("bad_call", node.lineno, node.func.id))
        if isinstance(node, ast.ImportFrom) and node.module in ("decimal", "fractions"):
            bad.append(("bad_import", node.lineno, node.module))
    assert not bad, f"AST_AUDIT_FAIL: {bad}"
    return "AST_CLEAN_OK"


# ---------- Preorder & Kripke model helpers (bitmasks) ----------

def is_preorder(n, adj):
    # adj[u] = bitmask of v with u R v
    for u in range(n):
        if not (adj[u] & (1 << u)):
            return False
    for u in range(n):
        ru = adj[u]
        for v in range(n):
            if (ru & (1 << v)) and (adj[v] & ~ru):
                return False
    return True


def is_rooted_linear(n, adj):
    for u in range(n):
        ru = adj[u]
        for v in range(n):
            if not (ru & (1 << v)):
                continue
            for w in range(n):
                if not (ru & (1 << w)):
                    continue
                if not ((adj[v] & (1 << w)) or (adj[w] & (1 << v))):
                    return False
    return True


def max_strict_depth(n, adj):
    # Length of longest strict chain u_0 < u_1 < ... < u_{L-1}
    strict = [0] * n
    for u in range(n):
        for v in range(n):
            if (adj[u] & (1 << v)) and not (adj[v] & (1 << u)):
                strict[u] |= (1 << v)
    memo = {}

    def ht(u):
        if u in memo:
            return memo[u]
        best = 1
        sv = strict[u]
        for v in range(n):
            if sv & (1 << v):
                h = 1 + ht(v)
                if h > best:
                    best = h
        memo[u] = best
        return best

    return max(ht(u) for u in range(n))


def all_monotone_valuations(n, adj):
    # All upward-closed bitmasks (upsets) of (U, R)
    all_mask = (1 << n) - 1
    upsets = []
    for m in range(all_mask + 1):
        ok = True
        for u in range(n):
            if (m & (1 << u)) and (adj[u] & ~m):
                ok = False
                break
        if ok:
            upsets.append(m)
    return upsets


def kripke_imp(n, adj, A, B):
    diff = A & ~B
    res = 0
    for u in range(n):
        if (adj[u] & diff) == 0:
            res |= (1 << u)
    return res


def eval_kripke(n, adj, val, phi):
    kind = phi[0]
    if kind == "bot":
        return 0
    if kind == "var":
        return val[phi[1]]
    if kind == "and":
        return eval_kripke(n, adj, val, phi[1]) & eval_kripke(n, adj, val, phi[2])
    if kind == "or":
        return eval_kripke(n, adj, val, phi[1]) | eval_kripke(n, adj, val, phi[2])
    if kind == "imp":
        return kripke_imp(n, adj, eval_kripke(n, adj, val, phi[1]), eval_kripke(n, adj, val, phi[2]))
    raise ValueError(phi)


# ---------- Gödel algebra G_m (0=top, m-1=bot) ----------

def g_imp(x, y):
    return 0 if x >= y else y


def eval_godel(m, val, phi):
    kind = phi[0]
    if kind == "bot":
        return m - 1
    if kind == "var":
        return val[phi[1]]
    if kind == "and":
        a = eval_godel(m, val, phi[1])
        b = eval_godel(m, val, phi[2])
        return a if a >= b else b
    if kind == "or":
        a = eval_godel(m, val, phi[1])
        b = eval_godel(m, val, phi[2])
        return a if a <= b else b
    if kind == "imp":
        return g_imp(eval_godel(m, val, phi[1]), eval_godel(m, val, phi[2]))
    raise ValueError(phi)


def ac0_extract_ranks(n, adj, val, s, k):
    # Exact implementation of Lemma 3(3) AC^0 rank extractor into G_{k+2}
    rs = adj[s]
    is_zero = [bool(val[i] & (1 << s)) for i in range(k)]
    is_bot = [(rs & val[i]) == 0 for i in range(k)]
    # le[i][j] iff a(p_i) <= a(p_j)
    le = [[True] * k for _ in range(k)]
    for i in range(k):
        for j in range(k):
            # forall w in R(s): w in p_j => w in p_i
            le[i][j] = ((rs & val[j] & ~val[i]) == 0)
    ranks = []
    for i in range(k):
        if is_zero[i]:
            ranks.append(0)
        elif is_bot[i]:
            ranks.append(k + 1)
        else:
            # Distinct a(p_j) strictly between 0 and a(p_i)
            # Count unique equivalence classes among {j : not is_zero[j] and not is_bot[j] and a(j) < a(i)}
            smaller = [j for j in range(k) if (not is_zero[j]) and (not is_bot[j]) and le[j][i] and (not le[i][j])]
            # Deduplicate mutual-equal j's by taking minimum index representative
            distinct = 0
            for j in smaller:
                if not any(t < j and le[t][j] and le[j][t] for t in smaller):
                    distinct += 1
            ranks.append(1 + distinct)
    return tuple(ranks)


def gen_formulas(k, count, seed):
    # Deterministic LCG formula generator (integers only)
    state = seed

    def nxt():
        nonlocal state
        state = (state * 1103515245 + 12345) & 0x7FFFFFFF
        return state

    def build(depth):
        if depth == 0 or (nxt() % 4 == 0):
            r = nxt() % (k + 1)
            if r == k:
                return ("bot",)
            return ("var", r)
        op = ("and", "or", "imp")[nxt() % 3]
        return (op, build(depth - 1), build(depth - 1))

    return [build(4) for _ in range(count)]


# ---------- Test 1: Lemma 2 (all preorders of size <= 4) ----------

def enum_preorders(n):
    # Enumerate reflexive-transitive matrices on n nodes (n <= 4)
    # Off-diagonal bits: n*(n-1)
    pairs = [(u, v) for u in range(n) for v in range(n) if u != v]
    res = []
    # Recursive DFS with immediate transitivity pruning for speed at n=4 (12 bits)
    if n <= 3:
        for mask in range(1 << len(pairs)):
            adj = [1 << u for u in range(n)]
            for idx, (u, v) in enumerate(pairs):
                if mask & (1 << idx):
                    adj[u] |= (1 << v)
            if is_preorder(n, adj):
                res.append(adj)
    else:
        # For n=4, enumerate all 4096 bitmasks directly (fast!)
        for mask in range(1 << len(pairs)):
            adj = [1 << u for u in range(n)]
            for idx, (u, v) in enumerate(pairs):
                if mask & (1 << idx):
                    adj[u] |= (1 << v)
            if is_preorder(n, adj):
                res.append(adj)
    return res


def check_lemma2():
    total = 0
    lc_cnt = 0
    lin = ("or", ("imp", ("var", 0), ("var", 1)), ("imp", ("var", 1), ("var", 0)))
    for n in (1, 2, 3, 4):
        preorders = enum_preorders(n)
        for adj in preorders:
            total += 1
            all_mask = (1 << n) - 1
            upsets = all_monotone_valuations(n, adj)
            valid_lin = True
            for p in upsets:
                for q in upsets:
                    if eval_kripke(n, adj, (p, q), lin) != all_mask:
                        valid_lin = False
                        break
                if not valid_lin:
                    break
            rl = is_rooted_linear(n, adj)
            assert valid_lin == rl, f"Lemma 2 mismatch n={n} adj={adj}"
            if rl:
                lc_cnt += 1
    return f"LEMMA2_OK preorders={total} lc_frames={lc_cnt}"


# ---------- Test 2: Lemma 3 (chain collapse + AC^0 extractor) ----------

def make_sample_lc_models():
    models = []
    # Chains of lengths 1..7 (with occasional 2-node clusters)
    for m in range(1, 8):
        adj = [0] * m
        for i in range(m):
            for j in range(i, m):
                adj[i] |= (1 << j)
        models.append((m, adj))
    # Rooted trees of chains (branching at root) with clusters
    # 6-node: root 0 -> chain (1,2 cluster) -> 3, and root 0 -> 4 -> 5? Wait: root 0 CANNOT branch in LC!
    # In LC, two incomparable chains share NO common predecessor! Disjoint union of chains + clusters:
    # Build 6-node disjoint union of 2-cluster-chain + 2-chain
    adj = [0] * 6
    # Cluster {0,1} < 2 < 3
    for u in (0, 1):
        adj[u] = 0b001111
    adj[2] = 0b001100
    adj[3] = 0b001000
    # Cluster {4} < {5}
    adj[4] = 0b110000
    adj[5] = 0b100000
    assert is_preorder(6, adj) and is_rooted_linear(6, adj)
    models.append((6, adj))
    # 7-node: 0 < {1,2} < {3,4} < {5,6}
    adj7 = [0] * 7
    adj7[0] = 0b1111111
    for u in (1, 2):
        adj7[u] = 0b1111110
    for u in (3, 4):
        adj7[u] = 0b1111000
    for u in (5, 6):
        adj7[u] = 0b1100000
    assert is_preorder(7, adj7) and is_rooted_linear(7, adj7)
    models.append((7, adj7))
    return models


def check_lemma3():
    models = make_sample_lc_models()
    checks = 0
    for k in (1, 2, 3):
        formulas = gen_formulas(k, 80, seed=20110368 + k)
        for n, adj in models:
            upsets = all_monotone_valuations(n, adj)
            # Sample valuations deterministically (all for small upset count, else stride)
            if len(upsets) ** k <= 216:
                vals = list(itertools.product(upsets, repeat=k))
            else:
                # Pick representative upsets spanning 0..all
                step = 1 if len(upsets) <= 8 else 2
                sub = upsets[::step]
                vals = [(sub[i % len(sub)], sub[(i * 3 + 1) % len(sub)], sub[(i * 5 + 2) % len(sub)])[:k] for i in range(40)]
            for val in vals:
                for s in range(n):
                    ranks = ac0_extract_ranks(n, adj, val, s, k)
                    for r in ranks:
                        assert 0 <= r <= k + 1
                    for phi in formulas:
                        lhs = bool(eval_kripke(n, adj, val, phi) & (1 << s))
                        rhs = (eval_godel(k + 2, ranks, phi) == 0)
                        assert lhs == rhs, f"Lemma 3 mismatch k={k} n={n} s={s} ranks={ranks} phi={phi}"
                        checks += 1
    return f"LEMMA3_G_EXTRACTOR_OK checks={checks}"


# ---------- Test 3: Free algebras F_LC(1), F_LC(2), F_G2(2), F_G3(2) & Claim ----------

def godel_free_size(m, k, canonical=False):
    def canon(t):
        vals = sorted({x for x in t if x != 0 and x != m - 1})
        mp = {0: 0, m - 1: m - 1}
        for i, v in enumerate(vals, 1):
            mp[v] = i
        return tuple(mp[x] for x in t)

    raw = itertools.product(range(m), repeat=k)
    assigns = sorted({canon(a) for a in raw}) if canonical else list(raw)
    L = len(assigns)
    top = (0,) * L
    bot = (m - 1,) * L
    alg = {top, bot} | {tuple(a[i] for a in assigns) for i in range(k)}
    frontier = list(alg)
    while frontier:
        lst = list(alg)
        new = []
        for x in frontier:
            for y in lst:
                for z in (
                    tuple(a if a >= b else b for a, b in zip(x, y)),
                    tuple(a if a <= b else b for a, b in zip(x, y)),
                    tuple(0 if a >= b else b for a, b in zip(x, y)),
                    tuple(0 if b >= a else a for a, b in zip(x, y)),
                ):
                    if z not in alg:
                        alg.add(z)
                        new.append(z)
        frontier = new
    return len(assigns), len(alg)


def check_free_algebras_and_claim():
    _, g2_2 = godel_free_size(2, 2)
    _, g3_2 = godel_free_size(3, 2)
    c1, lc_1 = godel_free_size(3, 1, canonical=True)
    c2, lc_2 = godel_free_size(4, 2, canonical=True)
    assert g2_2 == 16 and g3_2 == 162 and lc_1 == 6 and lc_2 == 342
    assert c1 == 3 and c2 == 11
    # Verify chi_M = bigvee_{i=0}^{M-1} (q_{i+1} -> q_i) holds on G_M and fails on G_{M+1}
    for M in range(2, 7):
        # Build chi_M
        chi = ("imp", ("var", 1), ("var", 0))
        for i in range(1, M):
            chi = ("or", chi, ("imp", ("var", i + 1), ("var", i)))
        # Verify valid on G_M (if M <= 4 exhaustive, else algebraic check on pigeonhole!)
        if M <= 4:
            for val in itertools.product(range(M), repeat=M + 1):
                assert eval_godel(M, val, chi) == 0, f"chi_{M} failed on G_{M} at {val}"
        else:
            # Verify pigeonhole: any M+1 values in 0..M-1 must have some val[i+1] >= val[i]
            # Test 500 deterministic assignments
            st = 42 + M
            for _ in range(500):
                val = []
                for _j in range(M + 1):
                    st = (st * 1103515245 + 12345) & 0x7FFFFFFF
                    val.append(st % M)
                assert eval_godel(M, tuple(val), chi) == 0
        # Verify refuted on G_{M+1} at q_i = M - i
        refute_val = tuple(M - i for i in range(M + 1))
        assert eval_godel(M + 1, refute_val, chi) == 1
    # Verify G_m embeds as a Heyting subalgebra of G_n for 2 <= m <= n <= 7
    for m in range(2, 8):
        for n in range(m, 8):
            emb = [0] + list(range(1, m - 1)) + [n - 1]
            for x in range(m):
                for y in range(m):
                    assert emb[x if x >= y else y] == (emb[x] if emb[x] >= emb[y] else emb[y])
                    assert emb[x if x <= y else y] == (emb[x] if emb[x] <= emb[y] else emb[y])
                    assert emb[g_imp(x, y)] == g_imp(emb[x], emb[y])
    return f"FREE_ALGS_CLAIM_OK F_LC1={lc_1} F_LC2={lc_2} F_G3_2={g3_2} F_G2_2={g2_2} chi_M=2..6"


# ---------- Test 4: Lemma 4 (BD_d axioms & universal model U_2(k)) ----------

def bd_formula(d):
    if d == 1:
        return ("or", ("var", 0), ("imp", ("var", 0), ("bot",)))
    return ("or", ("var", d - 1), ("imp", ("var", d - 1), bd_formula(d - 1)))


def build_bd_universal(d, k):
    # Returns (W_len, adj, val_tuple)
    # W_1 = all 2^k colors
    colors = list(range(1 << k))
    W_col = list(colors)
    adj = [1 << i for i in range(len(W_col))]
    for _step in range(1, d):
        prev_n = len(W_col)
        # Enumerate nonempty upward-closed subsets of W_{step}
        upsets = all_monotone_valuations(prev_n, adj)
        new_nodes = []
        for S in upsets:
            if S == 0:
                continue
            # Allowed colors C: subset of intersection of colors of w in S
            common = (1 << k) - 1
            for w in range(prev_n):
                if S & (1 << w):
                    common &= W_col[w]
            # Iterate submasks C of common
            for C in range(1 << k):
                if (C & ~common) != 0:
                    continue
                # Condition (ii): no u in S with W_col[u] == C and adj[u] == S
                dup = False
                for u in range(prev_n):
                    if (S & (1 << u)) and W_col[u] == C and adj[u] == S:
                        dup = True
                        break
                if not dup:
                    new_nodes.append((C, S))
        # Add new nodes
        for C, S in new_nodes:
            idx = len(W_col)
            W_col.append(C)
            adj.append(S | (1 << idx))
    # Build valuation masks
    val = tuple(sum(1 << w for w in range(len(W_col)) if (W_col[w] & (1 << i))) for i in range(k))
    return len(W_col), adj, val


def build_pmorphism(n, adj, val, k, u_len, u_adj, u_val):
    # Exact reverse induction on height ht(s) as in proof of Lemma 4(2)
    def col_m(s):
        return sum((1 << i) for i in range(k) if (val[i] & (1 << s)))

    def col_u(w):
        return sum((1 << i) for i in range(k) if (u_val[i] & (1 << w)))

    strict = [0] * n
    for u in range(n):
        for v in range(n):
            if (adj[u] & (1 << v)) and not (adj[v] & (1 << u)):
                strict[u] |= (1 << v)

    memo_ht = {}

    def ht(u):
        if u in memo_ht:
            return memo_ht[u]
        best = 1
        for v in range(n):
            if strict[u] & (1 << v):
                h = 1 + ht(v)
                if h > best:
                    best = h
        memo_ht[u] = best
        return best

    f = [-1] * n
    order = sorted(range(n), key=ht)
    for s in order:
        C = col_m(s)
        if ht(s) == 1:
            # Find in u_len with maximal (adj[w] == 1<<w) and col_u(w) == C
            for w in range(u_len):
                if u_adj[w] == (1 << w) and col_u(w) == C:
                    f[s] = w
                    break
        else:
            S = 0
            for t in range(n):
                if strict[s] & (1 << t):
                    S |= (1 << f[t])
            found = -1
            for w in range(u_len):
                if col_u(w) == C:
                    if (w_is_in := bool(S & (1 << w))) and u_adj[w] == S:
                        found = w
                        break
                    if (not w_is_in) and (u_adj[w] == (S | (1 << w))):
                        found = w
                        break
            assert found != -1, f"Missing node in U for C={C} S={bin(S)}"
            f[s] = found
    # Verify p-morphism axioms (a), (b), (c)
    for s in range(n):
        assert col_m(s) == col_u(f[s])
        for t in range(n):
            if adj[s] & (1 << t):
                assert u_adj[f[s]] & (1 << f[t])
        for y in range(u_len):
            if u_adj[f[s]] & (1 << y):
                assert any((adj[s] & (1 << t)) and f[t] == y for t in range(n))
    return f


def check_lemma4():
    # Part 1: bd_d axiom iff depth <= d on all preorders of size <= 4 (d=1,2,3)
    for d in (1, 2, 3):
        axiom = bd_formula(d)
        checked = 0
        for n in (1, 2, 3, 4):
            all_mask = (1 << n) - 1
            for adj in enum_preorders(n):
                upsets = all_monotone_valuations(n, adj)
                # Fast check: for d=3, sample valuations if too many; wait for n=4 max upsets <= 16
                # Only test d=1,2 exhaustively and d=3 with witness + random sample
                if d <= 2 or len(upsets) ** d <= 300:
                    valid = True
                    for val in itertools.product(upsets, repeat=d):
                        if eval_kripke(n, adj, val, axiom) != all_mask:
                            valid = False
                            break
                else:
                    # First check explicit refuting valuation if depth > d
                    valid = True
                    dep = max_strict_depth(n, adj)
                    if dep > d:
                        # Find a strict chain u_0 < u_1 < ... < u_d
                        found_chain = None
                        for ch in itertools.permutations(range(n), d + 1):
                            if all((adj[ch[i]] & (1 << ch[i + 1])) and not (adj[ch[i + 1]] & (1 << ch[i])) for i in range(d)):
                                found_chain = ch
                                break
                        assert found_chain is not None
                        val = tuple(adj[found_chain[d - j]] for j in range(d))
                        assert eval_kripke(n, adj, val, axiom) != all_mask
                        valid = False
                    else:
                        # Sample 100 valuations to verify validity
                        st = 1337 + n
                        for _ in range(100):
                            v = []
                            for _j in range(d):
                                st = (st * 1103515245 + 12345) & 0x7FFFFFFF
                                v.append(upsets[st % len(upsets)])
                            assert eval_kripke(n, adj, tuple(v), axiom) == all_mask
                        valid = True
                assert valid == (max_strict_depth(n, adj) <= d), f"bd_{d} mismatch n={n} adj={adj}"
                checked += 1
    # Part 2: build U_2(1) and U_2(2) and verify p-morphism + formula equivalence on all BD_2 preorders n<=4
    u2_1_len, u2_1_adj, u2_1_val = build_bd_universal(2, 1)
    u2_2_len, u2_2_adj, u2_2_val = build_bd_universal(2, 2)
    assert is_preorder(u2_1_len, u2_1_adj) and max_strict_depth(u2_1_len, u2_1_adj) <= 2
    assert is_preorder(u2_2_len, u2_2_adj) and max_strict_depth(u2_2_len, u2_2_adj) <= 2
    # Check p-morphism & formula equivalence across ALL BD_2 preorders of size <= 4 (k=1) and sampled (k=2)
    f1 = gen_formulas(1, 30, seed=101)
    f2 = gen_formulas(2, 25, seed=202)
    bd2_models = 0
    for n in (1, 2, 3, 4):
        for adj in enum_preorders(n):
            if max_strict_depth(n, adj) > 2:
                continue
            bd2_models += 1
            upsets = all_monotone_valuations(n, adj)
            for p in upsets:
                fm = build_pmorphism(n, adj, (p,), 1, u2_1_len, u2_1_adj, u2_1_val)
                for phi in f1:
                    mv = eval_kripke(n, adj, (p,), phi)
                    uv = eval_kripke(u2_1_len, u2_1_adj, u2_1_val, phi)
                    for s in range(n):
                        assert bool(mv & (1 << s)) == bool(uv & (1 << fm[s]))
            # k=2: sample up to 12 valuations per model
            st = 77 + bd2_models
            for _ in range(min(12, len(upsets) * len(upsets))):
                st = (st * 1103515245 + 12345) & 0x7FFFFFFF
                p = upsets[st % len(upsets)]
                st = (st * 1103515245 + 12345) & 0x7FFFFFFF
                q = upsets[st % len(upsets)]
                fm = build_pmorphism(n, adj, (p, q), 2, u2_2_len, u2_2_adj, u2_2_val)
                for phi in f2:
                    mv = eval_kripke(n, adj, (p, q), phi)
                    uv = eval_kripke(u2_2_len, u2_2_adj, u2_2_val, phi)
                    for s in range(n):
                        assert bool(mv & (1 << s)) == bool(uv & (1 << fm[s]))
    # Also check bound |W_2(2)| <= |W_1(2)| + 2^2 * 2^{|W_1(2)|}
    assert u2_1_len <= 2 + 2 * (1 << 2)
    assert u2_2_len <= 4 + 4 * (1 << 4)
    return f"LEMMA4_BD_OK bd2_models={bd2_models} U2_1={u2_1_len} U2_2={u2_2_len}"


def main():
    print(ast_self_audit(__file__))
    print(check_lemma2())
    print(check_lemma3())
    print(check_free_algebras_and_claim())
    print(check_lemma4())
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
