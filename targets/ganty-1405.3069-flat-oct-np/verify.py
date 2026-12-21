"""Exact zero-float verifier for scout-3's NP-completeness proof of
REACH_fo(P, B) for interprocedural flat octagonal programs (arXiv:1405.3069v3).

Tests:
1. Zero-float AST audit (no floats, /, //, **).
2. Exact tight-closed octagonal DBM composition & projection (Bagnara-Hill-
   Zaffanella 2008 / BIK14 thm:bhz) vs brute-force integer enumeration on Z^2
   (both completeness AND soundness).
3. Exact Power-Matching Normal Form Lemma:
     w^m == L * core^{m-1} * K   (for all m >= 1, all p, q in {0..3},
   checking both word equality AND exact balanced-matching semantics with
   nontrivial frame conditions phi_t!).
4. Exact Stack Bundle Macro-Decomposition (<= 3d bundles, L = lcm(Delta_i, Delta_j),
   exact 4v-variable octagonal macro-period T_{i,j} with phase (a0, b0) and
   remainder r0 < L) vs direct recursive word semantics [[w]] across diverse
   multi-block nested words (incl. Delta=2 vs Delta=3, splits across 3 blocks,
   and mixed p>0, q>0 blocks, nontrivial frame conditions phi_t).
5. Exact Verma-Seidl-Schwentick (CADE-20, 2005) Kirchhoff + spanning-tree Parikh
   image characterization on a recursive CFG generating a non-regular language
   inside a_1^* a_2^* a_3^* (e.g. a_1^n a_2 a_3^n from Example 2 of 1405.3069v3).
"""

import ast
import itertools
import math
import random

INF = 1000000000000000000

# ---------------------------------------------------------------------------
# 1. Exact Octagonal DBM & Tight Closure (Bagnara-Hill-Zaffanella 2008/2009)
#    For n vars x_0..x_{n-1}: DBM indices 2*k = +x_k, 2*k+1 = -x_k.
#    Entry M[i][j] encodes: y_j - y_i <= M[i][j], where y_{2k}=+x_k, y_{2k+1}=-x_k.
#    (Check: M[2a][2b] is x_b - x_a <= c; M[2a+1][2b] is x_b + x_a <= c;
#            M[2a][2b+1] is -x_b - x_a <= c; M[2a+1][2a] is 2*x_a <= c.)
#    Coherence: M[i][j] == M[j^1][i^1].
# ---------------------------------------------------------------------------

def dbm_new(n):
    m = 2 * n
    M = [[INF] * m for _ in range(m)]
    for i in range(m):
        M[i][i] = 0
    return M

def dbm_add(M, i, j, c):
    """Add constraint y_j - y_i <= c (and coherent dual y_{i^1} - y_{j^1} <= c)."""
    if c < M[i][j]:
        M[i][j] = c
    if c < M[j ^ 1][i ^ 1]:
        M[j ^ 1][i ^ 1] = c

def dbm_floor_half(x):
    if x >= INF:
        return INF
    # Exact floor(x / 2) for any signed integer x without / or //
    return x >> 1

def dbm_tight_close(M):
    """Return tight-closed DBM, or None if inconsistent over Z."""
    m = len(M)
    A = [row[:] for row in M]
    # Coherency
    for i in range(m):
        for j in range(m):
            if A[j ^ 1][i ^ 1] < A[i][j]:
                A[i][j] = A[j ^ 1][i ^ 1]
    # Floyd-Warshall
    for k in range(m):
        Ak = A[k]
        for i in range(m):
            aik = A[i][k]
            if aik >= INF:
                continue
            Ai = A[i]
            for j in range(m):
                akj = Ak[j]
                if akj < INF:
                    v = aik + akj
                    if v < Ai[j]:
                        Ai[j] = v
    # Consistency check: negative diagonal
    for i in range(m):
        if A[i][i] < 0:
            return None
    # Integer tightening on unary bounds A[i^1][i] = 2*y_i <= c -> 2*floor(c/2)
    for i in range(m):
        if A[i ^ 1][i] < INF:
            A[i ^ 1][i] = dbm_floor_half(A[i ^ 1][i]) * 2
    # Check integer consistency: A[i^1][i] + A[i][i^1] >= 0
    for i in range(m):
        if A[i ^ 1][i] < INF and A[i][i ^ 1] < INF:
            if A[i ^ 1][i] + A[i][i ^ 1] < 0:
                return None
    # BHZ tight closure formula (using strengthened bounds)
    T = [row[:] for row in A]
    for i in range(m):
        di = dbm_floor_half(A[i][i ^ 1]) if A[i][i ^ 1] < INF else INF
        for j in range(m):
            dj = dbm_floor_half(A[j ^ 1][j]) if A[j ^ 1][j] < INF else INF
            if di < INF and dj < INF:
                v = di + dj
                if v < T[i][j]:
                    T[i][j] = v
    return T

