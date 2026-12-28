import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_bin = (ast.Add, ast.Sub, ast.Mult, ast.FloorDiv, ast.Mod)
    allowed_un = (ast.Not, ast.USub)
    banned_names = {
        "float", "complex", "Decimal", "Fraction", "pow", "round",
        "eval", "exec", "compile", "__import__", "divmod",
    }
    count = 0
    for node in ast.walk(tree):
        count += 1
        if isinstance(node, ast.Import):
            for a in node.names:
                if a.name not in ("ast", "sys"):
                    raise AssertionError(a.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError(node.module)
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_bin):
                raise AssertionError(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            if not isinstance(node.op, allowed_bin):
                raise AssertionError(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, allowed_un):
                raise AssertionError(type(node.op).__name__)
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                raise AssertionError("forbidden numeric constant")
        elif isinstance(node, ast.Name):
            if node.id in banned_names:
                raise AssertionError(node.id)
    return count


# ============================================================
# Deterministic Pure-Integer LCG (no random module needed)
# ============================================================

class IntRNG:
    def __init__(self, seed):
        self.state = seed % 2147483648

    def next_u31(self):
        self.state = (self.state * 1103515245 + 12345) % 2147483648
        return self.state

    def randint(self, lo, hi):
        return lo + (self.next_u31() % (hi - lo + 1))

    def choice(self, seq):
        return seq[self.next_u31() % len(seq)]

    def shuffle(self, lst):
        n = len(lst)
        for i in range(n - 1, 0, -1):
            j = self.next_u31() % (i + 1)
            lst[i], lst[j] = lst[j], lst[i]


def floor_log2(n):
    assert n >= 1
    k = 0
    v = 1
    while v * 2 <= n:
        v = v * 2
        k += 1
    return k


# ============================================================
# Part 1: Original RTA 2012.149 Primary-Source Sanity Checks
# ============================================================

def orig_stg_term_size(rules, sym, memo):
    if sym in memo:
        return memo[sym]
    rule = rules[sym]
    kind = rule[0]
    if kind == "const":
        val = 1
    elif kind == "app":
        val = 1
        for child in rule[2]:
            val += orig_stg_term_size(rules, child, memo)
    elif kind == "capp":
        val = orig_stg_ctx_holesize(rules, rule[1], memo) + orig_stg_term_size(rules, rule[2], memo)
    else:
        raise AssertionError(kind)
    memo[sym] = val
    return val


def orig_stg_ctx_holesize(rules, sym, memo):
    if sym in memo:
        return memo[sym]
    rule = rules[sym]
    kind = rule[0]
    if kind == "hole":
        val = 0
    elif kind == "ccomp":
        val = orig_stg_ctx_holesize(rules, rule[1], memo) + orig_stg_ctx_holesize(rules, rule[2], memo)
    elif kind == "cnode":
        val = 1
        for child in rule[2]:
            if child == rule[3]:
                val += orig_stg_ctx_holesize(rules, child, memo)
            else:
                val += orig_stg_term_size(rules, child, memo)
    else:
        raise AssertionError(kind)
    memo[sym] = val
    return val


def orig_expand_term(rules, sym):
    rule = rules[sym]
    kind = rule[0]
    if kind == "const":
        return (rule[1], ())
    if kind == "app":
        return (rule[1], tuple(orig_expand_term(rules, c) for c in rule[2]))
    if kind == "capp":
        ctx = orig_expand_ctx(rules, rule[1])
        arg = orig_expand_term(rules, rule[2])
        return orig_plug_ctx(ctx, arg)
    raise AssertionError(kind)


def orig_expand_ctx(rules, sym):
    rule = rules[sym]
    kind = rule[0]
    if kind == "hole":
        return ("HOLE", ())
    if kind == "ccomp":
        return orig_plug_ctx(orig_expand_ctx(rules, rule[1]), orig_expand_ctx(rules, rule[2]))
    if kind == "cnode":
        args = []
        for c in rule[2]:
            if c == rule[3]:
                args.append(orig_expand_ctx(rules, c))
            else:
                args.append(orig_expand_term(rules, c))
        return (rule[1], tuple(args))
    raise AssertionError(kind)


def orig_plug_ctx(ctx, inner):
    if ctx[0] == "HOLE":
        return inner
    return (ctx[0], tuple(orig_plug_ctx(a, inner) for a in ctx[1]))


def orig_match_term(pat, term, env, var_names):
    pf, pargs = pat
    if pf in var_names:
        if pf in env:
            return env[pf] == term
        env[pf] = term
        return True
    tf, targs = term
    if pf != tf or len(pargs) != len(targs):
        return False
    for pa, ta in zip(pargs, targs):
        if not orig_match_term(pa, ta, env, var_names):
            return False
    return True


def orig_has_context_match(pat, ground, var_names):
    env = {}
    if orig_match_term(pat, ground, env, var_names):
        return True, env
    _, gargs = ground
    for sub in gargs:
        ok, sub_env = orig_has_context_match(pat, sub, var_names)
        if ok:
            return True, sub_env
    return False, None


def orig_subst_term(sub, term):
    f, args = term
    if len(args) == 0 and f in sub:
        return sub[f]
    return (f, tuple(orig_subst_term(sub, a) for a in args))


def orig_strong_comp(s2, s1):
    return {a: orig_subst_term(s2, s1[a]) for a in s1}


def verify_primary_source_checks():
    sizes = []
    pow2 = 1
    g4_rules = None
    for n in range(11):
        rules = {
            "Ta": ("const", "a"),
            "C_dot": ("hole",),
            "C0": ("cnode", "g", ("C_dot",), "C_dot"),
        }
        for k in range(1, n + 1):
            prev = "C" + str(k - 1)
            rules["C" + str(k)] = ("ccomp", prev, prev)
        rules["T"] = ("capp", "C" + str(n), "Ta")
        sz = orig_stg_term_size(rules, "T", {})
        assert sz == pow2 + 1
        sizes.append(sz)
        if n == 4:
            t4 = orig_expand_term(rules, "T")
            cur = ("a", ())
            for _ in range(16):
                cur = ("g", (cur,))
            assert t4 == cur
            g4_rules = rules
        pow2 = pow2 * 2
    assert sizes[0] == 2 and sizes[10] == 1025

    vars_set = {"x"}
    s_sat = ("h", (("x", ()), ("x", ())))
    t_sat = ("g", (("h", (("a", ()), ("a", ()))), ("b", ())))
    ok_a, env_a = orig_has_context_match(s_sat, t_sat, vars_set)
    assert ok_a is True and env_a["x"] == ("a", ())

    t_unsat = ("g", (("h", (("a", ()), ("b", ()))), ("a", ())))
    ok_b, _ = orig_has_context_match(s_sat, t_unsat, vars_set)
    assert ok_b is False

    exp_rules = dict(g4_rules)
    exp_rules["Tb"] = ("const", "b")
    exp_rules["Tx"] = ("const", "x")
    exp_rules["S"] = ("app", "h", ("Tx", "T"))
    exp_rules["H_eq"] = ("app", "h", ("T", "T"))
    exp_rules["T_big"] = ("app", "g", ("Tb", "H_eq"))
    s_big = orig_expand_term(exp_rules, "S")
    t_big = orig_expand_term(exp_rules, "T_big")
    ok_c, env_c = orig_has_context_match(s_big, t_big, vars_set)
    assert ok_c is True and env_c["x"] == orig_expand_term(exp_rules, "T")

    theta0 = {"y": ("g", (("x", ()),))}
    theta1 = {"y": ("b", ())}
    theta2 = {"x": ("a", ())}
    lhs = orig_strong_comp(orig_strong_comp(theta2, theta1), theta0)
    rhs = orig_strong_comp(theta2, orig_strong_comp(theta1, theta0))
    assert lhs == {"y": ("g", (("x", ()),))}
    assert rhs == {"y": ("g", (("a", ()),))}
    assert lhs != rhs
    return sizes[0], sizes[10], ok_a, ok_b, ok_c


# ============================================================
# Part 2: Lemmas 3.1, 3.2, 3.3 (BWT Right-Special Bound) & CCSM
# ============================================================

def bwt_run_count_seq(seq):
    """
    Exact BWT run count r_BWT(T) for T = seq + ($), where sentinel $ is strictly smaller
    than every element of seq. Uses exact integer ranks over sorted unique symbols.
    """
    uniq = sorted(set(seq))
    rank = {sym: idx + 1 for idx, sym in enumerate(uniq)}
    T = tuple(rank[x] for x in seq) + (0,)
    n = len(T)
    sa = sorted(range(n), key=lambda i: T[i:])
    bwt = [T[(i - 1) % n] for i in sa]
    runs = 1
    for i in range(1, n):
        if bwt[i] != bwt[i - 1]:
            runs += 1
    return runs


def slp_expand(rules, root):
    memo = {}
    def rec(name):
        if name in memo:
            return memo[name]
        r = rules[name]
        if r[0] == "lit":
            res = (r[1],)
        else:
            res = rec(r[1]) + rec(r[2])
        memo[name] = res
        return res
    return rec(root)


def verify_bwt_lemmas_and_ccsm():
    # Build several SLPs: Fibonacci, Thue-Morse, Circulant Z_12 repeat, periodic+noise
    slps = []

    # 1. Fibonacci word F_9 (len 55, g=10)
    fib_rules = {"F0": ("lit", 0), "F1": ("lit", 1)}
    for k in range(2, 10):
        fib_rules["F" + str(k)] = ("cat", "F" + str(k - 1), "F" + str(k - 2))
    slps.append(("fib9", fib_rules, "F9"))

    # 2. Thue-Morse T_6 (len 64, g=14)
    tm_rules = {"A0": ("lit", 0), "B0": ("lit", 1)}
    for k in range(1, 7):
        tm_rules["A" + str(k)] = ("cat", "A" + str(k - 1), "B" + str(k - 1))
        tm_rules["B" + str(k)] = ("cat", "B" + str(k - 1), "A" + str(k - 1))
    slps.append(("tm6", tm_rules, "A6"))

    # 3. Circulant Z_12 doubled 4 times (len 48)
    z12 = [1, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 0]
    z_rules = {"L0": ("lit", 0), "L1": ("lit", 1)}
    cur = "L" + str(z12[0])
    for idx in range(1, len(z12)):
        nm = "Z" + str(idx)
        z_rules[nm] = ("cat", cur, "L" + str(z12[idx]))
        cur = nm
    z_rules["Z2x"] = ("cat", cur, cur)
    z_rules["Z4x"] = ("cat", "Z2x", "Z2x")
    slps.append(("z12x4", z_rules, "Z4x"))

    # 4. Ternary SLP with nested repetition (len 72)
    t_rules = {
        "a": ("lit", 0), "b": ("lit", 1), "c": ("lit", 2),
        "ab": ("cat", "a", "b"), "abc": ("cat", "ab", "c"),
        "bca": ("cat", "b", "c"), "bc": ("cat", "bca", "a"),
        "m1": ("cat", "abc", "bc"), "m2": ("cat", "m1", "m1"),
        "m3": ("cat", "m2", "abc"), "m4": ("cat", "m3", "m3"),
        "m5": ("cat", "m4", "m4"),
    }
    slps.append(("tern", t_rules, "m5"))

    checked_lengths = 0
    for name, rules, root in slps:
        W = slp_expand(rules, root)
        L = len(W)
        g = len(rules)
        # Lemma 3.1: |S_m(T^infty)| <= 2 * m * g for T = W^R $ (SLP size g + 2)
        T_seq = tuple(reversed(W)) + (-1,)
        n = len(T_seq)
        g_T = g + 2
        T_dbl = T_seq + T_seq
        for m in range(1, min(n, 25) + 1):
            subs_m = set(T_dbl[i : i + m] for i in range(n))
            assert len(subs_m) <= 2 * m * g_T, (name, m, len(subs_m), 2 * m * g_T)

        # Lemma 3.2: r_BWT(W^R $) <= |Sigma(T)| + 12 * g_T * (floor_log2(n-1)+1) * floor_log2(n)
        r_rev = bwt_run_count_seq(tuple(reversed(W)))
        sig_sz = len(set(W)) + 1
        bound_32 = sig_sz + 12 * g_T * (floor_log2(n - 1) + 1) * floor_log2(n)
        assert r_rev <= bound_32, (name, r_rev, bound_32)

        # Lemma 3.3: for ALL lengths l in 1..L-1, sum max(0, d^+(u) - 1) <= r_BWT(W^R $) - 1
        for ell in range(1, L):
            exts = {}
            for i in range(L - ell):
                u = W[i : i + ell]
                nxt = W[i + ell]
                if u not in exts:
                    exts[u] = set()
                exts[u].add(nxt)
            rs_sum = 0
            for s_set in exts.values():
                if len(s_set) >= 2:
                    rs_sum += len(s_set) - 1
            assert rs_sum <= r_rev - 1, (name, ell, rs_sum, r_rev - 1)
            checked_lengths += 1

    # Corollary 1.2 (CCSM in P): verify step-by-step additive growth & exactness vs brute force
    rng = IntRNG(202612281)
    ccsm_tests = 0
    for name, rules, root in slps:
        W = slp_expand(rules, root)
        L = len(W)
        alph = sorted(set(W))
        r_rev = bwt_run_count_seq(tuple(reversed(W)))
        for _ in range(15):
            K = rng.randint(5, min(20, L))
            start = rng.randint(0, L - K)
            sub = list(W[start : start + K])
            # Pick 2..4 variable names and substitute several positions with them
            n_vars = rng.randint(2, 4)
            u_pat = []
            # Map each symbol in sub randomly to a var or keep literal
            for pos_i in range(K):
                if rng.randint(0, 2) == 0:
                    v_id = "x" + str(rng.randint(0, n_vars - 1))
                    u_pat.append(("V", v_id))
                else:
                    u_pat.append(("L", sub[pos_i]))
            # Order variables by first occurrence
            first_occ = {}
            for idx_p, tok in enumerate(u_pat):
                if tok[0] == "V" and tok[1] not in first_occ:
                    first_occ[tok[1]] = idx_p
            if not first_occ:
                continue
            v_order = sorted(first_occ.keys(), key=lambda v: first_occ[v])
            q_pos = [first_occ[v] for v in v_order] + [K]

            # Build all substrings of W of needed lengths for exact membership oracle
            def is_substr(seq_tup):
                m_len = len(seq_tup)
                for ii in range(L - m_len + 1):
                    if W[ii : ii + m_len] == seq_tup:
                        return True
                return False

            # Iterative CCSM algorithm from Section 3.1
            # Step 1: assign x_1
            sigma_cur = []
            for a in alph:
                pref = []
                for tok in u_pat[: q_pos[1]]:
                    if tok[0] == "L":
                        pref.append(tok[1])
                    else:
                        pref.append(a)
                if is_substr(tuple(pref)):
                    sigma_cur.append((a,))
            assert len(sigma_cur) <= len(alph)

            for step_i in range(1, len(v_order)):
                prev_cnt = len(sigma_cur)
                sigma_nxt = []
                for tup in sigma_cur:
                    vmap = {v_order[r]: tup[r] for r in range(step_i)}
                    for a in alph:
                        vmap[v_order[step_i]] = a
                        pref = tuple(tok[1] if tok[0] == "L" else vmap[tok[1]] for tok in u_pat[: q_pos[step_i + 1]])
                        if is_substr(pref):
                            sigma_nxt.append(tup + (a,))
                # Verify Corollary 1.2 additive bound!
                assert len(sigma_nxt) <= prev_cnt + (r_rev - 1), (len(sigma_nxt), prev_cnt, r_rev)
                sigma_cur = sigma_nxt

            # Brute-force ground truth over ALL positions 0..L-K
            brute_sols = set()
            for ii in range(L - K + 1):
                seg = W[ii : ii + K]
                vmap = {}
                ok = True
                for tok, ch in zip(u_pat, seg):
                    if tok[0] == "L":
                        if ch != tok[1]:
                            ok = False
                            break
                    else:
                        if tok[1] in vmap:
                            if vmap[tok[1]] != ch:
                                ok = False
                                break
                        else:
                            vmap[tok[1]] = ch
                if ok:
                    brute_sols.add(tuple(vmap[v] for v in v_order))
            assert set(sigma_cur) == brute_sols, (name, set(sigma_cur), brute_sols)
            ccsm_tests += 1

    return checked_lengths, ccsm_tests


# ============================================================
# Part 3: Lemma 6.2 Symbolic Fine-Wilf Dyadic AP Decomposition
# ============================================================

def lcp_seq(A, B):
    m = min(len(A), len(B))
    i = 0
    while i < m and A[i] == B[i]:
        i += 1
    return i


def lcs_seq(A, B):
    m = min(len(A), len(B))
    i = 0
    while i < m and A[len(A) - 1 - i] == B[len(B) - 1 - i]:
        i += 1
    return i


def egcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x1, y1 = egcd(b, a % b)
    return g, y1, x1 - (a // b) * y1


def intersect_aps(a1, d1, n1, a2, d2, n2):
    if n1 <= 0 or n2 <= 0:
        return None
    hi1 = a1 + (n1 - 1) * d1
    hi2 = a2 + (n2 - 1) * d2
    lo = max(a1, a2)
    hi = min(hi1, hi2)
    if lo > hi:
        return None
    g, u, _ = egcd(d1, d2)
    diff = a2 - a1
    if diff % g != 0:
        return None
    lcm = (d1 // g) * d2
    x0 = (u * (diff // g)) % (d2 // g)
    r0 = a1 + d1 * x0
    shift = (lo - r0 + lcm - 1) // lcm
    first = r0 + shift * lcm
    if first > hi:
        return None
    count = (hi - first) // lcm + 1
    return (first, lcm, count)


def find_occs_short(pat, text):
    """Short-window compressed pattern matching oracle (requires len(text) < 2*len(pat))."""
    m = len(pat)
    n = len(text)
    if m == 0:
        return (0, 1, n + 1)
    assert n < 2 * m, (n, m)
    occs = [i for i in range(n - m + 1) if text[i : i + m] == pat]
    if not occs:
        return None
    if len(occs) == 1:
        return (occs[0], 1, 1)
    step = occs[1] - occs[0]
    for j in range(len(occs) - 1):
        assert occs[j + 1] - occs[j] == step
    return (occs[0], step, len(occs))


def overlaps_in_dyadic_symbolic(X, Y, a_t, s_t):
    """Lemma 6.2 Step 1: exact symbolic overlap finder in dyadic interval [a_t, s_t]."""
    ap = find_occs_short(X[:a_t], Y)
    if ap is None:
        return []
    i0, p0, cnt = ap
    r_lo = s_t - (i0 + (cnt - 1) * p0)
    if cnt <= 3:
        out = []
        for c in range(cnt):
            r = r_lo + c * p0
            if X[:r] == Y[s_t - r : s_t]:
                out.append((r, 1, 1))
        return out

    L_X = p0 + lcp_seq(X, X[p0:])
    L_Y = p0 + lcs_seq(Y, Y[: s_t - p0])
    out = []
    lim = min(L_X, L_Y)
    if r_lo <= lim:
        c_max = min(cnt - 1, (lim - r_lo) // p0)
        out.append((r_lo, p0, c_max + 1))

    if L_X < s_t:
        ap_break = find_occs_short(X[: L_X + 1], Y)
        if ap_break is not None:
            bi0, bp, bcnt = ap_break
            # Lemma 6.2 proves at most 2 occurrences!
            assert bcnt <= 2, bcnt
            for c in range(bcnt):
                r = s_t - (bi0 + c * bp)
                if r > L_X and r >= a_t and X[:r] == Y[s_t - r : s_t]:
                    out.append((r, 1, 1))
    return out


def compute_r_top_symbolic(U, P, E):
    """Lemma 6.2 full symbolic O(log Delta) AP decomposition of R_top."""
    M = len(U)
    LP = len(P)
    Delta = min(len(E), M - LP)
    if Delta <= 0:
        return []
    final_aps = []
    a_t = 1
    while a_t <= Delta:
        s_t = min(a_t * 2 - 1, Delta)
        X = E[:s_t]
        Y = U[M - s_t : M]
        ov_aps = overlaps_in_dyadic_symbolic(X, Y, a_t, s_t)
        for r0, p, cnt in ov_aps:
            if cnt == 1:
                if M - LP - r0 >= 0 and U[M - LP - r0 : M - r0] == P:
                    final_aps.append((r0, 1, 1))
                continue
            r_max = r0 + (cnt - 1) * p
            if r0 <= r_max - LP:
                c_end = (r_max - LP - r0) // p
                if U[M - LP - r0 : M - r0] == P:
                    final_aps.append((r0, p, c_end + 1))
                c_start2 = c_end + 1
            else:
                c_start2 = 0
            if c_start2 < cnt:
                win_lo = M - LP - r_max
                win_hi = min(M, M - r_max + LP - 1)
                if win_lo >= 0 and win_hi - win_lo >= LP:
                    ap_p = find_occs_short(P, U[win_lo:win_hi])
                    if ap_p is not None:
                        pi0, pp, pcnt = ap_p
                        r_p_lo = M - LP - (win_lo + pi0 + (pcnt - 1) * pp)
                        inter = intersect_aps(
                            r0 + c_start2 * p, p, cnt - c_start2,
                            r_p_lo, pp, pcnt,
                        )
                        if inter is not None:
                            final_aps.append(inter)
        a_t = a_t * 2
    return final_aps


def verify_lemma_6_2():
    def expand_aps(aps):
        s = set()
        for r0, step, cnt in aps:
            for c in range(cnt):
                s.add(r0 + c * step)
        return sorted(s)

    def fib_str(k):
        a, b = "0", "01"
        for _ in range(k):
            a, b = b, b + a
        return b

    def tm_str(k):
        s = "0"
        for _ in range(k):
            s = s + "".join("1" if ch == "0" else "0" for ch in s)
        return s

    special = [
        ("01" * 15 + "2" + "01" * 15, "010", "01" * 15 + "2" + "01" * 15),
        ("01" * 20 + "2" + "01" * 10 + "2" + "01" * 10, "201", "01" * 10 + "2" + "01" * 10 + "2" + "01" * 10),
        (fib_str(9), fib_str(4), fib_str(8)),
        (tm_str(7), tm_str(3), tm_str(6)),
        ("a" * 50, "a" * 7, "a" * 40),
        ("ab" * 25, "ab", "ab" * 20),
    ]
    total = 0
    for U, P, E in special:
        aps = compute_r_top_symbolic(U, P, E)
        got = expand_aps(aps)
        exact = [
            r for r in range(1, min(len(E), len(U) - len(P)) + 1)
            if U[len(U) - len(P) - r : len(U)] == P + E[:r]
        ]
        assert got == exact
        total += 1

    rng = IntRNG(999123)
    for _ in range(2000):
        alph = rng.choice(("01", "012", "ab"))
        def mk_str(target_len):
            out = []
            while len("".join(out)) < target_len:
                if rng.randint(0, 4) <= 2:
                    plen = rng.randint(1, 5)
                    pat = "".join(rng.choice(alph) for _ in range(plen))
                    out.append(pat * rng.randint(2, 7))
                else:
                    out.append(rng.choice(alph))
            return "".join(out)[:target_len]
        U = mk_str(rng.randint(10, 70))
        p_st = rng.randint(0, len(U) - 1)
        P = U[p_st : p_st + rng.randint(1, 10)]
        if rng.randint(0, 9) <= 6:
            E = U[rng.randint(0, len(U) - 1) :] + mk_str(rng.randint(0, 16))
        else:
            E = mk_str(rng.randint(5, 50))
        aps = compute_r_top_symbolic(U, P, E)
        got = expand_aps(aps)
        exact = [
            r for r in range(1, min(len(E), len(U) - len(P)) + 1)
            if U[len(U) - len(P) - r : len(U)] == P + E[:r]
        ]
        assert got == exact
        total += 1
    return total


# ============================================================
# Part 4: Full Theorem 1 STG Algorithm & End-to-End Verification
# ============================================================

def stg_expand_term(stg, name, memo=None):
    if memo is None:
        memo = {}
    if name in memo:
        return memo[name]
    rule = stg["T"][name]
    kind = rule[0]
    if kind == "var":
        res = ("var", rule[1])
    elif kind == "app":
        res = ("app", rule[1], tuple(stg_expand_term(stg, c, memo) for c in rule[2]))
    elif kind == "comp":
        res = apply_ctx_list(stg_expand_ctx(stg, rule[1], memo), stg_expand_term(stg, rule[2], memo))
    else:
        raise AssertionError(kind)
    memo[name] = res
    return res


def stg_expand_ctx(stg, name, memo=None):
    if memo is None:
        memo = {}
    key = ("C", name)
    if key in memo:
        return memo[key]
    rule = stg["C"][name]
    kind = rule[0]
    if kind == "id":
        res = ()
    elif kind == "actx":
        sym, h, children = rule[1], rule[2], rule[3]
        exp_ch = tuple(None if i == h else stg_expand_term(stg, c, memo) for i, c in enumerate(children))
        res = (("actx", sym, h, exp_ch),)
    elif kind == "concat":
        res = stg_expand_ctx(stg, rule[1], memo) + stg_expand_ctx(stg, rule[2], memo)
    else:
        raise AssertionError(kind)
    memo[key] = res
    return res


def apply_ctx_list(ctx_list, term):
    cur = term
    for actx in reversed(ctx_list):
        _, sym, h, ch = actx
        new_ch = list(ch)
        new_ch[h] = cur
        cur = ("app", sym, tuple(new_ch))
    return cur


def term_size(t):
    if t[0] == "var":
        return 1
    total = 1
    for c in t[2]:
        total += term_size(c)
    return total


def get_subterm(t, pos):
    cur = t
    for idx in pos:
        if cur[0] != "app" or idx >= len(cur[2]):
            return None
        cur = cur[2][idx]
    return cur


def all_positions(t, pref=()):
    res = [pref]
    if t[0] == "app":
        for i, c in enumerate(t[2]):
            res.extend(all_positions(c, pref + (i,)))
    return res


def var_positions(s, pref=(), out=None):
    if out is None:
        out = {}
    if s[0] == "var":
        v = s[1]
        if v not in out:
            out[v] = []
        out[v].append(pref)
    else:
        for i, c in enumerate(s[2]):
            var_positions(c, pref + (i,), out)
    return out


def root_match(s, t, sigma=None):
    sig = {} if sigma is None else dict(sigma)
    stack = [(s, t)]
    while stack:
        a, b = stack.pop()
        if a[0] == "var":
            v = a[1]
            if v in sig:
                if sig[v] != b:
                    return None
            else:
                sig[v] = b
        else:
            if b[0] != "app" or a[1] != b[1] or len(a[2]) != len(b[2]):
                return None
            for ca, cb in zip(a[2], b[2]):
                stack.append((ca, cb))
    return sig


def subst_term_tree(s, sigma):
    if s[0] == "var":
        return sigma.get(s[1], s)
    return ("app", s[1], tuple(subst_term_tree(c, sigma) for c in s[2]))


def linear_submatch_oracle(s_lin, t):
    """Exact oracle for linear STG submatching F(s_lin) =. t (P3)."""
    for p in all_positions(t):
        if root_match(s_lin, get_subterm(t, p)) is not None:
            return True
    return False


def brute_force_sigma_mult(s, t):
    vpos = var_positions(s)
    v_mult = sorted(v for v, ps in vpos.items() if len(ps) >= 2)
    sols = set()
    sat = False
    for p in all_positions(t):
        sig = root_match(s, get_subterm(t, p))
        if sig is not None:
            sat = True
            sols.add(tuple((v, sig[v]) for v in v_mult))
    return sat, sols, v_mult


def lcp_pos(p1, p2):
    k = 0
    m = min(len(p1), len(p2))
    while k < m and p1[k] == p2[k]:
        k += 1
    return p1[:k]


def lca_list(positions):
    cur = positions[0]
    for p in positions[1:]:
        cur = lcp_pos(cur, p)
    return cur


def build_T_lca(s):
    vpos = var_positions(s)
    v_mult = sorted(v for v, ps in vpos.items() if len(ps) >= 2)
    v_lin = sorted(v for v, ps in vpos.items() if len(ps) == 1)
    if not v_mult:
        return [()], {}, {(): {}}, v_mult, v_lin

    lcas = [lca_list(vpos[v]) for v in v_mult]
    verts = set(lcas)
    verts.add(())
    vlist = list(verts)
    for a in vlist:
        for b in vlist:
            verts.add(lcp_pos(a, b))

    for y in v_lin:
        py = vpos[y][0]
        best = ()
        for v in list(verts):
            c = lcp_pos(py, v)
            if len(c) > len(best):
                best = c
        verts.add(best)

    vlist = list(verts)
    for a in vlist:
        for b in vlist:
            verts.add(lcp_pos(a, b))

    vertices = sorted(verts, key=lambda p: (len(p), p))
    parent = {}
    children = {v: {} for v in vertices}
    for v in vertices:
        if v == ():
            continue
        anc = max((u for u in vertices if len(u) < len(v) and v[: len(u)] == u), key=len)
        parent[v] = anc
        children[anc][v[len(anc)]] = v
    return vertices, parent, children, v_mult, v_lin


def extract_edge_ground_contexts(s_inst, u, v):
    edge_ctxs = []
    for d in range(len(u) + 1, len(v)):
        pos = v[:d]
        node = get_subterm(s_inst, pos)
        assert node[0] == "app"
        sym, ch = node[1], node[2]
        h = v[d]
        side_ch = []
        for idx, c in enumerate(ch):
            if idx == h:
                side_ch.append(None)
            else:
                # Lemma 4.1(1)-(2): strictly 100% ground!
                assert not var_positions(c)
                side_ch.append(c)
        edge_ctxs.append(("actx", sym, h, tuple(side_ch)))
    return tuple(edge_ctxs)


def substr_exists(pat, text):
    m = len(pat)
    n = len(text)
    if m == 0:
        return True
    for i in range(n - m + 1):
        if text[i : i + m] == pat:
            return True
    return False


def peel_max_Q(Q, term):
    h = 0
    cur = term
    while True:
        ok = True
        tmp = cur
        for actx in Q:
            _, sym, hole, ch = actx
            if tmp[0] != "app" or tmp[1] != sym or len(tmp[2]) != len(ch):
                ok = False
                break
            for idx, c in enumerate(ch):
                if idx != hole and tmp[2][idx] != c:
                    ok = False
                    break
            if not ok:
                break
            tmp = tmp[2][hole]
        if not ok:
            break
        cur = tmp
        h += 1
    return h, cur


def match_ctx_prefix(ctx_list, term):
    cur = term
    for actx in ctx_list:
        _, sym, hole, ch = actx
        if cur[0] != "app" or cur[1] != sym or len(cur[2]) != len(ch):
            return None
        for idx, c in enumerate(ch):
            if idx != hole and cur[2][idx] != c:
                return None
        cur = cur[2][hole]
    return cur


def complete_from_ground_subterm(s, pos, ground_term, partial_sigma, v_mult):
    sig = root_match(get_subterm(s, pos), ground_term, partial_sigma)
    if sig is None:
        return None
    if not all(v in sig for v in v_mult):
        return None
    return tuple((v, sig[v]) for v in v_mult)


def solve_stg_theorem1(stg_t, T_name, s):
    """
    Full Theorem 1 algorithm:
    - Computes widehat{Sigma}_mult(s, t) via T_LCA, Lemma 5.1 (asserting exact BWT bound!),
      Case 0, Case 1 (1a & 1b), Case 2 (Lemma 6.1, Lemma 6.2 symbolic APs, Lemma 6.3 Case I & II).
    - Runs exact linear post-verification (Step 6) to return (decision, candidates, stats).
    """
    t_exp = stg_expand_term(stg_t, T_name)
    vertices, parent, children, v_mult, v_lin = build_T_lca(s)
    stats = {
        "max_sigma_in": 1, "case0": 0, "case1a": 0, "case1b": 0,
        "interior_exits": 0, "caseI": 0, "caseII": 0,
    }
    if not v_mult:
        return linear_submatch_oracle(s, t_exp), {()}, stats

    memo_t = {}
    term_exp = {A: stg_expand_term(stg_t, A, memo_t) for A in stg_t["T"]}
    candidates = set()

    # Case 0: Direct term nonterminals A in T_N(G_t)
    for A, tA in term_exp.items():
        sig = root_match(s, tA)
        if sig is not None:
            stats["case0"] += 1
            candidates.add(tuple((v, sig[v]) for v in v_mult))

    # Spine Matches: every production A -> C B of G_t
    for A, rule in stg_t["T"].items():
        if rule[0] != "comp":
            continue
        C_name, B_name = rule[1], rule[2]
        W_C = stg_expand_ctx(stg_t, C_name, memo_t)
        L = len(W_C)
        if L == 0:
            continue
        B_term = term_exp[B_name]
        Gamma = sorted(set(W_C), key=str)
        # Compute exact r_BWT(W_C^R $) to assert Lemma 5.1 bound at every vertex!
        r_bwt_WC = bwt_run_count_seq(tuple(reversed(W_C)))

        # Precompute strictly decreasing suffix sizes -> exact lookup for Lemma 6.1 Case B
        suffix_by_term = {}
        cur_t = B_term
        suffix_by_term[cur_t] = L
        prev_sz = term_size(cur_t)
        for k in range(L - 1, -1, -1):
            cur_t = apply_ctx_list((W_C[k],), cur_t)
            cur_sz = term_size(cur_t)
            assert cur_sz > prev_sz  # Strictly decreasing in k!
            prev_sz = cur_sz
            suffix_by_term[cur_t] = k

        # Depth in T_LCA vertices for Lemma 5.1 bound check
        v_depth = {(): 0}
        for v in vertices:
            if v != ():
                v_depth[v] = v_depth[parent[v]] + 1

        enter = {(): {(): {}}}
        for u in vertices:
            if u not in enter:
                continue
            t_v = v_depth[u]
            # Assert Lemma 5.1(2) exact bound!
            assert len(enter[u]) <= len(Gamma) + t_v * (r_bwt_WC - 1)
            if len(enter[u]) > stats["max_sigma_in"]:
                stats["max_sigma_in"] = len(enter[u])

            u_node = get_subterm(s, u)
            assert u_node[0] == "app"
            u_sym, u_ch = u_node[1], u_node[2]
            out_u_count = 0

            for pref_u, sig_u in enter[u].items():
                # Case 1a: spine hits B right at vertex u (d + |u| == L)
                if len(pref_u) <= L and W_C[L - len(pref_u) : L] == pref_u:
                    cand = complete_from_ground_subterm(s, u, B_term, sig_u, v_mult)
                    if cand is not None:
                        stats["case1a"] += 1
                        candidates.add(cand)

                for gamma in Gamma:
                    _, g_sym, g_h, g_ch = gamma
                    if g_sym != u_sym or len(g_ch) != len(u_ch):
                        continue
                    pref_u1 = pref_u + (gamma,)
                    if not substr_exists(pref_u1, W_C):
                        continue

                    sig_next = dict(sig_u)
                    ok = True
                    for h_idx in range(len(u_ch)):
                        if h_idx == g_h:
                            continue
                        sig_next = root_match(u_ch[h_idx], g_ch[h_idx], sig_next)
                        if sig_next is None:
                            ok = False
                            break
                    if not ok:
                        continue
                    out_u_count += 1

                    # Case 1b: spine exits T_LCA at vertex u
                    if g_h not in children[u]:
                        if all(v in sig_next for v in v_mult):
                            stats["case1b"] += 1
                            candidates.add(tuple((v, sig_next[v]) for v in v_mult))
                        continue

                    # Edge step: e = (u -> v)
                    v = children[u][g_h]
                    s_inst = subst_term_tree(s, sig_next)
                    E_e = extract_edge_ground_contexts(s_inst, u, v)
                    Delta = len(E_e)

                    full_pref_v = pref_u1 + E_e
                    if substr_exists(full_pref_v, W_C):
                        if v not in enter:
                            enter[v] = {}
                        enter[v][full_pref_v] = sig_next

                    if Delta == 0:
                        continue

                    # Case 2: Interior edge exit on edge e = (u -> v)
                    P_tau = pref_u1
                    LP = len(P_tau)

                    # Lemma 6.1: Collect exit targets (M*, A'_term, r_shift)
                    exit_targets = [(L, B_term, 0)]  # Case A
                    seen_D = set()
                    for alpha in E_e:
                        _, _, a_h, a_ch = alpha
                        for idx, c in enumerate(a_ch):
                            if idx != a_h:
                                seen_D.add(c)
                    for D in seen_D:
                        if D in suffix_by_term:
                            k_star = suffix_by_term[D]
                            if k_star >= 1:
                                M_star = k_star - 1
                                gm = W_C[M_star]
                                _, _, gm_h, gm_ch = gm
                                for j_dir in range(len(gm_ch)):
                                    if j_dir != gm_h:
                                        exit_targets.append((M_star, gm_ch[j_dir], 1))

                    for M_star, Apr_term, r_shift in exit_targets:
                        stats["interior_exits"] += 1
                        # r = 0 directly
                        if M_star - LP >= 0 and W_C[M_star - LP : M_star] == P_tau:
                            rem = match_ctx_prefix(E_e[r_shift:Delta], Apr_term)
                            if rem is not None:
                                cand = complete_from_ground_subterm(s, v, rem, sig_next, v_mult)
                                if cand is not None:
                                    candidates.add(cand)

                        # Lemma 6.2: Purely symbolic dyadic AP decomposition of R_top!
                        U_str = W_C[:M_star]
                        aps = compute_r_top_symbolic(U_str, P_tau, E_e[: Delta - 1])
                        for r0, step, cnt in aps:
                            if cnt == 1:
                                rem = match_ctx_prefix(E_e[r0 + r_shift : Delta], Apr_term)
                                if rem is not None:
                                    cand = complete_from_ground_subterm(s, v, rem, sig_next, v_mult)
                                    if cand is not None:
                                        candidates.add(cand)
                                continue

                            # Lemma 6.3: Handle c = m (and c = 0 if m == 1) as singletons
                            m = cnt - 1
                            r_max = r0 + m * step
                            r0p = r0 + r_shift
                            rmaxp = r_max + r_shift
                            rem_last = match_ctx_prefix(E_e[rmaxp:Delta], Apr_term)
                            if rem_last is not None:
                                cand = complete_from_ground_subterm(s, v, rem_last, sig_next, v_mult)
                                if cand is not None:
                                    candidates.add(cand)
                            if m == 1:
                                rem0 = match_ctx_prefix(E_e[r0p:Delta], Apr_term)
                                if rem0 is not None:
                                    cand = complete_from_ground_subterm(s, v, rem0, sig_next, v_mult)
                                    if cand is not None:
                                        candidates.add(cand)
                                continue

                            m2 = m - r_shift
                            rmaxp2 = r0p + m2 * step
                            Q = E_e[r0p : r0p + step]
                            for c_chk in range(m2):
                                assert E_e[r0p + c_chk * step : r0p + (c_chk + 1) * step] == Q
                            T_tail = E_e[rmaxp2:Delta]

                            h_max, R_rem = peel_max_Q(Q, Apr_term)
                            K_max = 0
                            while (K_max + 1) * step <= len(T_tail) and T_tail[K_max * step : (K_max + 1) * step] == Q:
                                K_max += 1
                            T_rest = T_tail[K_max * step :]
                            is_caseII = len(T_rest) < step and Q[: len(T_rest)] == T_rest

                            if not is_caseII:
                                stats["caseI"] += 1
                                # Case I: k = K_max
                                if h_max - m2 <= K_max <= h_max:
                                    rem = match_ctx_prefix(T_rest, R_rem)
                                    if rem is not None:
                                        cand = complete_from_ground_subterm(s, v, rem, sig_next, v_mult)
                                        if cand is not None:
                                            candidates.add(cand)
                                # Case I: k > K_max (hole-direction divergence at t*)
                                t_star = lcp_seq(T_rest, Q)
                                if t_star < min(len(T_rest), step):
                                    a1 = T_rest[t_star]
                                    a2 = Q[t_star]
                                    if a1[1] == a2[1] and len(a1[3]) == len(a2[3]) and a1[2] != a2[2]:
                                        D2 = a2[3][a1[2]]
                                        rem = match_ctx_prefix(T_rest[t_star + 1 :], D2)
                                        if rem is not None:
                                            cand = complete_from_ground_subterm(s, v, rem, sig_next, v_mult)
                                            if cand is not None:
                                                candidates.add(cand)
                            else:
                                stats["caseII"] += 1
                                a_exp = K_max
                                b_len = len(T_rest)
                                Q_pref = T_rest
                                Q_suf = Q[b_len:]
                                # Case II: k = K_max
                                if h_max - m2 <= a_exp <= h_max:
                                    rem = match_ctx_prefix(Q_pref, R_rem)
                                    if rem is not None:
                                        cand = complete_from_ground_subterm(s, v, rem, sig_next, v_mult)
                                        if cand is not None:
                                            candidates.add(cand)
                                # Case II: k in [k_lo, k_hi]
                                k_lo = max(a_exp + 1, h_max - m2)
                                k_hi = h_max
                                if k_lo <= k_hi:
                                    def q_inf(idx):
                                        if idx < len(Q_suf):
                                            return Q_suf[idx]
                                        return Q[(idx - len(Q_suf)) % step]

                                    def D_of_k(k_val):
                                        return len(Q_suf) + (k_val - a_exp - 1) * step

                                    cur_v = v
                                    cur_sig = dict(sig_next)
                                    while True:
                                        depth_v = len(cur_v) - len(v)
                                        if depth_v >= len(Q_suf) and (depth_v - len(Q_suf)) % step == 0:
                                            k_eq = a_exp + 1 + (depth_v - len(Q_suf)) // step
                                            if k_lo <= k_eq <= k_hi:
                                                cand = complete_from_ground_subterm(s, cur_v, R_rem, cur_sig, v_mult)
                                                if cand is not None:
                                                    candidates.add(cand)

                                        g_v = q_inf(depth_v)
                                        node_v = get_subterm(s, cur_v)
                                        if node_v[0] != "app" or node_v[1] != g_v[1] or len(node_v[2]) != len(g_v[3]):
                                            break
                                        h_dir = g_v[2]
                                        ok_v = True
                                        for idx, ch_v in enumerate(node_v[2]):
                                            if idx == h_dir:
                                                continue
                                            cur_sig = root_match(ch_v, g_v[3][idx], cur_sig)
                                            if cur_sig is None:
                                                ok_v = False
                                                break
                                        if not ok_v:
                                            break

                                        if h_dir not in children[cur_v]:
                                            if all(vv in cur_sig for vv in v_mult):
                                                candidates.add(tuple((vv, cur_sig[vv]) for vv in v_mult))
                                            break

                                        nxt_v = children[cur_v][h_dir]
                                        s_inst2 = subst_term_tree(s, cur_sig)
                                        E_ej = extract_edge_ground_contexts(s_inst2, cur_v, nxt_v)
                                        lcp_len = 0
                                        while lcp_len < len(E_ej) and E_ej[lcp_len] == q_inf(depth_v + 1 + lcp_len):
                                            lcp_len += 1

                                        upper_D = min(depth_v + 1 + lcp_len, len(nxt_v) - len(v) - 1)
                                        if upper_D >= len(Q_suf) and upper_D > depth_v:
                                            k_cand = min(k_hi, a_exp + 1 + (upper_D - len(Q_suf)) // step)
                                            if k_cand >= k_lo and D_of_k(k_cand) > depth_v:
                                                off = D_of_k(k_cand) - (depth_v + 1)
                                                rem = match_ctx_prefix(E_ej[off:], R_rem)
                                                if rem is not None:
                                                    cand = complete_from_ground_subterm(s, nxt_v, rem, cur_sig, v_mult)
                                                    if cand is not None:
                                                        candidates.add(cand)

                                        if lcp_len < len(E_ej):
                                            a_edge = E_ej[lcp_len]
                                            a_per = q_inf(depth_v + 1 + lcp_len)
                                            if a_edge[1] == a_per[1] and len(a_edge[3]) == len(a_per[3]) and a_edge[2] != a_per[2]:
                                                A_dbl = a_per[3][a_edge[2]]
                                                rem = match_ctx_prefix(E_ej[lcp_len + 1 :], A_dbl)
                                                if rem is not None:
                                                    cand = complete_from_ground_subterm(s, nxt_v, rem, cur_sig, v_mult)
                                                    if cand is not None:
                                                        candidates.add(cand)
                                            break
                                        cur_v = nxt_v

            # Assert Lemma 5.1(2) outgoing bound!
            assert out_u_count <= len(Gamma) + (t_v + 1) * (r_bwt_WC - 1)

    # Step 6: Exact linear post-verification for each candidate sigma in widehat{Sigma}_mult!
    decision = False
    for cand in candidates:
        sig_dict = dict(cand)
        s_lin = subst_term_tree(s, sig_dict)
        if linear_submatch_oracle(s_lin, t_exp):
            decision = True
            break
    return decision, candidates, stats


def verify_theorem1_suite():
    def check_instance(name, stg_t, T_name, s):
        t_exp = stg_expand_term(stg_t, T_name)
        true_sat, true_sols, _ = brute_force_sigma_mult(s, t_exp)
        got_sat, cands, stats = solve_stg_theorem1(stg_t, T_name, s)
        assert got_sat == true_sat, (name, got_sat, true_sat)
        assert true_sols.issubset(cands), (name, len(true_sols - cands))
        return true_sat, len(true_sols), len(cands), stats

    A_, B_, C_ = ("app", "a", ()), ("app", "b", ()), ("app", "c", ())
    AA = ("app", "f", (A_, A_))
    CC = ("app", "f", (C_, C_))
    X, Y, Z, W = ("var", "x"), ("var", "y"), ("var", "z"), ("var", "w")

    def chain(lst, tail):
        cur = tail
        for sym, h, side in reversed(lst):
            cur = ("app", sym, (cur, side) if h == 0 else (side, cur))
        return cur

    # 1. Adversarial Suite (Case A/B, Case I hole divergence, Case II all 3 phases + nested e1 + hole divergence, ternary+unary, UNSAT)
    # 1a. Case B teleportation, p=3, all phases b=0,1,2, partial R_rem match, nested edge e1
    stgA = {
        "T": {
            "a": ("app", "a", ()), "b": ("app", "b", ()), "c": ("app", "c", ()),
            "aa": ("app", "f", ("a", "a")), "bb": ("app", "f", ("b", "b")),
            "R0": ("app", "f", ("c", "bb")), "R1": ("app", "f", ("b", "R0")),
            "Apr": ("comp", "Q6_rot", "R1"), "T": ("comp", "W_main", "aa"),
        },
        "C": {
            "Fa": ("actx", "f", 1, ("aa", None)), "Fb": ("actx", "f", 1, ("b", None)),
            "Fc": ("actx", "f", 1, ("c", None)), "Q1": ("concat", "Fa", "Fb"),
            "Q3": ("concat", "Q1", "Fc"), "Qrot1": ("concat", "Fb", "Fc"),
            "Qrot3": ("concat", "Qrot1", "Fa"), "Qr2": ("concat", "Qrot3", "Qrot3"),
            "Qr4": ("concat", "Qr2", "Qr2"), "Q6_rot": ("concat", "Qr4", "Qr2"),
            "Q2x": ("concat", "Q3", "Q3"), "Q4x": ("concat", "Q2x", "Q2x"),
            "Q8": ("concat", "Q4x", "Q4x"), "Q12": ("concat", "Q8", "Q4x"),
            "Exit": ("actx", "f", 0, (None, "Apr")), "W_main": ("concat", "Q12", "Exit"),
        },
    }
    Q3_list = [("f", 1, AA), ("f", 1, B_), ("f", 1, C_)]
    hand_caseI = 0
    hand_caseII = 0
    for b_phase in (0, 1, 2):
        edge0 = [("f", 1, B_), ("f", 1, C_)] + Q3_list * 9 + Q3_list[:b_phase]
        q_from_b = Q3_list[b_phase:] + Q3_list * 4
        e1_pref = q_from_b[1:6]
        cur_p = (b_phase + 7) % 3
        pad = []
        while cur_p != 1:
            pad.append(Q3_list[cur_p])
            cur_p = (cur_p + 1) % 3
        sA = ("app", "f", (("app", "f", (X, X)),
              chain(edge0, ("app", "f", (Y, chain(e1_pref,
                    ("app", "f", (Y, chain(pad, ("app", "f", (Z, ("app", "f", (C_, ("app", "f", (Z, Z)))))))))))))))
        sat, tr, _, st = check_instance("caseB_p3_b" + str(b_phase), stgA, "T", sA)
        assert sat is True and tr >= 1 and st["caseII"] >= 1
        hand_caseII += st["caseII"]

    # 1b. Case I (p=2) hole-direction divergence at T_rest[t*]
    stgB = {
        "T": {
            "a": ("app", "a", ()), "b": ("app", "b", ()), "c": ("app", "c", ()),
            "aa": ("app", "f", ("a", "a")), "cc": ("app", "f", ("c", "c")),
            "Rrem": ("app", "g", ("c", "c")), "B": ("comp", "Q16", "Rrem"),
            "T": ("comp", "Q16", "B"),
        },
        "C": {
            "Fa": ("actx", "f", 1, ("aa", None)), "Fb": ("actx", "f", 1, ("cc", None)),
            "Q2": ("concat", "Fa", "Fb"), "Q4": ("concat", "Q2", "Q2"),
            "Q8": ("concat", "Q4", "Q4"), "Q16": ("concat", "Q8", "Q8"),
        },
    }
    RREM_B = ("app", "g", (C_, C_))
    Q2_list = [("f", 1, AA), ("f", 1, CC)]
    edgeB = [("f", 1, CC)] + Q2_list * 8 + [("f", 1, AA), ("f", 0, RREM_B)]
    sB = ("app", "f", (("app", "f", (X, X)), chain(edgeB, ("app", "f", (Y, Y)))))
    satB, _, _, stB = check_instance("caseI_hole_div", stgB, "T", sB)
    assert satB is True and stB["caseI"] >= 1
    hand_caseI += stB["caseI"]

    # 1c. Case II hole-direction divergence inside nested edge e1
    D_tail = ("app", "f", (AA, ("app", "f", (CC, RREM_B))))
    sC = ("app", "f", (("app", "f", (X, X)),
          chain([("f", 1, CC)] + Q2_list * 8,
                ("app", "f", (("app", "f", (Y, Y)),
                 chain([("f", 1, CC), ("f", 1, AA), ("f", 0, D_tail)], ("app", "f", (Z, Z))))))))
    satC, _, _, stC = check_instance("caseII_e1_hole_div", stgB, "T", sC)
    assert satC is True and stC["caseII"] >= 1
    hand_caseII += stC["caseII"]

    # 1d. Ternary (arity 3) + Unary (arity 1) ranked alphabet with linear + non-linear vars + UNSAT check
    stgTU = {
        "T": {
            "a": ("app", "a", ()), "b": ("app", "b", ()),
            "ua": ("app", "u", ("a",)), "ub": ("app", "u", ("b",)),
            "Leaf": ("app", "h", ("ua", "b", "ua")),
            "T": ("comp", "C4", "Leaf"),
        },
        "C": {
            "U1": ("actx", "u", 0, (None,)),
            "H1": ("actx", "h", 1, ("ua", None, "ub")),
            "P2": ("concat", "H1", "U1"),
            "C2": ("concat", "P2", "P2"),
            "C4": ("concat", "C2", "C2"),
        },
    }
    UA = ("app", "u", (A_,))
    s_tu_sat = ("app", "h", (X, ("app", "u", (("app", "h", (X, W, ("app", "u", (Y,)))),)), ("app", "u", (Y,))))
    satTU, _, _, _ = check_instance("ternary_unary_sat", stgTU, "T", s_tu_sat)
    assert satTU is True
    s_tu_unsat = ("app", "h", (X, ("app", "u", (("app", "h", (X, W, ("app", "u", (X,)))),)), ("app", "u", (Y,))))
    satTU_u, _, _, _ = check_instance("ternary_unary_unsat", stgTU, "T", s_tu_unsat)
    assert satTU_u is False

    # 2. 300 Pseudorandom STGs (150 general mixed + 150 periodic-rich deep)
    rng = IntRNG(202612282)
    rand_passed = 0
    rand_sat = 0
    rand_unsat = 0
    rand_cI = 0
    rand_cII = 0

    for trial in range(150):
        stg = {"T": {"a": ("app", "a", ()), "b": ("app", "b", ())}, "C": {}}
        t_names = ["a", "b"]
        c_names = []
        n_actx = rng.randint(2, 4)
        for i in range(n_actx):
            cn = "C" + str(i)
            h = rng.randint(0, 1)
            side = rng.choice(t_names)
            stg["C"][cn] = ("actx", "f", h, (None, side) if h == 0 else (side, None))
            c_names.append(cn)
        for i in range(n_actx, n_actx + rng.randint(2, 4)):
            cn = "C" + str(i)
            c1 = rng.choice(c_names)
            c2 = c1 if rng.randint(0, 1) == 0 else rng.choice(c_names)
            stg["C"][cn] = ("concat", c1, c2)
            c_names.append(cn)
            if len(stg_expand_ctx(stg, cn)) > 55:
                stg["C"][cn] = ("concat", c_names[0], c_names[1 % len(c_names)])
        for i in range(rng.randint(3, 5)):
            tn = "T" + str(i)
            if rng.randint(0, 2) == 0:
                stg["T"][tn] = ("app", "f", (rng.choice(t_names), rng.choice(t_names)))
            else:
                stg["T"][tn] = ("comp", rng.choice(c_names), rng.choice(t_names))
            if term_size(stg_expand_term(stg, tn)) > 300:
                stg["T"][tn] = ("app", "f", (rng.choice(t_names[:2]), rng.choice(t_names[:2])))
            t_names.append(tn)
        T_root = t_names[-1]
        t_exp = stg_expand_term(stg, T_root)

        all_p = [p for p in all_positions(t_exp) if term_size(get_subterm(t_exp, p)) >= 5]
        base = get_subterm(t_exp, rng.choice(all_p) if all_p else ())
        sub_counts = {}
        for q in all_positions(base):
            st_q = get_subterm(base, q)
            if term_size(st_q) <= 7:
                if st_q not in sub_counts:
                    sub_counts[st_q] = []
                sub_counts[st_q].append(q)
        rep = [st_q for st_q, qs in sub_counts.items() if len(qs) >= 2]
        rng.shuffle(rep)
        rep_map = {st_q: "x" + str(i) for i, st_q in enumerate(rep[: min(3, len(rep))])}
        lin_b = [rng.randint(0, 2)]

        def abstract_t(cur):
            if cur in rep_map and rng.randint(0, 4) <= 3:
                return ("var", rep_map[cur])
            if cur[0] == "app" and len(cur[2]) == 2:
                if lin_b[0] > 0 and rng.randint(0, 6) == 0:
                    lin_b[0] -= 1
                    return ("var", "y" + str(lin_b[0]))
                return ("app", cur[1], (abstract_t(cur[2][0]), abstract_t(cur[2][1])))
            return cur

        s_pat = abstract_t(base)
        if rng.randint(0, 4) == 0 and s_pat[0] == "app" and len(s_pat[2]) == 2:
            s_pat = ("app", "f", (s_pat[2][0], ("app", "f", (s_pat[2][1], ("app", "a", ())))))
        sat, _, _, st = check_instance("rand_mix_" + str(trial), stg, T_root, s_pat)
        rand_passed += 1
        if sat:
            rand_sat += 1
        else:
            rand_unsat += 1
        rand_cI += st["caseI"]
        rand_cII += st["caseII"]

    for trial in range(150):
        stg = {"T": {"a": ("app", "a", ()), "b": ("app", "b", ()), "c": ("app", "c", ())}, "C": {}}
        t_names = ["a", "b", "c"]
        c_names = []
        for i in range(3):
            h = rng.randint(0, 1)
            side = rng.choice(t_names)
            stg["C"]["C" + str(i)] = ("actx", "f", h, (None, side) if h == 0 else (side, None))
            c_names.append("C" + str(i))
        cur_c = rng.choice(c_names)
        for j in range(rng.randint(0, 2)):
            nxt = "P" + str(j)
            stg["C"][nxt] = ("concat", cur_c, rng.choice(c_names[:3]))
            cur_c = nxt
            c_names.append(nxt)
        for j in range(3):
            nxt = "D" + str(j)
            stg["C"][nxt] = ("concat", cur_c, cur_c)
            cur_c = nxt
            c_names.append(nxt)
        stg["T"]["R"] = ("app", "f", (rng.choice(t_names), rng.choice(t_names)))
        stg["T"]["Apr"] = ("comp", cur_c, "R")
        h_ex = rng.randint(0, 1)
        stg["C"]["Ex"] = ("actx", "f", h_ex, (None, "Apr") if h_ex == 0 else ("Apr", None))
        stg["C"]["Main"] = ("concat", cur_c, "Ex")
        stg["T"]["T"] = ("comp", "Main", rng.choice(t_names))
        t_exp = stg_expand_term(stg, "T")

        all_p = [p for p in all_positions(t_exp) if 12 <= term_size(get_subterm(t_exp, p)) <= 80]
        if not all_p:
            continue
        base = get_subterm(t_exp, rng.choice(all_p))
        sub_counts = {}
        for q in all_positions(base):
            st_q = get_subterm(base, q)
            if term_size(st_q) <= 5:
                if st_q not in sub_counts:
                    sub_counts[st_q] = []
                sub_counts[st_q].append(q)
        rep = [st_q for st_q, qs in sub_counts.items() if len(qs) >= 2]
        if not rep:
            continue
        rng.shuffle(rep)
        chosen = rep[: min(3, len(rep))]
        var_pos_map = {}
        for idx_v, st_v in enumerate(chosen):
            qs_s = sorted(sub_counts[st_v], key=len)
            pick = [qs_s[0], qs_s[-1]]
            for q in pick:
                if not any(q[: len(p2)] == p2 or p2[: len(q)] == q for p2 in var_pos_map):
                    var_pos_map[q] = "x" + str(idx_v)

        def apply_vm(cur, pref=()):
            if pref in var_pos_map:
                return ("var", var_pos_map[pref])
            if cur[0] == "app":
                return ("app", cur[1], tuple(apply_vm(c, pref + (i,)) for i, c in enumerate(cur[2])))
            return cur

        s_pat = apply_vm(base)
        sat, _, _, st = check_instance("rand_per_" + str(trial), stg, "T", s_pat)
        rand_passed += 1
        if sat:
            rand_sat += 1
        else:
            rand_unsat += 1
        rand_cI += st["caseI"]
        rand_cII += st["caseII"]

    return 7, rand_passed, rand_sat, rand_unsat, hand_caseI + rand_cI, hand_caseII + rand_cII


def main():
    nodes = ast_self_audit(__file__)
    sz0, sz10, ok_a, ok_b, ok_c = verify_primary_source_checks()
    bwt_lens, ccsm_n = verify_bwt_lemmas_and_ccsm()
    rtop_n = verify_lemma_6_2()
    hand_n, rand_n, r_sat, r_unsat, tot_cI, tot_cII = verify_theorem1_suite()

    print(
        f"AST_SELF_AUDIT=PASS nodes={nodes} | "
        f"RTA12_149_STG_OK ex21_sz0={sz0} ex21_sz10={sz10} "
        f"match_sat={ok_a} match_unsat={ok_b} match_g4={ok_c} strong_comp_nonassoc=True | "
        f"BWT_CCSM_OK lengths={bwt_lens} ccsm_exact={ccsm_n} | "
        f"RTOP_SYMBOLIC_OK exact={rtop_n} | "
        f"THM1_STG_P_OK hand={hand_n} rand={rand_n} (sat={r_sat},unsat={r_unsat}) "
        f"caseI_hits={tot_cI} caseII_hits={tot_cII} | ALL_CHECKS_PASSED"
    )
    sys.exit(0)


if __name__ == "__main__":
    main()
