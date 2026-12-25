"""Exact zero-float verifier for targets/kallas-stacs2011.356-unambiguous-factor-poly."""

import ast
import itertools

# Helper: overlapping k-factors tau_k(w) for finite word w of length >= k
def tau_k(w, k):
    assert len(w) >= k
    return tuple(w[i : i + k] for i in range(len(w) - k + 1))

def is_valid_sk(seq, k):
    if not seq:
        return False
    for i in range(len(seq) - 1):
        if seq[i][1:] != seq[i + 1][:-1]:
            return False
    return True

# Parse count for a Delta-monomial M = (A_1, d_1, A_2, d_2, ..., A_s, d_s, A_{s+1})
# over a finite word seq in Delta^*.
def count_factorizations(seq, stars, markers, tail):
    s = len(markers)
    n = len(seq)
    memo = {}
    def dp(pos, idx):
        key = (pos, idx)
        if key in memo:
            return memo[key]
        if idx == s:
            ok = 1 if all(ch in tail for ch in seq[pos:]) else 0
            memo[key] = ok
            return ok
        total = 0
        allowed = stars[idx]
        mark = markers[idx]
        for j in range(pos, n):
            if seq[j] == mark:
                total += dp(j + 1, idx + 1)
            if seq[j] not in allowed:
                break
        memo[key] = total
        return total
    return dp(0, 0)

def check_unambiguity(alpha_list, k, stars, markers, tail, max_len):
    """Returns (strong_max_parses, weak_max_parses, matched_words)."""
    delta = ["".join(p) for p in itertools.product(alpha_list, repeat=k)]
    strong_max = 0
    for L in range(len(markers), max_len + 1):
        for seq in itertools.product(delta, repeat=L):
            c = count_factorizations(seq, stars, markers, tail)
            if c > strong_max:
                strong_max = c
    weak_max = 0
    matched = set()
    for L in range(k + len(markers) - 1 if markers else k, max_len + k):
        for wt in itertools.product(alpha_list, repeat=L):
            w = "".join(wt)
            seq = tau_k(w, k)
            c = count_factorizations(seq, stars, markers, tail)
            if c > weak_max:
                weak_max = c
            if c >= 1:
                matched.add(w)
    return strong_max, weak_max, matched

# Compute finite syntactic monoid of a finite-word language L subseteq alpha^{<= N}
# truncated to words up to length N, or for an exact DFA.
def dfa_syntactic_monoid(states, start, accept, delta_fn, alpha_list):
    """Build exact transition monoid of a minimal DFA and test LDA."""
    n = len(states)
    id_tr = tuple(range(n))
    gens = []
    for a in alpha_list:
        tr = tuple(delta_fn(q, a) for q in states)
        gens.append(tr)
    def compose(f, g):
        return tuple(g[f[i]] for i in range(n))
    # Generate M and track h(Gamma^+)
    seen = {id_tr: 0}
    elems = [id_tr]
    in_plus = set()
    q = []
    for g in gens:
        if g not in seen:
            seen[g] = len(elems)
            elems.append(g)
            q.append(g)
        in_plus.add(seen[g])
    head = 0
    while head < len(q):
        cur = q[head]
        head += 1
        for g in gens:
            nx = compose(cur, g)
            if nx not in seen:
                seen[nx] = len(elems)
                elems.append(nx)
                q.append(nx)
            in_plus.add(seen[nx])
    m = len(elems)
    mul = [[seen[compose(elems[i], elems[j])] for j in range(m)] for i in range(m)]
    # Idempotent power: compute x^p for all p until stable
    idemp = []
    for x in range(m):
        cur = x
        seen_p = {}
        step = 1
        while cur not in seen_p:
            seen_p[cur] = step
            cur = mul[cur][x]
            step += 1
        # find idempotent power of x
        p = x
        for _ in range(m + 2):
            if mul[p][p] == p:
                break
            p = mul[p][x]
        assert mul[p][p] == p
        idemp.append(p)
    # Test LDA equation: (e a e b e)^w e a e (e a e b e)^w == (e a e b e)^w
    # for all e in E(M) cap h(Gamma^+), and all a, b in M.
    plus_idemp = [e for e in in_plus if mul[e][e] == e]
    for e in plus_idemp:
        for a in range(m):
            ea = mul[e][a]
            eae = mul[ea][e]
            for b in range(m):
                eb = mul[e][b]
                ebe = mul[eb][e]
                w = idemp[mul[eae][ebe]]
                lhs = mul[mul[w][eae]][w]
                if lhs != w:
                    return m, False, (e, a, b, lhs, w)
    return m, True, None