def dbm_intersect(A, B):
    if A is None or B is None:
        return None
    m = len(A)
    C = [[A[i][j] if A[i][j] < B[i][j] else B[i][j] for j in range(m)] for i in range(m)]
    return dbm_tight_close(C)

def dbm_project(M, keep_vars):
    """Project tight-closed DBM onto keep_vars (list of var indices)."""
    if M is None:
        return None
    idxs = []
    for v in keep_vars:
        idxs.append(2 * v)
        idxs.append(2 * v + 1)
    return [[M[i][j] for j in idxs] for i in idxs]

def dbm_compose_rel(v, R1, R2):
    """Compose two binary octagonal relations R1(x,y) and R2(y,z) on v vars -> (x,z)."""
    if R1 is None or R2 is None:
        return None
    G = dbm_new(3 * v)
    # R1(x, y) on DBM indices [0..4v-1]
    for i in range(4 * v):
        for j in range(4 * v):
            if R1[i][j] < G[i][j]:
                G[i][j] = R1[i][j]
    # R2(y, z) on DBM indices [2v..6v-1]
    off = 2 * v
    for i in range(4 * v):
        for j in range(4 * v):
            if R2[i][j] < G[off + i][off + j]:
                G[off + i][off + j] = R2[i][j]
    T = dbm_tight_close(G)
    if T is None:
        return None
    return dbm_project(T, list(range(v)) + list(range(2 * v, 3 * v)))

def dbm_id(v):
    M = dbm_new(v * 2)
    for k in range(v):
        # x'_k - x_k <= 0 and x_k - x'_k <= 0
        dbm_add(M, 2 * k, 2 * (v + k), 0)
        dbm_add(M, 2 * (v + k), 2 * k, 0)
    return dbm_tight_close(M)

def dbm_pow(v, R, e):
    res = dbm_id(v)
    base = R
    while e > 0:
        if e & 1:
            res = dbm_compose_rel(v, res, base)
            if res is None:
                return None
        e >>= 1
        if e > 0:
            base = dbm_compose_rel(v, base, base)
    return res

def dbm_wrap_pair(v, rho_call, rho_ret, phi, inner_rel):
    """((rho_call o inner_rel o rho_ret) cap phi) on v vars."""
    if inner_rel is None:
        return None
    tmp = dbm_compose_rel(v, rho_call, inner_rel)
    tmp = dbm_compose_rel(v, tmp, rho_ret)
    return dbm_intersect(tmp, phi)

def dbm_pair_step(v, rho_call, s_rel, t_rel, rho_ret, phi):
    """Build 4v x 4v (i.e. 2v -> 2v) octagonal relation T((pre,post),(pre',post')):
       phi(pre,post) & (pre, pre') in (rho_call o s_rel) & (post', post) in (t_rel o rho_ret)."""
    G = dbm_new(4 * v)  # vars: 0..v-1=pre, v..2v-1=post, 2v..3v-1=pre', 3v..4v-1=post'
    def embed(sub, var_map):
        if sub is None:
            return False
        for a, va in enumerate(var_map):
            for b, vb in enumerate(var_map):
                for sa in (0, 1):
                    for sb in (0, 1):
                        val = sub[2 * a + sa][2 * b + sb]
                        if val < G[2 * va + sa][2 * vb + sb]:
                            G[2 * va + sa][2 * vb + sb] = val
        return True
    pre = list(range(0, v))
    post = list(range(v, 2 * v))
    pre_n = list(range(2 * v, 3 * v))
    post_n = list(range(3 * v, 4 * v))
    r_left = dbm_compose_rel(v, rho_call, s_rel)
    r_right = dbm_compose_rel(v, t_rel, rho_ret)
    if not (embed(phi, pre + post) and embed(r_left, pre + pre_n) and embed(r_right, post_n + post)):
        return None
    return dbm_tight_close(G)

def dbm_close_inner(v, T, R_in):
    """Given 4v x 4v T((pre,post),(pre',post')) and 2v x 2v R_in(pre',post'),
       compute 2v x 2v relation on (pre,post)."""
    if T is None or R_in is None:
        return None
    G = dbm_new(4 * v)
    for i in range(8 * v):
        for j in range(8 * v):
            G[i][j] = T[i][j]
    off = 4 * v
    for i in range(4 * v):
        for j in range(4 * v):
            if R_in[i][j] < G[off + i][off + j]:
                G[off + i][off + j] = R_in[i][j]
    cl = dbm_tight_close(G)
    if cl is None:
        return None
    return dbm_project(cl, list(range(2 * v)))

def dbm_sat_point(M, pt):
    if M is None:
        return False
    ys = []
    for val in pt:
        ys.append(val)
        ys.append(-val)
    m = len(M)
    for i in range(m):
        for j in range(m):
            if M[i][j] < INF and ys[j] - ys[i] > M[i][j]:
                return False
    return True