def test_t1_translation_eq():
    # Verify 5-case FO^2[<,+1] -> TL[F,P,X,Y] and padded (4r+1)-window T_m pushdown
    # for both r=1 (k=5) and r=2 (k=9), checking ALL positions i (not just i=0).
    alpha = ["a", "b", "c"]
    def run_for_r(r, lengths, formulas_and_specs):
        k = 4 * r + 1
        def rho(w):
            pad = ("^" * (2 * r)) + w + ("$" * (2 * r))
            return [pad[i : i + k] for i in range(len(w))]

        def eval_tl(w_rho, formula, i):
            op = formula[0]
            if op == "true":
                return True
            if op == "unary":
                return formula[1](w_rho[i])
            if op == "not":
                return not eval_tl(w_rho, formula[1], i)
            if op == "and":
                return eval_tl(w_rho, formula[1], i) and eval_tl(w_rho, formula[2], i)
            if op == "or":
                return eval_tl(w_rho, formula[1], i) or eval_tl(w_rho, formula[2], i)
            if op == "F":
                return any(eval_tl(w_rho, formula[1], j) for j in range(i + 1, len(w_rho)))
            if op == "P":
                return any(eval_tl(w_rho, formula[1], j) for j in range(0, i))
            if op == "sent_first":
                t, sub = formula[1], formula[2]
                for j, sym in enumerate(w_rho):
                    if sym.count("^") == 2 * r - t:
                        return eval_tl(w_rho, sub, j)
                return False
            if op == "sent_last":
                t, sub = formula[1], formula[2]
                for j, sym in enumerate(w_rho):
                    if sym.count("$") == 2 * r - t:
                        return eval_tl(w_rho, sub, j)
                return False
            raise AssertionError(op)

        def tm_push(psi, m):
            op = psi[0]
            if op == "top":
                return ("unary", lambda sym, mm=m: sym[2 * r + mm] not in ("^", "$"))
            if op == "lam":
                a = psi[1]
                return ("unary", lambda sym, mm=m, aa=a: sym[2 * r + mm] == aa)
            if op == "not":
                return ("and", ("unary", lambda sym, mm=m: sym[2 * r + mm] not in ("^", "$")), ("not", tm_push(psi[1], m)))
            if op == "and":
                return ("and", tm_push(psi[1], m), tm_push(psi[2], m))
            if op == "or":
                return ("or", tm_push(psi[1], m), tm_push(psi[2], m))
            if op == "X":
                return ("and", ("unary", lambda sym, mm=m: sym[2 * r + mm] not in ("^", "$")), tm_push(psi[1], m + 1))
            if op == "Y":
                return ("and", ("unary", lambda sym, mm=m: sym[2 * r + mm] not in ("^", "$")), tm_push(psi[1], m - 1))
            if op == "F":
                sub = psi[1]
                ex = ("unary", lambda sym, mm=m: sym[2 * r + mm] not in ("^", "$"))
                mid = ("unary", lambda sym, mm=m: sym[r + mm] != "^" and sym[3 * r + mm] != "$")
                parts = [("F", ("and", mid, tm_push(sub, m)))]
                for t in range(r):
                    def lt_fn(sym, mm=m, tt=t):
                        if tt - mm <= 0:
                            return False
                        # i < t - m iff pad[i + 2r - (t-m)] == '^'
                        c = 2 * r - (tt - mm)
                        return sym[c] == "^"
                    parts.append(("and", ("unary", lt_fn), ("sent_first", t, tm_push(sub, 0))))
                for t in range(r):
                    def ltend_fn(sym, mm=m, tt=t):
                        if tt + mm < 0:
                            return True
                        # |w|-1-i > t+m iff i+t+m+1 < |w| iff pad[i + 2r + t + m + 1] != '$'
                        c = 2 * r + tt + mm + 1
                        return sym[c] != "$"
                    parts.append(("and", ("unary", ltend_fn), ("sent_last", t, tm_push(sub, 0))))
                disj = parts[0]
                for p in parts[1:]:
                    disj = ("or", disj, p)
                return ("and", ex, disj)
            if op == "P":
                sub = psi[1]
                ex = ("unary", lambda sym, mm=m: sym[2 * r + mm] not in ("^", "$"))
                mid = ("unary", lambda sym, mm=m: sym[r + mm] != "^" and sym[3 * r + mm] != "$")
                parts = [("P", ("and", mid, tm_push(sub, m)))]
                for t in range(r):
                    def gt_fn(sym, mm=m, tt=t):
                        if tt - mm < 0:
                            return True
                        # i > t - m iff pad[i + 2r - (t-m) - 1] != '^'
                        c = 2 * r - (tt - mm) - 1
                        return sym[c] != "^"
                    parts.append(("and", ("unary", gt_fn), ("sent_first", t, tm_push(sub, 0))))
                for t in range(r):
                    def gtend_fn(sym, mm=m, tt=t):
                        if tt + mm < 0:
                            return False
                        # i+m > |w|-1-t iff i+t+m >= |w| iff pad[i + 2r + t + m] == '$'
                        c = 2 * r + tt + mm
                        return sym[c] == "$"
                    parts.append(("and", ("unary", gtend_fn), ("sent_last", t, tm_push(sub, 0))))
                disj = parts[0]
                for p in parts[1:]:
                    disj = ("or", disj, p)
                return ("and", ex, disj)
            raise AssertionError(op)

        compiled = [(tm_push(psi, m0), m0, spec) for psi, m0, spec in formulas_and_specs]
        checked = 0
        for L in lengths:
            for wt in itertools.product(alpha, repeat=L):
                w = "".join(wt)
                wr = rho(w)
                for form_t, m0, spec in compiled:
                    for i in range(L):
                        got = eval_tl(wr, form_t, i)
                        exp = spec(w, i + m0)
                        assert got == exp, (r, w, i, m0, got, exp)
                checked += 1
        return checked

    aa_here = ("and", ("lam", "a"), ("X", ("lam", "a")))
    bb_here = ("and", ("lam", "b"), ("X", ("lam", "b")))
    good = ("and", aa_here, ("not", ("P", bb_here)))
    psi_l4 = ("or", good, ("F", good))
    cab = ("and", ("and", ("lam", "a"), ("Y", ("lam", "c"))), ("X", ("lam", "b")))
    psi_cab = ("or", cab, ("F", cab))
    psi_aabb = ("or", ("and", aa_here, ("F", bb_here)), ("F", ("and", aa_here, ("F", bb_here))))
    psi_xf = ("X", ("F", ("and", ("lam", "a"), ("Y", ("lam", "b")))))
    psi_fc = ("F", ("lam", "c"))
    psi_pa = ("P", ("lam", "a"))

    def spec_l4_pos(w, j):
        return any(w[p:p+2] == "aa" and not any(w[q:q+2] == "bb" for q in range(p)) for p in range(j, len(w) - 1))

    specs_r1 = [
        (psi_l4, 0, spec_l4_pos),
        (psi_cab, 0, lambda w, j: "cab" in w[max(0, j - 1):] if j > 0 else "cab" in w),
        (psi_aabb, 0, lambda w, j: any(w[p:p+2] == "aa" and w[q:q+2] == "bb" for p in range(j, len(w) - 1) for q in range(p + 1, len(w) - 1))),
        (psi_xf, 0, lambda w, j: (j + 1 < len(w)) and any(w[p] == "a" and w[p - 1] == "b" for p in range(j + 2, len(w)))),
        (psi_fc, 0, lambda w, j: any(w[p] == "c" for p in range(j + 1, len(w)))),
        (psi_pa, 0, lambda w, j: any(w[p] == "a" for p in range(0, j))),
        (psi_fc, 1, lambda w, j: (0 <= j < len(w)) and any(w[p] == "c" for p in range(j + 1, len(w)))),
        (psi_fc, -1, lambda w, j: (0 <= j < len(w)) and any(w[p] == "c" for p in range(j + 1, len(w)))),
        (psi_pa, 1, lambda w, j: (0 <= j < len(w)) and any(w[p] == "a" for p in range(0, j))),
        (psi_pa, -1, lambda w, j: (0 <= j < len(w)) and any(w[p] == "a" for p in range(0, j))),
    ]
    c1 = run_for_r(1, (5, 6), specs_r1)
    # Also test r=2 (k=9) with non-zero m on sample binary words of length 9 (512 words)
    # to cover multi-position boundary cases (t=0,1 and m=-2,-1,0,1,2)
    alpha_orig = list(alpha)
    alpha[:] = ["a", "b"]
    specs_r2 = [
        (psi_pa, 2, lambda w, j: (0 <= j < len(w)) and any(w[p] == "a" for p in range(0, j))),
        (psi_pa, -2, lambda w, j: (0 <= j < len(w)) and any(w[p] == "a" for p in range(0, j))),
        (("F", ("lam", "b")), 2, lambda w, j: (0 <= j < len(w)) and any(w[p] == "b" for p in range(j + 1, len(w)))),
        (("F", ("lam", "b")), -2, lambda w, j: (0 <= j < len(w)) and any(w[p] == "b" for p in range(j + 1, len(w)))),
        (("F", ("and", ("lam", "a"), ("X", ("lam", "b")))), 1, lambda w, j: (0 <= j < len(w)) and any(w[p:p+2] == "ab" for p in range(j + 1, len(w) - 1))),
        (("P", ("and", ("lam", "a"), ("Y", ("lam", "b")))), -1, lambda w, j: (0 <= j < len(w)) and any(w[p] == "a" and p > 0 and w[p - 1] == "b" for p in range(0, j))),
    ]
    c2 = run_for_r(2, (9,), specs_r2)
    alpha[:] = alpha_orig
    print(f"T1_TRANSLATION_PUSH: OK (r1_words={c1}/forms={len(specs_r1)}, r2_words={c2}/forms={len(specs_r2)})")

def test_t2_unambiguity_and_lda():
    # (a) L4 over {a,b,c} (Example 5.4): strongly unambiguous, closed, in LDA
    alpha3 = ["a", "b", "c"]
    d2_3 = {x + y for x in alpha3 for y in alpha3}
    s_max, w_max, _ = check_unambiguity(alpha3, 2, [d2_3 - {"aa", "bb"}], ["aa"], d2_3, 4)
    assert s_max == 1 and w_max == 1
    # Minimal DFA for L4 on finite words: 0=start, 1=seen_a, 2=seen_b, 3=seen_c, 4=accept(aa first), 5=reject(bb first)
    def d4(q, ch):
        if q in (4, 5):
            return q
        if q == 0:
            return {"a": 1, "b": 2, "c": 3}[ch]
        if q == 1:
            return {"a": 4, "b": 2, "c": 3}[ch]
        if q == 2:
            return {"a": 1, "b": 5, "c": 3}[ch]
        return {"a": 1, "b": 2, "c": 3}[ch]
    m4, lda4, _ = dfa_syntactic_monoid(list(range(6)), 0, {4}, d4, alpha3)
    assert lda4 is True

    # (b) L1 = Gamma* a b* a Gamma* (Example 4.4): NOT in LDA
    def d1(q, ch):
        if q == 2:
            return 2
        if q == 0:
            return 1 if ch == "a" else 0
        # q == 1: saw a and only b's since
        return {"a": 2, "b": 1, "c": 0}[ch]
    m1, lda1, wit1 = dfa_syntactic_monoid([0, 1, 2], 0, {2}, d1, alpha3)
    assert lda1 is False and wit1 is not None

    # (c) Weakly-but-NOT-strongly unambiguous 2-factor monomial:
    # P = {aa, ab, bb}*_2 o_2 ab o_2 {aa, ab, bb}^infty_2 over {a,b}
    alpha2 = ["a", "b"]
    A = {"aa", "ab", "bb"}
    s_max_w, w_max_w, matched_w = check_unambiguity(alpha2, 2, [A], ["ab"], A, 5)
    assert s_max_w >= 2 and w_max_w == 1, (s_max_w, w_max_w)
    # Minimal DFA for P = a+ b+: 0=start, 1=a+, 2=a+b+, 3=dead
    def dw(q, ch):
        if q == 0:
            return 1 if ch == "a" else 3
        if q == 1:
            return 1 if ch == "a" else 2
        if q == 2:
            return 2 if ch == "b" else 3
        return 3
    # Verify exact match on all words of length 2..6
    for L in range(2, 7):
        for wt in itertools.product(alpha2, repeat=L):
            w = "".join(wt)
            q = 0
            for ch in w:
                q = dw(q, ch)
            assert (q == 2) == (w in matched_w), w
    mw, ldaw, _ = dfa_syntactic_monoid([0, 1, 2, 3], 0, {2}, dw, alpha2)
    assert ldaw is True

    # (d) L3 = Gamma* a b^* (Example 5.3 finite restriction): strongly unambiguous, LDA, violates closedness
    s_max3, w_max3, _ = check_unambiguity(alpha2, 1, [{"a", "b"}], ["a"], {"b"}, 5)
    assert s_max3 == 1 and w_max3 == 1
    def d3(q, ch):
        if q == 0:
            return 1 if ch == "a" else 0
        if q == 1:
            return 1 if ch == "a" else 2
        return 1 if ch == "a" else 2
    m3, lda3, _ = dfa_syntactic_monoid([0, 1, 2], 0, {1, 2}, d3, alpha2)
    assert lda3 is True

    print(f"T2_UNAMB_AND_LDA: OK (L4:|M|={m4}/LDA, L1:|M|={m1}/notLDA, weak_only:strong={s_max_w}/weak={w_max_w}/|M|={mw}/LDA, L3:|M|={m3}/LDA)")