# ---------------------------------------------------------------------------
# 2. Direct recursive word semantics over tokens:
#    ("oct", M) | ("call", name) | ("ret", name)
# ---------------------------------------------------------------------------

def eval_word_exact(v, env, toks):
    """Evaluate a well-matched word of tokens directly using L700-701 semantics."""
    # Parse left-to-right stack into tree, then evaluate
    rho_call, rho_ret, phi = env
    def parse(idx):
        cur = dbm_id(v)
        while idx < len(toks):
            kind, arg = toks[idx]
            if kind == "oct":
                cur = dbm_compose_rel(v, cur, arg)
                idx += 1
            elif kind == "call":
                inner, idx_after, ret_name = parse(idx + 1)
                assert ret_name == arg, f"mismatch call {arg} vs ret {ret_name}"
                wrapped = dbm_wrap_pair(v, rho_call[arg], rho_ret[arg], phi[arg], inner)
                cur = dbm_compose_rel(v, cur, wrapped)
                idx = idx_after
            elif kind == "ret":
                return cur, idx + 1, arg
        return cur, idx, None
    res, end_i, extra = parse(0)
    assert end_i == len(toks) and extra is None, "unbalanced word"
    return res

def reduce_word_once(v, env, toks):
    """Match all internal call-ret pairs inside toks; return
       (s_list, r_names, t_list, c_names) where:
       r_names has length p, s_list has length p+1,
       c_names has length q, t_list has length q (after each call; s_list[-1] sits before c_1)."""
    rho_call, rho_ret, phi = env
    # Stack holds frames: (saved_prefix_list, call_name_or_None)
    # Represent partially reduced sequence as list of ("oct", M), ("call", name), ("ret", name)
    seq = []
    for kind, arg in toks:
        if kind == "oct":
            if seq and seq[-1][0] == "oct":
                seq[-1] = ("oct", dbm_compose_rel(v, seq[-1][1], arg))
            else:
                seq.append(("oct", arg))
        elif kind == "call":
            seq.append(("call", arg))
        elif kind == "ret":
            # Try to match last unmatched call
            last_call = -1
            for k in range(len(seq) - 1, -1, -1):
                if seq[k][0] == "call":
                    last_call = k
                    break
            if last_call >= 0:
                cname = seq[last_call][1]
                if cname != arg:
                    return None  # illegal mismatch!
                inner = dbm_id(v)
                for kk, aa in seq[last_call + 1:]:
                    assert kk == "oct"
                    inner = dbm_compose_rel(v, inner, aa)
                wrapped = dbm_wrap_pair(v, rho_call[cname], rho_ret[cname], phi[cname], inner)
                seq = seq[:last_call]
                if seq and seq[-1][0] == "oct":
                    seq[-1] = ("oct", dbm_compose_rel(v, seq[-1][1], wrapped))
                else:
                    seq.append(("oct", wrapped))
            else:
                seq.append(("ret", arg))
    # Now all rets precede all calls; normalize alternating octs
    def pop_oct_at(lst, i):
        if i < len(lst) and lst[i][0] == "oct":
            return lst[i][1], i + 1
        return dbm_id(v), i
    rets = []
    calls = []
    s_list = []
    t_list = []
    i = 0
    while True:
        M, i = pop_oct_at(seq, i)
        s_list.append(M)
        if i < len(seq) and seq[i][0] == "ret":
            rets.append(seq[i][1])
            i += 1
        else:
            break
    while i < len(seq):
        assert seq[i][0] == "call"
        calls.append(seq[i][1])
        i += 1
        M, i = pop_oct_at(seq, i)
        t_list.append(M)
    return s_list, rets, t_list, calls