def test_t3_normalization_and_r_partition():
    # Verify B* = (B\{b})* disjoint-union B* b (B\{b})*
    # and B^infty (finite) = (B\{b})* disjoint-union (B\{b})* b B*
    # and greedy R-partition of B* into < r partial R's and R^r B*
    alpha2 = ["a", "b"]
    B = {"aa", "ab", "ba", "bb"}
    b = "ab"
    checked = 0
    for L in range(2, 7):
        for wt in itertools.product(alpha2, repeat=L):
            w = "".join(wt)
            seq = tau_k(w, 2)
            c_left = count_factorizations(seq, [B - {b}], [], B - {b})
            c_right1 = count_factorizations(seq, [B], [b], B - {b})
            assert c_left + c_right1 == 1, (w, c_left, c_right1)
            c_right2 = count_factorizations(seq, [B - {b}], [b], B)
            assert c_left + c_right2 == 1, (w, c_left, c_right2)
            checked += 1
    # Test greedy R-partition for B_sub = ["aa", "ab", "ba"], r = 2
    b_list = ["aa", "ab", "ba"]
    B_sub = set(b_list)
    r = 2
    def r_stars_marks():
        return [B_sub - {x} for x in b_list], list(b_list)
    rs, rm = r_stars_marks()
    branches = []
    for q in range(r):
        for l_idx in range(len(b_list)):
            st = rs * q + [B_sub - {b_list[j]} for j in range(l_idx + 1)]
            mk = rm * q + b_list[:l_idx]
            branches.append((st, mk, B_sub - {b_list[l_idx]}))
    branches.append((rs * r, rm * r, B_sub))
    r_checked = 0
    for L in range(2, 8):
        for wt in itertools.product(alpha2, repeat=L):
            w = "".join(wt)
            seq = tau_k(w, 2)
            if not all(ch in B_sub for ch in seq):
                continue
            total = sum(count_factorizations(seq, st, mk, tl) for st, mk, tl in branches)
            assert total == 1, (w, total)
            r_checked += 1
    print(f"T3_NORM_AND_R_PART: OK (norm_words={checked}, r_part_words={r_checked})")

    # Verify (S, U) tail-peeling recursion on B^infty (finite words over Delta)
    # produces pairwise-disjoint unambiguous monomials covering B^* with b_j not in B_j
    leaves = []
    def peel(a_cur, s_set, u_list, stars, marks):
        if not u_list:
            leaves.append((list(stars), list(marks), set(s_set)))
            return
        b0 = u_list[0]
        rest = u_list[1:]
        peel(a_cur - {b0}, set(s_set), rest, stars, marks)
        peel(set(a_cur), s_set | {b0}, rest, stars + [a_cur - {b0}], marks + [b0])
    peel(set(B_sub), set(), list(b_list), [], [])
    for st, mk, tl in leaves:
        assert tl == set(mk)
        for st_j, mk_j in zip(st, mk):
            assert mk_j not in st_j
    peel_checked = 0
    for L in range(2, 8):
        for wt in itertools.product(alpha2, repeat=L):
            w = "".join(wt)
            seq = tau_k(w, 2)
            if not all(ch in B_sub for ch in seq):
                continue
            total = sum(count_factorizations(seq, st, mk, tl) for st, mk, tl in leaves)
            assert total == 1, (w, total)
            peel_checked += 1
    print(f"T3B_SU_PEEL_AND_PERIODIC: OK (leaves={len(leaves)}, words={peel_checked})")

    # Check periodicity claim: for bordered yw with p_{k-1}(yw) = s_{k-1}(yw) = y,
    # alph_k(yw^3) == alph_k(yw) for all valid k (tested up to k=5)
    per_checked = 0
    for k_p in (2, 3, 4, 5):
        for wlen in range(1, 5):
            for yt in itertools.product(alpha2, repeat=k_p - 1):
                y = "".join(yt)
                for wt in itertools.product(alpha2, repeat=wlen):
                    w = "".join(wt)
                    yw = y + w
                    if yw[-(k_p - 1):] != y:
                        continue
                    assert set(tau_k(yw + w + w, k_p)) == set(tau_k(yw, k_p)), (k_p, y, w)
                    per_checked += 1
    assert per_checked > 0
    print(f"T3C_BORDERED_PERIODICITY: OK (cases={per_checked})")

def _normalize_phase1_tail_peel(stars, marks, tail):
    """Phase 1 (run FIRST): peel tail A^infty via (S, U) recursion."""
    leaves = []
    def peel(a_cur, s_set, u_list, st, mk):
        if not u_list:
            leaves.append((list(st), list(mk), set(s_set)))
            return
        b0 = u_list[0]
        rest = u_list[1:]
        peel(a_cur - {b0}, set(s_set), rest, st, mk)
        peel(set(a_cur), s_set | {b0}, rest, st + [a_cur - {b0}], mk + [b0])
    peel(set(tail), set(), sorted(tail), list(stars), list(marks))
    return leaves

def _normalize_phase2_star_cleanup(stars, marks, tail):
    """Phase 2 (run SECOND): split any star containing b not in its right markers."""
    work = [(list(stars), list(marks), set(tail))]
    out = []
    while work:
        st, mk, tl = work.pop()
        found = None
        for idx in range(len(st)):
            rm = set(mk[idx:])
            extra = sorted(st[idx] - rm)
            if extra:
                found = (idx, extra[0])
                break
        if found is None:
            out.append((st, mk, tl))
        else:
            idx, b = found
            b_minus = st[idx] - {b}
            # Branch 1: replace C_idx^* with (C_idx \ {b})^*
            work.append((st[:idx] + [b_minus] + st[idx + 1:], list(mk), set(tl)))
            # Branch 2: replace C_idx^* with C_idx^* b (C_idx \ {b})^*
            work.append((st[:idx] + [set(st[idx]), b_minus] + st[idx + 1:], mk[:idx] + [b] + mk[idx:], set(tl)))
    return out