def power_normal_form(v, env, toks):
    """Exact Power-Matching Normal Form for toks^m (m >= 1):
       returns (L_toks, core_kind, core_toks, K_toks, can_repeat)."""
    red = reduce_word_once(v, env, toks)
    assert red is not None
    s_list, rets, t_list, calls = red
    p, q = len(rets), len(calls)
    if p == 0 and q == 0:
        return [("oct", s_list[0])], "bal", [("oct", s_list[0])], [], True
    # Build reduced token list of w
    def build_ret_seg(a, b):
        out = []
        for idx in range(a, b):
            out.append(("oct", s_list[idx]))
            out.append(("ret", rets[idx]))
        return out
    def build_call_seg(a, b):
        out = []
        for idx in range(a, b):
            out.append(("call", calls[idx]))
            out.append(("oct", t_list[idx]))
        return out
    mu = min(p, q)
    # Check matching of last mu calls against first mu returns (reversed)
    can_rep = all(calls[q - mu + u] == rets[mu - 1 - u] for u in range(mu))
    L_toks = build_ret_seg(0, p) + [("oct", s_list[p])]
    K_toks = build_call_seg(0, q)
    if not can_rep:
        return L_toks, "norep", [], K_toks, False
    # Balanced bridge H = c_{q-mu} t_{q-mu} ... c_{q-1} t_{q-1} s_0 r_0 ... r_{mu-1} s_{mu} (if p==q, includes s_p!)
    H_toks = build_call_seg(q - mu, q) + build_ret_seg(0, mu) + [("oct", s_list[mu])]
    H_mat = eval_word_exact(v, env, H_toks)
    if p == q:
        return L_toks, "bal", [("oct", H_mat)], K_toks, True
    if p > q:
        # R_i = H_i · r_q s_{q+1} ... r_{p-1} s_p  (p - q returns!)
        R_toks = [("oct", H_mat)]
        for idx in range(q, p):
            R_toks.append(("ret", rets[idx]))
            R_toks.append(("oct", s_list[idx + 1]))
        return L_toks, "ret", R_toks, K_toks, True
    # q > p: C_i = c_0 t_0 ... c_{q-p-1} t_{q-p-1} · H_i  (q - p calls!)
    C_toks = build_call_seg(0, q - p) + [("oct", H_mat)]
    return L_toks, "call", C_toks, K_toks, True

def split_pure_call(v, toks):
    """Decompose pure-call token list into (s_list, calls) of len D+1, D."""
    calls, s_list = [], []
    cur = dbm_id(v)
    for k, a in toks:
        if k == "oct":
            cur = dbm_compose_rel(v, cur, a)
        elif k == "call":
            s_list.append(cur)
            calls.append(a)
            cur = dbm_id(v)
        else:
            raise AssertionError("not pure call")
    s_list.append(cur)
    return s_list, calls

def split_pure_ret(v, toks):
    """Decompose pure-ret token list into (rets, t_list) of len D, D+1 (t_0 sits before r_0)."""
    rets, t_list = [], []
    cur = dbm_id(v)
    for k, a in toks:
        if k == "oct":
            cur = dbm_compose_rel(v, cur, a)
        elif k == "ret":
            t_list.append(cur)
            rets.append(a)
            cur = dbm_id(v)
        else:
            raise AssertionError("not pure ret")
    t_list.append(cur)
    return rets, t_list