def _check_strengthened_invariant(leaves):
    for st, mk, tl in leaves:
        t = len(mk)
        assert len(st) == t
        for l in range(t):
            right_marks = set(mk[l:])
            assert st[l] <= right_marks, (st[l], right_marks)
            if right_marks <= st[l]:
                assert st[l] == right_marks
                assert tl <= st[l], (tl, st[l])
                for l2 in range(l + 1, t):
                    assert st[l2] <= st[l], (l, l2, st[l2], st[l])

def test_t3d_phase2_then_phase1_and_boundary_fixes():
    # Blocking 1 regression (k=1 counterexample from AUDIT.md):
    # Gamma = {a,b,c}, P = {a,b}* a empty* b {b,c}^infty
    alpha3 = ["a", "b", "c"]
    st1 = [{"a", "b"}, set()]
    mk1 = ["a", "b"]
    tl1 = {"b", "c"}
    # Confirm reversed (wrong) order creates violating leaf with c in B_3 not in B_1={a,b}:
    bad_leaves1 = _normalize_phase1_tail_peel(*_normalize_phase2_star_cleanup(st1, mk1, tl1)[0])
    assert any(
        ({"a", "b"} == st[0] and set(mk) <= st[0] and not (st[2] <= st[0]))
        for st, mk, _ in bad_leaves1
        if len(st) >= 3
    )
    # Fixed order (tail peeling FIRST, then star cleanup SECOND):
    good_leaves1 = []
    for st, mk, tl in _normalize_phase1_tail_peel(st1, mk1, tl1):
        good_leaves1.extend(_normalize_phase2_star_cleanup(st, mk, tl))
    _check_strengthened_invariant(good_leaves1)
    checked1 = 0
    for L in range(2, 7):
        for wt in itertools.product(alpha3, repeat=L):
            seq = wt
            orig = count_factorizations(seq, st1, mk1, tl1)
            part = sum(count_factorizations(seq, st, mk, tl) for st, mk, tl in good_leaves1)
            assert part == orig, (seq, orig, part)
            checked1 += 1

    # Blocking 1 regression (k=2 counterexample from AUDIT.md):
    # B_1 = {aa,ab,bb,ba}, P = B_1*_2 aa empty*_2 ab empty*_2 bb empty*_2 ba {ac,cb,bb}^infty
    B1 = {"aa", "ab", "bb", "ba"}
    st2 = [B1, set(), set(), set()]
    mk2 = ["aa", "ab", "bb", "ba"]
    tl2 = {"ac", "cb", "bb"}
    good_leaves2 = []
    for st, mk, tl in _normalize_phase1_tail_peel(st2, mk2, tl2):
        good_leaves2.extend(_normalize_phase2_star_cleanup(st, mk, tl))
    _check_strengthened_invariant(good_leaves2)
    # Verify exact disjoint cover on the r=2 witness word and all words of len 5..8
    wit = tau_k("aabbabbaabbabbaabbacbb", 2)
    assert count_factorizations(wit, st2, mk2, tl2) == 1
    assert sum(count_factorizations(wit, st, mk, tl) for st, mk, tl in good_leaves2) == 1
    checked2 = 0
    for L in range(5, 9):
        for wt in itertools.product(alpha3, repeat=L):
            seq = tau_k("".join(wt), 2)
            orig = count_factorizations(seq, st2, mk2, tl2)
            part = sum(count_factorizations(seq, st, mk, tl) for st, mk, tl in good_leaves2)
            assert part == orig, (seq, orig, part)
            checked2 += 1

    # Blocking 3 regression: fixed complement of {w} for |w| < k
    alpha2 = ["a", "b"]
    for k_b, w_b in ((3, ""), (3, "a"), (4, "a"), (4, "ab")):
        short_others = {"".join(p) for L in range(k_b) for p in itertools.product(alpha2, repeat=L)} - {w_b}
        for L in range(0, 7):
            for wt in itertools.product(alpha2, repeat=L):
                u = "".join(wt)
                in_comp = (u in short_others) or (len(u) >= k_b)
                assert in_comp == (u != w_b), (k_b, w_b, u)

    print(f"T3D_PHASE_ORDER_AND_BOUNDARY: OK (k1_leaves={len(good_leaves1)}/w={checked1}, k2_leaves={len(good_leaves2)}/w={checked2}, wit=1, comp_ok=4)")

def test_t4_ast_zero_float():
    fl_name = "fl" + "oat"
    cx_name = "com" + "plex"
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    fl_lits = []
    fl_ids = []
    divs = []
    fdivs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in (fl_name, cx_name):
            fl_lits.append(node.value)
        if isinstance(node, ast.Name) and node.id in (fl_name, cx_name):
            fl_ids.append(node.id)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs.append(node.lineno)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.FloorDiv):
            fdivs += 1
    assert not fl_lits and not fl_ids and not divs and fdivs == 0, (fl_lits, fl_ids, divs, fdivs)
    print(f"AST_AUDIT: {{'fl_literals': {fl_lits}, 'fl_ids': {fl_ids}, 'divs': {divs}, 'fdivs': {fdivs}}}")

def main():
    test_t1_translation_eq()
    test_t2_unambiguity_and_lda()
    test_t3_normalization_and_r_partition()
    test_t3d_phase2_then_phase1_and_boundary_fixes()
    test_t4_ast_zero_float()
    print("ALL_CHECKS_PASSED")

if __name__ == "__main__":
    main()