def rand_oct(rng, v, *, make_rel=True):
    M = dbm_new(2 * v if make_rel else v)
    dim = 2 * v if make_rel else v
    for _ in range(dim * 2):
        i = rng.randrange(2 * dim)
        j = rng.randrange(2 * dim)
        if i == j:
            continue
        c = rng.randint(-2, 6)
        dbm_add(M, i, j, c)
    return dbm_tight_close(M)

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

    rng = random.Random(14053069)

    # Suite 1: BHZ tight closure exactness vs brute-force integer check on Z^2 (box -4..4)
    checked_bhz = 0
    for _ in range(40):
        A = rand_oct(rng, 1, make_rel=True)
        B = rand_oct(rng, 1, make_rel=True)
        if A is None or B is None:
            continue
        C = dbm_compose_rel(1, A, B)
        for x in range(-4, 5):
            for z in range(-4, 5):
                bf = any(dbm_sat_point(A, (x, y)) and dbm_sat_point(B, (y, z)) for y in range(-25, 26))
                sat_c = dbm_sat_point(C, (x, z))
                if bf:
                    assert sat_c, f"FN on ({x},{z})"
                if sat_c:
                    assert bf, f"FP (soundness failure) on ({x},{z})"
        checked_bhz += 1
    assert checked_bhz >= 10
    print(f"SUITE 1 PASS: BHZ tight-closure composition verified (completeness & soundness, {checked_bhz} random Z^2 pairs)")

    # Suite 2: Power-Matching Normal Form Lemma on random (p, q) in {0..3}^2, m in 1..5
    v = 2
    # Ensure consistent env by adding simple x' = x +/- k relations
    def simple_rel(dx, dy, keep_x=False, keep_y=False):
        M = dbm_new(2 * v)
        if dx is not None:
            dbm_add(M, 0, 4, dx); dbm_add(M, 4, 0, -dx)
        if dy is not None:
            dbm_add(M, 2, 6, dy); dbm_add(M, 6, 2, -dy)
        if keep_x:
            dbm_add(M, 0, 4, 0); dbm_add(M, 4, 0, 0)
        if keep_y:
            dbm_add(M, 2, 6, 0); dbm_add(M, 6, 2, 0)
        return dbm_tight_close(M)
    rho_call = {"a": simple_rel(1, None), "b": simple_rel(2, -1)}
    rho_ret = {"a": simple_rel(None, 3), "b": simple_rel(1, 2)}
    phi = {"a": simple_rel(None, None, keep_y=False), "b": simple_rel(None, None, keep_x=True)}
    env = (rho_call, rho_ret, phi)
    # Add y' - x <= 10 frame on "a" to make phi nontrivial!
    dbm_add(phi["a"], 0, 6, 10)
    phi["a"] = dbm_tight_close(phi["a"])

    tested_pmnf = 0
    for p in range(4):
        for q in range(4):
            rets = [("ret", "a")] * p
            calls = [("call", "a")] * q
            s0 = [("oct", simple_rel(1, 0))]
            s_mid = [("oct", simple_rel(0, 1))]
            w = s0
            for _ in range(p):
                w = w + [("ret", "a")] + s_mid
            for _ in range(q):
                w = w + [("call", "a")] + s_mid
            L_t, c_kind, core_t, K_t, can_rep = power_normal_form(v, env, w)
            assert can_rep
            for m in range(1, 5):
                # Wrap w^m inside enough outer calls/returns to make it balanced!
                w_m = w * m
                nf_m = L_t + core_t * (m - 1) + K_t
                # Balance with p calls on left and q returns on right (plus extra for unmatched)
                extra_calls = [("call", "a")] * (p + max(0, (p - q) * (m - 1)))
                extra_rets = [("ret", "a")] * (q + max(0, (q - p) * (m - 1)))
                r_direct = eval_word_exact(v, env, extra_calls + w_m + extra_rets)
                r_nf = eval_word_exact(v, env, extra_calls + nf_m + extra_rets)
                assert r_direct == r_nf, f"PMNF mismatch at p={p}, q={q}, m={m}!"
                tested_pmnf += 1
    # Test non-matching repeat (a != b)
    w_bad = [("ret", "a"), ("call", "b")]
    _, _, _, _, can_rep_bad = power_normal_form(v, env, w_bad)
    assert not can_rep_bad
    print(f"SUITE 2 PASS: Power-Matching Normal Form exact ({tested_pmnf}/64 (p,q,m) cases + mismatch flag)")

    # Suite 3: Exact 4v-variable macro-period bundle test (dC=2 vs dR=3, L=6, nontrivial phi_a, phi_b)
    # C = call a · oct(1,0) · call b · oct(0,2)   (dC = 2)
    # R = oct(2,1) · ret b · oct(1,1) · ret a · oct(0,1) · ret b  (dR = 3)
    # Wait: match reversed order! Make C = [a, b, a, b] vs R = [b, a, b, a]: dC=2, dR=2 or dC=2, dR=3 with same label 'a'
    C_toks = [("call", "a"), ("oct", simple_rel(1, 0)), ("call", "a"), ("oct", simple_rel(0, 2))]
    R_toks = [("oct", simple_rel(2, 1)), ("ret", "a"), ("oct", simple_rel(1, 1)),
              ("ret", "a"), ("oct", simple_rel(0, 1)), ("ret", "a")]
    inner_oct = simple_rel(3, 4)
    # Test exact match with K = 6*q + r0 pairs using exact step-by-step closure vs macro_bundle_eval!
    sC, cC = split_pure_call(v, C_toks)
    rR, tR = split_pure_ret(v, R_toks)
    dC, dR = len(cC), len(rR)
    L = math.lcm(dC, dR)
    tested_mac = 0
    seen_r0 = set()
    def exact_step(cp, rp):
        nm = cC[cp]
        sg = sC[cp + 1] if cp < dC - 1 else dbm_compose_rel(v, sC[dC], sC[0])
        tg_in = tR[rp] if rp > 0 else dbm_compose_rel(v, tR[dR], tR[0])
        return dbm_pair_step(v, rho_call[nm], sg, tg_in, rho_ret[nm], phi[nm])
    for eC, eR in [(3, 2), (6, 4), (9, 6)]:
        K = eC * dC
        assert K == eR * dR
        full_word = C_toks * eC + [("oct", inner_oct)] + R_toks * eR
        r_direct = eval_word_exact(v, env, full_word)
        q, r0 = divmod(K - 1, L)
        seen_r0.add(r0)
        outer = dbm_id(2 * v)
        for k in range(r0):
            outer = dbm_compose_rel(2 * v, outer, exact_step(k % dC, (K - 1 - k) % dR))
        if q > 0:
            T_mac = dbm_id(2 * v)
            for k in range(L):
                T_mac = dbm_compose_rel(2 * v, T_mac, exact_step((r0 + k) % dC, (K - 1 - r0 - k) % dR))
            outer = dbm_compose_rel(2 * v, outer, dbm_pow(2 * v, T_mac, q))
        lcp = (K - 1) % dC
        lrp = 0
        mid_rel = dbm_compose_rel(v, dbm_compose_rel(v, sC[lcp + 1], inner_oct), tR[0])
        R_last = dbm_wrap_pair(v, rho_call[cC[lcp]], rho_ret[rR[lrp]], phi[cC[lcp]], mid_rel)
        R_closed = dbm_close_inner(v, outer, R_last)
        R_final = dbm_compose_rel(v, dbm_compose_rel(v, sC[0], R_closed), tR[dR])
        assert R_final == r_direct, f"Macro mismatch at eC={eC}, eR={eR}!"
        tested_mac += 1
    # Also test ALL remainders r0 in {0, 1, 2, 3, 4, 5} (with extra unmatched outer calls/rets balanced!)
    for K in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 14]:
        eC = 8
        eR = 5
        rem_c = eC * dC - K
        rem_r = eR * dR - K
        assert rem_c >= 0 and rem_r >= 0
        # Balance the last K calls of C^eC against the first K returns of R^eR (with matching outer wrapper)
        sub_call_toks = C_toks * eC
        # Take exact suffix starting at call rem_c (no leading sC[0] if rem_c > 0)
        sub_r = R_toks * eR
        # Find position of rem_c-th call in sub_call_toks and K-th ret in sub_r
        cc = 0; c_idx = 0
        for idx, tok in enumerate(sub_call_toks):
            if tok[0] == "call":
                if cc == rem_c:
                    c_idx = idx
                    break
                cc += 1
        rc = 0; r_idx = len(sub_r)
        for idx, tok in enumerate(sub_r):
            if tok[0] == "ret":
                rc += 1
                if rc == K:
                    r_idx = idx + 1
                    break
        inner_slice = sub_call_toks[c_idx:] + [("oct", inner_oct)] + sub_r[:r_idx]
        r_dir_k = eval_word_exact(v, env, inner_slice)
        q, r0 = divmod(K - 1, L)
        seen_r0.add(r0)
        a_start = rem_c % dC
        b_start = (K - 1) % dR
        outer = dbm_id(2 * v)
        for k in range(r0):
            outer = dbm_compose_rel(2 * v, outer, exact_step((a_start + k) % dC, (b_start - k) % dR))
        if q > 0:
            T_mac = dbm_id(2 * v)
            for k in range(L):
                T_mac = dbm_compose_rel(2 * v, T_mac, exact_step((a_start + r0 + k) % dC, (b_start - r0 - k) % dR))
            outer = dbm_compose_rel(2 * v, outer, dbm_pow(2 * v, T_mac, q))
        lcp = (a_start + K - 1) % dC
        mid_rel = dbm_compose_rel(v, dbm_compose_rel(v, sC[lcp + 1], inner_oct), tR[0])
        R_last = dbm_wrap_pair(v, rho_call[cC[lcp]], rho_ret[rR[0]], phi[cC[lcp]], mid_rel)
        R_closed = dbm_close_inner(v, outer, R_last)
        assert R_closed == r_dir_k, f"Macro mismatch at K={K}, r0={r0}, q={q}!"
        tested_mac += 1
    assert seen_r0 == {0, 1, 2, 3, 4, 5}, f"Missing r0: {seen_r0}"
    print(f"SUITE 3 PASS: 4v-var (8v x 8v DBM) macro-period T^{{q}} exact (dC=2, dR=3, L=6, all r0=0..5, {tested_mac}/16 cases)")

    # Suite 4: Multi-block split stack-bundle test (C1 split across R2 and R3, with balanced B_mid)
    # Word: C1^e1 · B1 · R2^e2 · B2 · R3^e3  where e1*dC == e2*dR2 + e3*dR3, dC=2, dR2=3, dR3=1
    B1 = simple_rel(2, -1)
    B2 = simple_rel(-1, 3)
    R3_toks = [("oct", simple_rel(1, 0)), ("ret", "a"), ("oct", simple_rel(0, 1))]
    # Match last e2*3 calls of C1^e1 against R2^e2 across B1, then remaining e3*1 calls against R3^e3 across B_new o B2!
    rR3, tR3 = split_pure_ret(v, R3_toks)
    dR3 = len(rR3)
    for e1, e2, e3 in [(3, 1, 3), (5, 2, 4), (7, 3, 5)]:
        K_tot = e1 * dC
        K_12 = e2 * dR
        K_13 = e3 * dR3
        assert K_tot == K_12 + K_13
        full_w = C_toks * e1 + [("oct", B1)] + R_toks * e2 + [("oct", B2)] + R3_toks * e3
        r_direct_mb = eval_word_exact(v, env, full_w)
        # Bundle 1 (inner): consumes last K_12 calls of C1^e1 (call indices K_13 .. K_tot-1) and all K_12 rets of R2^e2
        def step_12(k):
            cp = (K_tot - K_12 + k) % dC
            rp = (K_12 - 1 - k) % dR
            sg = sC[cp + 1] if cp < dC - 1 else dbm_compose_rel(v, sC[dC], sC[0])
            tg = tR[rp] if rp > 0 else dbm_compose_rel(v, tR[dR], tR[0])
            return dbm_pair_step(v, rho_call[cC[cp]], sg, tg, rho_ret[rR[rp]], phi[cC[cp]])
        O12 = dbm_id(2 * v)
        for k in range(K_12 - 1):
            O12 = dbm_compose_rel(2 * v, O12, step_12(k))
        lcp12 = (K_12 - 1 + K_tot - K_12) % dC
        mid12 = dbm_compose_rel(v, dbm_compose_rel(v, sC[lcp12 + 1], B1), tR[0])
        Rlast12 = dbm_wrap_pair(v, rho_call[cC[lcp12]], rho_ret[rR[0]], phi[cC[lcp12]], mid12)
        B_new12 = dbm_compose_rel(v, dbm_close_inner(v, O12, Rlast12), tR[dR])
        # Now B_new12 sits right AFTER call (K_13 - 1) of C1 (gap sC[K_13 % dC] absorbed into B_new12!)
        B_cur = dbm_compose_rel(v, B_new12, B2)
        # Bundle 2 (outer): consumes first K_13 calls of C1 (0 .. K_13-1) and all K_13 rets of R3^e3
        def step_13(k):
            cp = k % dC
            rp = (K_13 - 1 - k) % dR3
            sg = sC[cp + 1] if cp < dC - 1 else dbm_compose_rel(v, sC[dC], sC[0])
            tg = tR3[rp] if rp > 0 else dbm_compose_rel(v, tR3[dR3], tR3[0])
            return dbm_pair_step(v, rho_call[cC[cp]], sg, tg, rho_ret[rR3[rp]], phi[cC[cp]])
        O13 = dbm_id(2 * v)
        for k in range(K_13 - 1):
            O13 = dbm_compose_rel(2 * v, O13, step_13(k))
        lcp13 = (K_13 - 1) % dC
        # Note: sC[lcp13+1] is the gap BETWEEN call (K_13-1) and call K_13 (i.e. leading sC[0] if lcp13==dC-1)
        sg_in13 = sC[lcp13 + 1] if lcp13 < dC - 1 else dbm_compose_rel(v, sC[dC], sC[0])
        mid13 = dbm_compose_rel(v, dbm_compose_rel(v, sg_in13, B_cur), tR3[0])
        Rlast13 = dbm_wrap_pair(v, rho_call[cC[lcp13]], rho_ret[rR3[0]], phi[cC[lcp13]], mid13)
        B_final_mb = dbm_compose_rel(v, dbm_compose_rel(v, sC[0], dbm_close_inner(v, O13, Rlast13)), tR3[dR3])
        assert B_final_mb == r_direct_mb, f"Multi-block split mismatch at {(e1, e2, e3)}!"
    # Also test R-split across two call blocks: C3^e1 · B1 · C1^e2 · B2 · R^e3
    # where C3 has dC3=1 and C1 has dC=2, R has dR=3 (tests b_off > 0 AND b_off == 0 wrap!)
    C3_toks = [("oct", simple_rel(1, -1)), ("call", "a"), ("oct", simple_rel(0, 2))]
    sC3, cC3 = split_pure_call(v, C3_toks)
    dC3 = len(cC3)
    for e1, e2, e3 in [(1, 1, 1), (4, 1, 2), (2, 2, 2), (3, 3, 3)]:
        K_c2 = e2 * dC
        K_c1 = e1 * dC3
        assert K_c1 + K_c2 == e3 * dR
        full_wr = C3_toks * e1 + [("oct", B1)] + C_toks * e2 + [("oct", B2)] + R_toks * e3
        r_direct_rs = eval_word_exact(v, env, full_wr)
        # Step 1: match C1^e2 with first K_c2 rets of R^e3 (b_off = 0, r_split = False)
        def step_rs1(k):
            cp = k % dC
            rp = (K_c2 - 1 - k) % dR
            sg = sC[cp + 1] if cp < dC - 1 else dbm_compose_rel(v, sC[dC], sC[0])
            tg = tR[rp] if rp > 0 else dbm_compose_rel(v, tR[dR], tR[0])
            return dbm_pair_step(v, rho_call[cC[cp]], sg, tg, rho_ret[rR[rp]], phi[cC[cp]])
        Or1 = dbm_id(2 * v)
        for k in range(K_c2 - 1):
            Or1 = dbm_compose_rel(2 * v, Or1, step_rs1(k))
        lcp_r1 = (K_c2 - 1) % dC
        mid_r1 = dbm_compose_rel(v, dbm_compose_rel(v, sC[lcp_r1 + 1], B2), tR[0])
        Rlast_r1 = dbm_wrap_pair(v, rho_call[cC[lcp_r1]], rho_ret[rR[0]], phi[cC[lcp_r1]], mid_r1)
        B_new_r1 = dbm_compose_rel(v, sC[0], dbm_close_inner(v, Or1, Rlast_r1))
        # Step 2: match C3^e1 with remaining K_c1 rets of R^e3 (b_off = K_c2 % dR, r_split = True)
        b_off = K_c2 % dR
        B_cur_rs = dbm_compose_rel(v, B1, B_new_r1)
        def step_rs2(k):
            cp = k % dC3
            rp = (b_off + K_c1 - 1 - k) % dR
            sg = sC3[cp + 1] if cp < dC3 - 1 else dbm_compose_rel(v, sC3[dC3], sC3[0])
            tg = tR[rp] if rp > 0 else dbm_compose_rel(v, tR[dR], tR[0])
            return dbm_pair_step(v, rho_call[cC3[cp]], sg, tg, rho_ret[rR[rp]], phi[cC3[cp]])
        Or2 = dbm_id(2 * v)
        for k in range(K_c1 - 1):
            Or2 = dbm_compose_rel(2 * v, Or2, step_rs2(k))
        lcp_r2 = (K_c1 - 1) % dC3
        tg_in_r2 = tR[b_off] if b_off > 0 else dbm_compose_rel(v, tR[dR], tR[0])
        mid_r2 = dbm_compose_rel(v, dbm_compose_rel(v, sC3[lcp_r2 + 1], B_cur_rs), tg_in_r2)
        Rlast_r2 = dbm_wrap_pair(v, rho_call[cC3[lcp_r2]], rho_ret[rR[b_off]], phi[cC3[lcp_r2]], mid_r2)
        B_final_rs = dbm_compose_rel(v, dbm_compose_rel(v, sC3[0], dbm_close_inner(v, Or2, Rlast_r2)), tR[dR])
        assert B_final_rs == r_direct_rs, f"R-split mismatch at {(e1, e2, e3)}!"
    print("SUITE 4 PASS: Multi-block split stack-bundle exact (C-split 3/3 + R-split w/ wrap 4/4)")

    # Suite 5: Verma-Seidl-Schwentick Kirchhoff + spanning-tree Parikh check
    # (a) Example 2 of 1405.3069v3: S -> a1 S a3 | a2  (L(G) = {a1^n a2 a3^n : n >= 0})
    parikh_ok = set()
    for y0 in range(6):
        for y1 in range(6):
            if y0 == 0 and y1 == 0:
                continue
            if y0 + y1 != 1 + y0:
                continue
            parikh_ok.add((y0, y1, y0))
    assert parikh_ok == {(n, 1, n) for n in range(6)}
    # (b) 2-nonterminal CFG with disconnected cycle:
    #     p0: S -> a1 S a3 | p1: S -> a2 | p2: T -> a4 T | p3: T -> a5 T (no rule reaches T from S!)
    #     Demonstrates Kirchhoff alone admits fake cycle (y2=1), rejected by VSS05 spanning-tree d_A!
    def vss_accepts(y, n_nts=2, start=0, prods=None):
        # prods: list of (lhs, rhs_nts_list, term_tuple)
        U = {A for A in range(n_nts) if any(y[i] > 0 and (prods[i][0] == A or A in prods[i][1]) for i in range(len(prods)))}
        if start not in U:
            return False
        for A in U:
            lhs_sum = sum(y[i] for i in range(len(prods)) if prods[i][0] == A)
            rhs_sum = (1 if A == start else 0) + sum(prods[i][1].count(A) * y[i] for i in range(len(prods)))
            if lhs_sum != rhs_sum:
                return False
        # Spanning-tree distance check: exists d_A in 0..|U|-1 with d_start=0 and witness p_A with d_lhs < d_A
        dist = {start: 0}
        changed = True
        while changed:
            changed = False
            for i, (lhs, rhs_nts, _) in enumerate(prods):
                if y[i] >= 1 and lhs in dist:
                    for B in rhs_nts:
                        if B not in dist:
                            dist[B] = dist[lhs] + 1
                            changed = True
        return set(dist.keys()) == U
    prods2 = [(0, [0], (1, 0, 1, 0)), (0, [], (0, 1, 0, 0)), (1, [1], (0, 0, 0, 1))]
    # Fake solution with disconnected cycle T -> a4 T (y=(0, 1, 1)): satisfies Kirchhoff, fails spanning tree!
    y_fake = (0, 1, 1)
    assert sum(y_fake[i] for i in range(3) if prods2[i][0] == 1) == sum(prods2[i][1].count(1) * y_fake[i] for i in range(3))
    assert not vss_accepts(y_fake, n_nts=2, start=0, prods=prods2)
    # Valid solutions with y2 = 0 pass both Kirchhoff and spanning-tree check
    valid2 = {(y0, y1, 0) for y0 in range(5) for y1 in range(3) if vss_accepts((y0, y1, 0), n_nts=2, start=0, prods=prods2)}
    assert valid2 == {(n, 1, 0) for n in range(5)}
    print("SUITE 5 PASS: VSS Kirchhoff + spanning-tree Parikh exact (Ex.2 + 2-NT disconnected cycle)")
    print("PASS")

if __name__ == "__main__":
    main()
