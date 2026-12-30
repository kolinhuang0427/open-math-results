"""Pure-integer, stdlib-only, zero-float exact verification script for
notes/attack-3-proof.md (complete characterization and decidability of
morphisms generating infinite Lyndon words, settling Richomme DMTCS 9:2 (2007),
Section 10, p. 105).

Implements and verifies:
1. Strict zero-float AST self-audit (only ast, math, sys; zero float/complex
   constants; zero true-division '/' operators; zero float/complex/round calls).
2. Prefix-Nielsen Reduction and exact DAG decoding delay (Theorem 3.2) across
   100 deterministic pseudo-random (including erasing) morphisms.
3. Problem 6A (D0L-PREFIX, Theorem 4.1) and Problem 6B (D0L-LEX-DOMINANCE,
   Theorem 4.2) across 10 adversarial + 100 deterministic pseudo-random morphisms.
4. Problem 6C (2-variable seed-gap dominance, Theorem 5.1) across 13 tricky
   2-variable families covering Subcases I-A, I-B, II-1..II-5b(ii), including
   empty-C0 period-2 tau, P_GROW spillover, and preR > preL Subcase B3.
5. Complete end-to-end Lyndon decision procedure (Theorems 6.3, 7.2, 7.3) across
   42 curated benchmarks (including f_25 whose shortest violation has length > 8*10^8,
   plus R1 audit regressions B3 and N4) + 60 deterministic pseudo-random morphisms
   across Case A+B, Case B+B, and General-3.
6. Theorem C (Return-Word Order-Isomorphism characterization for primitive
   morphisms) across 9 primitive morphisms.
7. Theorem D structural counterexamples: delay family f_K (K=1..5), primitive
   ternary L(w)-order violation f(a)=aabc, f(b)=cab, f(c)=bac, and exact
   D0L-LEX-DOMINANCE reduction gadget across 9 instances (incl. B1 prefix cases).
"""

import ast
import math
import sys


# ==================== 0. Zero-Float AST Self-Audit ====================

def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = set()
    binops = set()
    augops = set()
    fconsts = 0
    open_calls = 0
    forbidden_calls = 0
    nodes = 0
    for nd in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(nd, ast.Import):
            for al in nd.names:
                imports.add(al.name)
        elif isinstance(nd, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(nd, ast.Constant) and isinstance(nd.value, (float, complex)):
            fconsts = fconsts + 1
        elif isinstance(nd, ast.BinOp):
            op_name = type(nd.op).__name__
            if op_name == "Div":
                raise AssertionError("True division '/' forbidden (zero-float audit)")
            binops.add(op_name)
        elif isinstance(nd, ast.AugAssign):
            op_name = type(nd.op).__name__
            if op_name == "Div":
                raise AssertionError("AugAssign '/=' forbidden (zero-float audit)")
            augops.add(op_name)
        elif isinstance(nd, ast.Call) and isinstance(nd.func, ast.Name):
            if nd.func.id == "open":
                open_calls = open_calls + 1
            elif nd.func.id in ("float", "complex", "round", "eval", "exec"):
                forbidden_calls = forbidden_calls + 1
    assert sorted(imports) == ["ast", "math", "sys"], sorted(imports)
    assert fconsts == 0
    assert forbidden_calls == 0
    assert open_calls == 1
    return sorted(imports), sorted(binops), sorted(augops), fconsts, open_calls, nodes


# ==================== 1. Deterministic Pure-Integer LCG & Helpers ====================

class IntLCG:
    def __init__(self, seed):
        self.state = seed & 0x7FFFFFFF

    def next_int(self):
        self.state = (1103515245 * self.state + 12345) & 0x7FFFFFFF
        return self.state

    def randint(self, lo, hi):
        return lo + (self.next_int() % (hi - lo + 1))

    def choice(self, seq):
        return seq[self.next_int() % len(seq)]


def lcm(a, b):
    if a == 0 or b == 0:
        return 0
    return (a * b) // math.gcd(a, b)


def ceil_div(a, b):
    assert b > 0
    return -((-a) // b)


def floor_div(a, b):
    assert b > 0
    return a // b


def apply_str(h, w):
    return "".join(h[c] for c in w)


def apply_tup(h, w):
    out = []
    for c in w:
        out.extend(h[c])
    return tuple(out)


def apply_tup_pref(h, w, max_len):
    out = []
    for c in w:
        out.extend(h[c])
        if len(out) >= max_len:
            return tuple(out[:max_len])
    return tuple(out)


def pow_tup_pref(M, C, w, k, max_len):
    lens = [{c: 1 for c in C}]
    for _ in range(k):
        prev = lens[-1]
        lens.append({c: sum(prev[ch] for ch in M[c]) for c in C})

    def extract(word, depth, need):
        if need <= 0 or not word:
            return []
        if depth == 0:
            return list(word[:need])
        out = []
        rem = need
        for ch in word:
            L = lens[depth][ch]
            if L == 0:
                continue
            if L <= rem:
                out.extend(extract(M[ch], depth - 1, L))
                rem -= L
            else:
                out.extend(extract(M[ch], depth - 1, rem))
                rem = 0
                break
        return out

    return tuple(extract(w, k, max_len))


def lcp_len(u, v):
    m = len(u) if len(u) < len(v) else len(v)
    i = 0
    while i < m and u[i] == v[i]:
        i += 1
    return i


def cmp_lex(u, v):
    if u < v:
        return -1
    if u > v:
        return 1
    return 0


def is_finite_lyndon(w):
    n = len(w)
    if n == 0:
        return False
    for i in range(1, n):
        if not (w < w[i:]):
            return False
    return True


def is_lyndon_prefix_duval(w):
    n = len(w)
    if n == 0:
        return True
    i = 0
    j = 1
    while j < n:
        if w[i] == w[j]:
            i += 1
            j += 1
        elif w[i] < w[j]:
            i = 0
            j += 1
        else:
            return False
    return True


def compose_tuple_morph(f, g):
    res = {}
    for a, tup in g.items():
        out = []
        for b in tup:
            out.extend(f[b])
        res[a] = tuple(out)
    return res


def pow_tuple_morph(M, C, k):
    res = {c: (c,) for c in C}
    base = M
    while k > 0:
        if k & 1:
            res = compose_tuple_morph(base, res)
        base = compose_tuple_morph(base, base)
        k >>= 1
    return res


def compose_str(h1, h2, dom):
    return {c: apply_str(h1, h2[c]) for c in dom}


def pow_str(h, dom, k):
    res = {c: c for c in dom}
    base = h
    while k > 0:
        if k & 1:
            res = compose_str(base, res, dom)
        base = compose_str(base, base, dom)
        k >>= 1
    return res


def pow_str_pref(G, w, k, max_len):
    # Exact prefix of G^k(w) of length min(|G^k(w)|, max_len) in O(k * max_len)
    # via pure integer length DP (handles erasing AND exponential morphisms!).
    A_keys = list(G.keys())
    lens = [{c: 1 for c in A_keys}]
    for _ in range(k):
        prev = lens[-1]
        lens.append({c: sum(prev[ch] for ch in G[c]) for c in A_keys})

    def extract(word, depth, need):
        if need <= 0 or not word:
            return ""
        if depth == 0:
            return word[:need]
        out = []
        rem = need
        for ch in word:
            L = lens[depth][ch]
            if L == 0:
                continue
            if L <= rem:
                out.append(extract(G[ch], depth - 1, L))
                rem -= L
            else:
                out.append(extract(G[ch], depth - 1, rem))
                rem = 0
                break
        return "".join(out)

    return extract(w, k, max_len)


def g_gap_str_pref(G, r, w1, p, k, max_len):
    out = []
    rem = max_len
    for j in range(k - 1):
        if rem <= 0:
            return "".join(out)
        seg = pow_str_pref(G, r, j, rem)
        out.append(seg)
        rem -= len(seg)
    if rem > 0:
        seg = pow_str_pref(G, w1, k - 1, rem)
        out.append(seg)
        rem -= len(seg)
    for j in range(k - 2, -1, -1):
        if rem <= 0:
            return "".join(out)
        seg = pow_str_pref(G, p, j, rem)
        out.append(seg)
        rem -= len(seg)
    return "".join(out)


def g_gap_tup(E, r, w1, p, k):
    parts_r = []
    cur = r
    for _ in range(k - 1):
        parts_r.extend(cur)
        cur = apply_tup(E, cur)
    mid = w1
    for _ in range(k - 1):
        mid = apply_tup(E, mid)
    parts_p = []
    cur = p
    for _ in range(k - 1):
        parts_p.append(cur)
        cur = apply_tup(E, cur)
    parts_p.reverse()
    out_p = []
    for seg in parts_p:
        out_p.extend(seg)
    return tuple(parts_r) + mid + tuple(out_p)


# ==================== 2. Prefix-Nielsen Reduction & Exact Delay (Thm 3.2) ====================

def nielsen_reduce(H, A):
    cur_A = list(A)
    cur_H = {c: tuple(H[c]) for c in A}
    betas = []
    alphas = []
    s = 0
    while True:
        C = list(cur_A)
        b_map = {c: cur_H[c] for c in C}
        a_map = {a: (a,) for a in cur_A}
        while True:
            erased = [c for c in C if len(b_map[c]) == 0]
            if erased:
                c = erased[0]
                C.remove(c)
                del b_map[c]
                for a in cur_A:
                    a_map[a] = tuple(x for x in a_map[a] if x != c)
                continue
            seen = {}
            dup = None
            for c in C:
                w = b_map[c]
                if w in seen:
                    dup = (seen[w], c)
                    break
                seen[w] = c
            if dup:
                x, y = dup
                C.remove(y)
                del b_map[y]
                for a in cur_A:
                    a_map[a] = tuple(x if z == y else z for z in a_map[a])
                continue
            pref = None
            for x in C:
                wx = b_map[x]
                lx = len(wx)
                for y in C:
                    if x != y and len(b_map[y]) >= lx and b_map[y][:lx] == wx:
                        pref = (x, y)
                        break
                if pref:
                    break
            if pref:
                x, y = pref
                b_map[y] = b_map[y][len(b_map[x]):]
                for a in cur_A:
                    nt = []
                    for z in a_map[a]:
                        if z == y:
                            nt.append(x)
                            nt.append(y)
                        else:
                            nt.append(z)
                    a_map[a] = tuple(nt)
                continue
            break
        if len(C) == len(cur_A):
            E = cur_H
            if not betas:
                beta_tot = {c: (c,) for c in cur_A}
                alpha_tot = {a: (a,) for a in A}
            else:
                beta_tot = betas[-1]
                for b_prev in reversed(betas[:-1]):
                    beta_tot = compose_tuple_morph(b_prev, beta_tot)
                alpha_tot = alphas[0]
                for a_next in alphas[1:]:
                    alpha_tot = compose_tuple_morph(a_next, alpha_tot)
            beta_tup = {c: beta_tot[c] for c in cur_A}
            return s, cur_A, E, beta_tup, alpha_tot
        else:
            betas.append(b_map)
            alphas.append(a_map)
            cur_H = compose_tuple_morph(a_map, b_map)
            cur_A = C
            s += 1


def exact_decoding_delay(h, C):
    if len(C) <= 1:
        return 0
    adj = {}
    start_edges = []
    for i, x in enumerate(C):
        hx = h[x]
        for j in range(i + 1, len(C)):
            hy = h[C[j]]
            L = lcp_len(hx, hy)
            if L < len(hx) and L < len(hy):
                start_edges.append((None, L))
            elif L == len(hx):
                assert L < len(hy)
                start_edges.append((hy[L:], L))
            else:
                assert L == len(hy) and L < len(hx)
                start_edges.append((hx[L:], L))
    stack = [st for st, _ in start_edges if st is not None]
    visited = set(stack)
    while stack:
        rem = stack.pop()
        edges = []
        for c in C:
            hc = h[c]
            L = lcp_len(rem, hc)
            if L < len(rem) and L < len(hc):
                edges.append((None, L))
            elif L == len(hc) and L < len(rem):
                nxt = rem[L:]
                edges.append((nxt, L))
                if nxt not in visited:
                    visited.add(nxt)
                    stack.append(nxt)
            elif L == len(rem) and L < len(hc):
                nxt = hc[L:]
                edges.append((nxt, L))
                if nxt not in visited:
                    visited.add(nxt)
                    stack.append(nxt)
            else:
                raise AssertionError("Cycle/non-injective in domino graph")
        adj[rem] = edges
    memo = {}
    visiting = set()

    def longest(st):
        if st is None:
            return 0
        if st in memo:
            return memo[st]
        if st in visiting:
            raise AssertionError("Cycle in domino graph")
        visiting.add(st)
        best = 0
        for nxt, w in adj[st]:
            val = w + longest(nxt)
            if val > best:
                best = val
        visiting.remove(st)
        memo[st] = best
        return best

    ans = 0
    for st, w in start_edges:
        val = w + longest(st)
        if val > ans:
            ans = val
    return ans


def build_F_data(E, C, beta_tup, order_map, extra_mult=1):
    C0 = set()
    for c in C:
        seen = set()
        cur = c
        ok = True
        while cur not in seen:
            seen.add(cur)
            if len(E[cur]) != 1:
                ok = False
                break
            cur = E[cur][0]
        if ok:
            C0.add(c)
    Cgrow = [c for c in C if c not in C0]
    p1 = 1
    for c in C0:
        cur = E[c][0]
        step = 1
        while cur != c:
            cur = E[cur][0]
            step += 1
        p1 = lcm(p1, step)
    E_p1 = pow_tuple_morph(E, C, p1)
    p2_mult = 1
    E2 = E_p1
    while any(len(E2[g]) < 2 for g in Cgrow):
        p2_mult += 1
        E2 = compose_tuple_morph(E_p1, E2)
    p2 = p1 * p2_mult
    tau2 = {}
    for g in Cgrow:
        for ch in E2[g]:
            if ch not in C0:
                tau2[g] = ch
                break
    cur_t = dict(tau2)
    m0 = 1
    while any(cur_t[cur_t[g]] != cur_t[g] for g in Cgrow):
        m0 += 1
        cur_t = {g: tau2[cur_t[g]] for g in Cgrow}
    p_base = p2 * m0
    p = lcm(p_base, extra_mult)
    F = pow_tuple_morph(E, C, p)
    p_pref = {}
    tau = {}
    t_tail = {}
    for g in Cgrow:
        w = F[g]
        i = 0
        while i < len(w) and w[i] in C0:
            i += 1
        p_pref[g] = w[:i]
        tau[g] = w[i]
        t_tail[g] = w[i + 1:]
    D_F = exact_decoding_delay(F, C)
    D_beta = exact_decoding_delay(beta_tup, C)
    beta_ord = {c: tuple(order_map[ch] for ch in beta_tup[c]) for c in C}
    return {
        "C": C, "C0": C0, "Cgrow": Cgrow, "p": p, "F": F, "E": E,
        "p_pref": p_pref, "tau": tau, "t_tail": t_tail,
        "D_F": D_F, "D_beta": D_beta, "beta_tup": beta_tup, "beta_ord": beta_ord,
        "max_F": max((len(F[c]) for c in C), default=1),
    }


def pref_orbit(F, W, L):
    cur = W[:L]
    seen = {}
    seq = []
    while cur not in seen:
        seen[cur] = len(seq)
        seq.append(cur)
        nxt = []
        for c in cur:
            nxt.extend(F[c])
            if len(nxt) >= L:
                break
        cur = tuple(nxt[:L])
    pre = seen[cur]
    per = len(seq) - pre
    return pre, per, seq


def exact_pref_orbit(F, W, L):
    pre, per, seq = pref_orbit(F, W, L + 1)
    return pre, per, [(s[:L], len(s) <= L) for s in seq]


def get_periodic_val(pre, per, seq, k):
    if k < pre:
        return seq[k]
    return seq[pre + ((k - pre) % per)]


def cmp_beta_from_prefs(fd, P_U, exact_U, P_V, exact_V):
    if len(P_U) == 0 and len(P_V) == 0:
        return 0
    if len(P_U) == 0:
        return -1
    if len(P_V) == 0:
        return 1
    beta_ord = fd["beta_ord"]
    bU = []
    for c in P_U:
        bU.extend(beta_ord[c])
    bV = []
    for c in P_V:
        bV.extend(beta_ord[c])
    L = lcp_len(bU, bV)
    if L < len(bU) and L < len(bV):
        return -1 if bU[L] < bV[L] else 1
    if L == len(bU) and L == len(bV):
        if exact_U and exact_V:
            return 0
        if exact_U and not exact_V:
            return -1
        if not exact_U and exact_V:
            return 1
        raise AssertionError("Both truncated yet beta equal beyond D_beta")
    if L == len(bU):
        assert exact_U
        return -1
    assert exact_V
    return 1


# ==================== 3. Problems 6A & 6B (Theorems 4.1 & 4.2) ====================

def tail_L_orbit(fd, g, rest, L):
    F = fd["F"]
    tau = fd["tau"]
    t_tail = fd["t_tail"]
    h = tau[g]
    th = t_tail[h]
    tg = t_tail[g]
    base = tg + apply_tup(F, rest)
    if len(th) > 0:
        seq = [((), True)]
        mid = ()
        end = base
        th_pow = th
        for _ in range(1, L + 3):
            full = (h,) + mid + end
            seq.append((full[:L], len(full) <= L))
            if len(mid) < L + 1:
                mid = (mid + th_pow)[:L + 1]
            th_pow = apply_tup(F, th_pow)[:L + 1]
            end = apply_tup(F, end)[:L + 1]
        return L + 2, 1, seq
    pre_b, per_b, seq_b = exact_pref_orbit(F, base, L)
    seq = [((), True)]
    for p_b, ex_b in seq_b:
        full = (h,) + p_b
        if ex_b and len(full) <= L:
            seq.append((full, True))
        else:
            seq.append((full[:L], False))
    return pre_b + 1, per_b, seq


def eval_F_cmp_at_m(fd, U, V, m):
    C0 = fd["C0"]
    F = fd["F"]
    D_beta = fd["D_beta"]
    p_pref = fd["p_pref"]
    tau = fd["tau"]
    t_tail = fd["t_tail"]
    Lb = D_beta + 1
    while True:
        L = lcp_len(U, V)
        U, V = U[L:], V[L:]
        if not U and not V:
            return 0
        if not U:
            return -1
        if not V:
            return 1
        if m == 0:
            return cmp_beta_from_prefs(fd, U, True, V, True)
        i = 0
        while i < len(U) and U[i] in C0:
            i += 1
        j = 0
        while j < len(V) and V[j] in C0:
            j += 1
        wU, hatU = U[:i], U[i:]
        wV, hatV = V[:j], V[j:]
        if wU and wV:
            preU, perU, seqU = exact_pref_orbit(F, U, Lb)
            preV, perV, seqV = exact_pref_orbit(F, V, Lb)
            pU, exU = get_periodic_val(preU, perU, seqU, m)
            pV, exV = get_periodic_val(preV, perV, seqV, m)
            return cmp_beta_from_prefs(fd, pU, exU, pV, exV)
        if hatU:
            gU, restU = hatU[0], hatU[1:]
            hU = tau[gU]
            Am = wU + p_pref[gU] + p_pref[hU] * (m - 1)
        else:
            Am = wU
        if hatV:
            gV, restV = hatV[0], hatV[1:]
            hV = tau[gV]
            Bm = wV + p_pref[gV] + p_pref[hV] * (m - 1)
        else:
            Bm = wV
        Lc = lcp_len(Am, Bm)
        if Lc < len(Am) and Lc < len(Bm):
            remA = Am[Lc:]
            remB = Bm[Lc:]
            if hatU:
                preL, perL, seqL = tail_L_orbit(fd, gU, restU, Lb)
                pL, exL = get_periodic_val(preL, perL, seqL, m)
                fullU = remA + pL
                pU_f, exU_f = fullU[:Lb], (exL and len(fullU) <= Lb)
            else:
                pU_f, exU_f = remA[:Lb], (len(remA) <= Lb)
            if hatV:
                preR, perR, seqR = tail_L_orbit(fd, gV, restV, Lb)
                pR, exR = get_periodic_val(preR, perR, seqR, m)
                fullV = remB + pR
                pV_f, exV_f = fullV[:Lb], (exR and len(fullV) <= Lb)
            else:
                pV_f, exV_f = remB[:Lb], (len(remB) <= Lb)
            return cmp_beta_from_prefs(fd, pU_f, exU_f, pV_f, exV_f)
        if len(Am) != len(Bm):
            if len(Am) > len(Bm):
                remA = Am[len(Bm):]
                if not hatV:
                    return 1
                if hatU:
                    preL, perL, seqL = tail_L_orbit(fd, gU, restU, Lb)
                    pL, exL = get_periodic_val(preL, perL, seqL, m)
                    fullU = remA + pL
                    pU_f, exU_f = fullU[:Lb], (exL and len(fullU) <= Lb)
                else:
                    pU_f, exU_f = remA[:Lb], (len(remA) <= Lb)
                preR, perR, seqR = tail_L_orbit(fd, gV, restV, Lb)
                pR, exR = get_periodic_val(preR, perR, seqR, m)
                return cmp_beta_from_prefs(fd, pU_f, exU_f, pR, exR)
            remB = Bm[len(Am):]
            if not hatU:
                return -1
            if hatV:
                preR, perR, seqR = tail_L_orbit(fd, gV, restV, Lb)
                pR, exR = get_periodic_val(preR, perR, seqR, m)
                fullV = remB + pR
                pV_f, exV_f = fullV[:Lb], (exR and len(fullV) <= Lb)
            else:
                pV_f, exV_f = remB[:Lb], (len(remB) <= Lb)
            preL, perL, seqL = tail_L_orbit(fd, gU, restU, Lb)
            pL, exL = get_periodic_val(preL, perL, seqL, m)
            return cmp_beta_from_prefs(fd, pL, exL, pV_f, exV_f)
        if not hatU and not hatV:
            return 0
        if not hatU:
            return -1
        if not hatV:
            return 1
        if hU != hV:
            preL, perL, seqL = tail_L_orbit(fd, gU, restU, Lb)
            preR, perR, seqR = tail_L_orbit(fd, gV, restV, Lb)
            pL, exL = get_periodic_val(preL, perL, seqL, m)
            pR, exR = get_periodic_val(preR, perR, seqR, m)
            return cmp_beta_from_prefs(fd, pL, exL, pR, exR)
        U = t_tail[gU] + apply_tup(F, restU)
        V = t_tail[gV] + apply_tup(F, restV)
        m -= 1


def get_inf_pref(base, per_w, length):
    if not per_w:
        return base
    if len(base) >= length:
        return base[:length]
    reps = (length - len(base)) // len(per_w) + 2
    return (base + per_w * reps)[:length]


def solve_terminal_F(fd, U, V):
    C0 = fd["C0"]
    F = fd["F"]
    D_beta = fd["D_beta"]
    p_pref = fd["p_pref"]
    tau = fd["tau"]
    Lb = D_beta + 1

    if len(U) == 0 and len(V) == 0:
        return 0, 1, [0]
    if len(U) == 0:
        return 0, 1, [-1]
    if len(V) == 0:
        return 0, 1, [1]

    i = 0
    while i < len(U) and U[i] in C0:
        i += 1
    wU, hatU = U[:i], U[i:]
    j = 0
    while j < len(V) and V[j] in C0:
        j += 1
    wV, hatV = V[:j], V[j:]

    def eval_direct(m):
        return eval_F_cmp_at_m(fd, U, V, m)

    if wU and wV:
        preU, perU, seqU = exact_pref_orbit(F, U, Lb)
        preV, perV, seqV = exact_pref_orbit(F, V, Lb)
        pre = max(preU, preV)
        per = lcm(perU, perV)
        seq = []
        for m in range(pre + per):
            pU, exU = get_periodic_val(preU, perU, seqU, m)
            pV, exV = get_periodic_val(preV, perV, seqV, m)
            seq.append(cmp_beta_from_prefs(fd, pU, exU, pV, exV))
        return pre, per, seq

    if not hatU or not hatV:
        swapped = False
        if not hatV:
            U, V = V, U
            wU, hatU, wV, hatV = wV, hatV, wU, hatU
            swapped = True
        gV, restV = hatV[0], hatV[1:]
        hV = tau[gV]
        p_gV = p_pref[gV]
        p_hV = p_pref[hV]
        if len(p_hV) == 0:
            L = lcp_len(wU, p_gV)
            if L == len(wU):
                res = (1, 1, [eval_F_cmp_at_m(fd, U, V, 0), -1])
            elif L < len(wU) and L < len(p_gV):
                wU_rem = wU[L:]
                pV_rem = p_gV[L:]
                preR, perR, seqR = tail_L_orbit(fd, gV, restV, Lb)
                pre = max(1, preR)
                per = perR
                seq = [eval_F_cmp_at_m(fd, U, V, 0)]
                for m in range(1, pre + per):
                    pR, exR = get_periodic_val(preR, perR, seqR, m)
                    fullV = pV_rem + pR
                    seq.append(cmp_beta_from_prefs(fd, wU_rem[:Lb], len(wU_rem) <= Lb, fullV[:Lb], exR and len(fullV) <= Lb))
                res = (pre, per, seq)
            else:
                wU_rem = wU[L:]
                preR, perR, seqR = tail_L_orbit(fd, gV, restV, Lb)
                pre = max(1, preR)
                per = perR
                seq = [eval_F_cmp_at_m(fd, U, V, 0)]
                for m in range(1, pre + per):
                    pR, exR = get_periodic_val(preR, perR, seqR, m)
                    seq.append(cmp_beta_from_prefs(fd, wU_rem[:Lb], len(wU_rem) <= Lb, pR, exR))
                res = (pre, per, seq)
        else:
            reps = (len(wU) + Lb + 2) // len(p_hV) + 2
            B_big = p_gV + p_hV * reps
            L = lcp_len(wU, B_big)
            if L == len(wU):
                m0 = 1
                while len(p_gV) + (m0 - 1) * len(p_hV) < len(wU):
                    m0 += 1
                seq = [eval_F_cmp_at_m(fd, U, V, m) for m in range(m0)] + [-1]
                res = (m0, 1, seq)
            else:
                m0 = 1
                while len(p_gV) + (m0 - 1) * len(p_hV) < L + Lb + 1:
                    m0 += 1
                wU_rem = wU[L:]
                bV_rem = B_big[L:L + Lb]
                c_inf = cmp_beta_from_prefs(fd, wU_rem[:Lb], len(wU_rem) <= Lb, bV_rem, False)
                seq = [eval_F_cmp_at_m(fd, U, V, m) for m in range(m0)] + [c_inf]
                res = (m0, 1, seq)
        if swapped:
            return res[0], res[1], [-x for x in res[2]]
        return res

    gU, restU = hatU[0], hatU[1:]
    gV, restV = hatV[0], hatV[1:]
    hU, hV = tau[gU], tau[gV]
    A1 = wU + p_pref[gU]
    pU = p_pref[hU]
    B1 = wV + p_pref[gV]
    pV = p_pref[hV]
    assert not (A1 == B1 and hU == hV)

    preL, perL, seqL = tail_L_orbit(fd, gU, restU, Lb)
    preR, perR, seqR = tail_L_orbit(fd, gV, restV, Lb)

    max_fw = max(len(A1), len(B1)) + len(pU) + len(pV) + Lb + 5
    A_big = get_inf_pref(A1, pU, max_fw)
    B_big = get_inf_pref(B1, pV, max_fw)
    L_dis = lcp_len(A_big, B_big)
    if L_dis < len(A_big) and L_dis < len(B_big):
        m0 = 1
        if pU:
            while len(A1) + (m0 - 1) * len(pU) < L_dis + Lb + 1:
                m0 += 1
        if pV:
            while len(B1) + (m0 - 1) * len(pV) < L_dis + Lb + 1:
                m0 += 1
        pre = max(m0, preL, preR)
        per = lcm(perL, perR)
        seq = [eval_direct(m) for m in range(pre)]
        for m in range(pre, pre + per):
            if pU:
                prefU, exU = A_big[L_dis:L_dis + Lb], False
            else:
                pL, exL = get_periodic_val(preL, perL, seqL, m)
                fullU = A1[L_dis:] + pL
                prefU, exU = fullU[:Lb], (exL and len(fullU) <= Lb)
            if pV:
                prefV, exV = B_big[L_dis:L_dis + Lb], False
            else:
                pR, exR = get_periodic_val(preR, perR, seqR, m)
                fullV = B1[L_dis:] + pR
                prefV, exV = fullV[:Lb], (exR and len(fullV) <= Lb)
            seq.append(cmp_beta_from_prefs(fd, prefU, exU, prefV, exV))
        return pre, per, seq

    if len(pU) != len(pV):
        swapped = False
        if len(pU) < len(pV):
            A1, B1 = B1, A1
            pU, pV = pV, pU
            preL, perL, seqL, preR, perR, seqR = preR, perR, seqR, preL, perL, seqL
            swapped = True
        m0 = 1
        while (len(A1) + (m0 - 1) * len(pU)) - (len(B1) + (m0 - 1) * len(pV)) < Lb + 1:
            m0 += 1
        pre = max(m0, preR)
        if pV:
            while len(B1) + (pre - 1) * len(pV) < len(A1):
                pre += 1
        per = lcm(perR, len(pU))
        seq = [eval_direct(m) for m in range(pre)]
        for m in range(pre, pre + per):
            posB = len(B1) + (m - 1) * len(pV)
            if posB >= len(A1):
                phase = (posB - len(A1)) % len(pU)
                reps = (phase + Lb) // len(pU) + 2
                prefU = (pU * reps)[phase:phase + Lb]
            else:
                reps = (posB + Lb) // len(pU) + 2
                prefU = (A1 + pU * reps)[posB:posB + Lb]
            pR, exR = get_periodic_val(preR, perR, seqR, m)
            c = cmp_beta_from_prefs(fd, prefU, False, pR, exR)
            seq.append(-c if swapped else c)
        return pre, per, seq

    if len(A1) != len(B1):
        swapped = False
        if len(A1) < len(B1):
            A1, B1 = B1, A1
            pU, pV = pV, pU
            preL, perL, seqL, preR, perR, seqR = preR, perR, seqR, preL, perL, seqL
            swapped = True
        diff = len(A1) - len(B1)
        if pU:
            reps = diff // len(pV) + 2
            delta = (pV * reps)[:diff]
        else:
            delta = A1[len(B1):]
        pre = max(1, preL, preR)
        per = lcm(perL, perR)
        seq = [eval_direct(m) for m in range(pre)]
        for m in range(pre, pre + per):
            pL, exL = get_periodic_val(preL, perL, seqL, m)
            pR, exR = get_periodic_val(preR, perR, seqR, m)
            fullU = delta + pL
            c = cmp_beta_from_prefs(fd, fullU[:Lb], exL and len(fullU) <= Lb, pR, exR)
            seq.append(-c if swapped else c)
        return pre, per, seq

    assert hU != hV
    pre = max(1, preL, preR)
    per = lcm(perL, perR)
    seq = [eval_direct(m) for m in range(pre)]
    for m in range(pre, pre + per):
        pL, exL = get_periodic_val(preL, perL, seqL, m)
        pR, exR = get_periodic_val(preR, perR, seqR, m)
        seq.append(cmp_beta_from_prefs(fd, pL, exL, pR, exR))
    return pre, per, seq


def buf_summary(W, C0, M0, L_buf):
    n = len(W)
    i = 0
    while i < min(n, L_buf):
        if W[i] in C0:
            j = i
            while j < n and W[j] in C0:
                j += 1
            if j - i > M0:
                return (W[:i + M0], "BARRIER")
            i = j
        else:
            i += 1
    if n <= L_buf:
        return (W, "EXACT")
    return (W[:L_buf], "TRUNC")


def is_case_5e(fd, U, V):
    if not U or not V:
        return False
    C0 = fd["C0"]
    max_F = fd["max_F"]
    p_pref = fd["p_pref"]
    tau = fd["tau"]
    i = 0
    while i < len(U) and U[i] in C0:
        i += 1
    j = 0
    while j < len(V) and V[j] in C0:
        j += 1
    if i > max_F or j > max_F or i == len(U) or j == len(V):
        return False
    wU, gU = U[:i], U[i]
    wV, gV = V[:j], V[j]
    return (wU + p_pref[gU] == wV + p_pref[gV]) and (tau[gU] == tau[gV])


def solve_6B_for_F(fd, u0, v0):
    C0 = fd["C0"]
    F = fd["F"]
    D_F = fd["D_F"]
    D_beta = fd["D_beta"]
    if not C0:
        L_buf = max(D_F, D_beta) + 1
        L = lcp_len(u0, v0)
        u, v = u0[L:], v0[L:]
        u_ex = (len(u) <= L_buf)
        v_ex = (len(v) <= L_buf)
        u_p = u if u_ex else u[:L_buf]
        v_p = v if v_ex else v[:L_buf]
        visited = {}
        seq = []
        q = 0
        while True:
            st = (u_p, u_ex, v_p, v_ex)
            if st in visited:
                q1 = visited[st]
                return q1, q - q1, seq
            visited[st] = q
            seq.append(cmp_beta_from_prefs(fd, u_p, u_ex, v_p, v_ex))
            if not u_p or not v_p:
                return q, 1, seq
            Fu = apply_tup(F, u_p)
            Fv = apply_tup(F, v_p)
            Lc = lcp_len(Fu, Fv)
            nu, nv = Fu[Lc:], Fv[Lc:]
            if u_ex:
                u_ex = (len(nu) <= L_buf)
                u_p = nu if u_ex else nu[:L_buf]
            else:
                u_p = nu[:L_buf]
            if v_ex:
                v_ex = (len(nv) <= L_buf)
                v_p = nv if v_ex else nv[:L_buf]
            else:
                v_p = nv[:L_buf]
            q += 1
    max_F = fd["max_F"]
    M0 = max(D_F + max_F + 1, D_beta + 1)
    L_buf = max((D_F + M0 + 1) * (M0 + 1), D_beta + 1)
    L = lcp_len(u0, v0)
    U, V = u0[L:], v0[L:]
    visited = {}
    prefix_cmps = []
    q = 0
    while True:
        if not is_case_5e(fd, U, V):
            pre_t, per_t, seq_t = solve_terminal_F(fd, U, V)
            return q + pre_t, per_t, prefix_cmps + seq_t
        st = (buf_summary(U, C0, M0, L_buf), buf_summary(V, C0, M0, L_buf))
        if st in visited:
            q1 = visited[st]
            return q1, q - q1, prefix_cmps
        visited[st] = q
        prefix_cmps.append(eval_F_cmp_at_m(fd, U, V, 0))
        FU = apply_tup(F, U)
        FV = apply_tup(F, V)
        L = lcp_len(FU, FV)
        U, V = FU[L:], FV[L:]
        q += 1


def solve_6B_with_cache(H, A, order_map=None):
    if order_map is None:
        order_map = {c: i for i, c in enumerate(A)}
    s, C, E, beta_tup, alpha = nielsen_reduce(H, A)
    H_tup = {c: tuple(H[c]) for c in A}
    fd = build_F_data(E, C, beta_tup, order_map) if C else None

    def query(u, v):
        init_seq = []
        cu, cv = tuple(u), tuple(v)
        for _ in range(s):
            ou = tuple(order_map[c] for c in cu)
            ov = tuple(order_map[c] for c in cv)
            init_seq.append(cmp_lex(ou, ov))
            cu = apply_tup(H_tup, cu)
            cv = apply_tup(H_tup, cv)
        if not C:
            return s, 1, init_seq + [0]
        p = fd["p"]
        au = tuple(z for ch in u for z in alpha[ch])
        av = tuple(z for ch in v for z in alpha[ch])
        res_orbits = []
        cur_u, cur_v = au, av
        for _ in range(p):
            res_orbits.append(solve_6B_for_F(fd, cur_u, cur_v))
            cur_u = apply_tup(E, cur_u)
            cur_v = apply_tup(E, cur_v)
        max_q_pre = max(o[0] for o in res_orbits)
        per_q = 1
        for o in res_orbits:
            per_q = lcm(per_q, o[1])
        pre = s + max_q_pre * p
        per = per_q * p
        seq = list(init_seq)
        for k in range(max_q_pre * p + per):
            q, r = divmod(k, p)
            o_pre, o_per, o_seq = res_orbits[r]
            seq.append(get_periodic_val(o_pre, o_per, o_seq, q))
        return pre, per, seq

    return query


def solve_6B(H, A, u, v, order_map=None):
    return solve_6B_with_cache(H, A, order_map)(u, v)


def solve_6A_prefix(H, A, x, y, include_zero=False):
    s, C, E, beta_tup, alpha = nielsen_reduce(H, A)
    H_tup = {c: tuple(H[c]) for c in A}
    cx, cy = tuple(x), tuple(y)
    for m in range(s):
        if (m > 0 or include_zero) and len(cx) <= len(cy) and cy[:len(cx)] == cx:
            return m
        cx = apply_tup(H_tup, cx)
        cy = apply_tup(H_tup, cy)
    if not C:
        return s if (s > 0 or include_zero) else 1
    order_map = {c: i for i, c in enumerate(A)}
    fd = build_F_data(E, C, beta_tup, order_map)
    assert len(fd["C0"]) == 0
    F = fd["F"]
    p = fd["p"]
    L_buf = max(fd["D_F"], fd["D_beta"]) + 1
    ax = tuple(z for ch in x for z in alpha[ch])
    ay = tuple(z for ch in y for z in alpha[ch])
    best_m = None
    cur_x, cur_y = ax, ay
    for r in range(p):
        L = lcp_len(cur_x, cur_y)
        u, v = cur_x[L:], cur_y[L:]
        u_ex = (len(u) <= L_buf)
        v_ex = (len(v) <= L_buf)
        u_p = u if u_ex else u[:L_buf]
        v_p = v if v_ex else v[:L_buf]
        seen = set()
        q = 0
        while True:
            m_val = s + q * p + r
            if m_val > 0 or include_zero:
                if len(u_p) == 0:
                    if best_m is None or m_val < best_m:
                        best_m = m_val
                    break
                if len(v_p) > 0 and u_ex:
                    bU = tuple(ch for c in u_p for ch in beta_tup[c])
                    bV = tuple(ch for c in v_p for ch in beta_tup[c])
                    if len(bU) <= len(bV) and bV[:len(bU)] == bU:
                        if best_m is None or m_val < best_m:
                            best_m = m_val
                        break
            if len(v_p) == 0 and len(u_p) > 0:
                break
            st = (u_p, u_ex, v_p, v_ex)
            if st in seen:
                break
            seen.add(st)
            Fu = apply_tup(F, u_p)
            Fv = apply_tup(F, v_p)
            Lc = lcp_len(Fu, Fv)
            nu, nv = Fu[Lc:], Fv[Lc:]
            if u_ex:
                u_ex = (len(nu) <= L_buf)
                u_p = nu if u_ex else nu[:L_buf]
            else:
                u_p = nu[:L_buf]
            if v_ex:
                v_ex = (len(nv) <= L_buf)
                v_p = nv if v_ex else nv[:L_buf]
            else:
                v_p = nv[:L_buf]
            q += 1
        cur_x = apply_tup(E, cur_x)
        cur_y = apply_tup(E, cur_y)
    return best_m


# ==================== 4. Problem 6C (Theorem 5.1) ====================

def exists_in_residue_ineq(a, b, c, bound_gt, n_min, l_min, mod_n, rn, mod_l, rl):
    n0 = n_min + ((rn - n_min) % mod_n)
    l0 = l_min + ((rl - l_min) % mod_l)
    if a > 0 or b > 0:
        return True
    return (a * n0 + b * l0 + c) > bound_gt


def solve_linear_diophantine_ray(a, b, rhs, n_min, l_min):
    assert b > 0
    if a == 0:
        if rhs % b != 0:
            return ("NONE",)
        l_val = rhs // b
        if l_val < l_min:
            return ("NONE",)
        return ("RAY_FIXED_L", n_min, l_val)
    if a > 0:
        sols = []
        max_n = floor_div(rhs - b * l_min, a)
        for n in range(n_min, max_n + 1):
            rem = rhs - a * n
            if rem >= b * l_min and rem % b == 0:
                sols.append((n, rem // b))
        if not sols:
            return ("NONE",)
        return ("FINITE", sols)
    a_pos = -a
    g = math.gcd(a_pos, b)
    if rhs % g != 0:
        return ("NONE",)

    def egcd(u, v):
        if v == 0:
            return (u, 1, 0)
        g0, x0, y0 = egcd(v, u % v)
        return (g0, y0, x0 - (u // v) * y0)

    _, x0, y0 = egcd(a_pos, b)
    mult = rhs // g
    n_base = -mult * x0
    l_base = mult * y0
    dn = b // g
    dl = a_pos // g
    k0 = max(ceil_div(n_min - n_base, dn), ceil_div(l_min - l_base, dl))
    return ("RAY", n_base + k0 * dn, dn, l_base + k0 * dl, dl)


def check_6B_all_strict_lt(fd, u0, v0, n_start=0):
    pre, per, seq = solve_6B_for_F(fd, u0, v0)
    for q in range(n_start, max(n_start, pre) + per):
        if get_periodic_val(pre, per, seq, q) != -1:
            return False
    return True


def solve_6C_inf_word_threshold(fd, u0, gen_inf_prefix):
    C0 = fd["C0"]
    F = fd["F"]
    D_F = fd["D_F"]
    D_beta = fd["D_beta"]
    max_F = fd["max_F"]
    p_pref = fd["p_pref"]
    tau = fd["tau"]
    Lb = D_beta + 1
    M0 = max(D_F + max_F + 1, D_beta + 1)
    L_buf = max((D_F + M0 + 1) * (M0 + 1), D_beta + 1)

    Z = gen_inf_prefix(len(u0) + L_buf + M0 + 5)
    P_len = lcp_len(u0, Z)
    if P_len == len(u0):
        return len(u0) + 1
    visited = {}
    q = 0
    cur_N = L_buf + M0 + 10

    def build_Vq(q_step, min_len):
        nonlocal cur_N
        while True:
            Z_pref = gen_inf_prefix(P_len + cur_N)[P_len:P_len + cur_N]
            cap = min_len + 20
            u_c = u0[P_len:]
            v_c = Z_pref
            ok = True
            for _ in range(q_step):
                u_c = apply_tup(F, u_c)
                need_v = len(u_c) + cap
                out_v = []
                for ch in v_c:
                    out_v.extend(F[ch])
                    if len(out_v) >= need_v:
                        break
                v_c = tuple(out_v)
                Lc = lcp_len(u_c, v_c)
                if Lc == len(v_c):
                    ok = False
                    break
                u_c = u_c[Lc:]
                v_c = v_c[Lc:]
            if ok and len(v_c) >= min_len:
                return u_c, v_c, cur_N
            cur_N = cur_N * 2 + min_len

    while True:
        U_q, V_q, used_N = build_Vq(q, L_buf + M0 + 10)
        if not is_case_5e(fd, U_q, V_q):
            need_extra = L_buf + M0 + 10
            while True:
                j = 0
                while j < len(V_q) and V_q[j] in C0:
                    j += 1
                if j + Lb + 2 <= len(V_q):
                    break
                need_extra = need_extra * 2
                U_q, V_q, used_N = build_Vq(q, need_extra)
            return P_len + used_N
        st = (buf_summary(U_q, C0, M0, L_buf), buf_summary(V_q, C0, M0, L_buf))
        if st in visited:
            return P_len + L_buf + M0 + 2
        visited[st] = q
        q += 1


def solve_6C_linear_C0(
    fd, n_start, l_start,
    A1, pU, preL, perL, seqL, hU,
    rQ, s0, pQ, s1, pW, c_n, c_l, c_0,
    preR, perR, seqR, d_n, d_l, d_0, hW,
    check_fixed_l_fn, check_fixed_n_fn
):
    D_beta = fd["D_beta"]
    Lb = D_beta + 1
    b_slope = len(rQ) + len(pQ) + c_l * len(pW)
    assert b_slope >= 1

    n_min = max(1, n_start, preL)
    if c_l == 0 and c_n > 0:
        while c_n * n_min + c_0 < 0:
            n_min += 1
    if d_l == 0 and d_n > 0:
        while d_n * n_min + d_0 < preR:
            n_min += 1
    l_min = max(1, l_start)
    while (c_l > 0 and c_n * n_min + c_l * l_min + c_0 < 0) or (d_l > 0 and d_n * n_min + d_l * l_min + d_0 < preR):
        l_min += 1
    for l_val in range(l_start, l_min):
        if not check_fixed_l_fn(l_val):
            return False
    for n_val in range(n_start, n_min):
        if not check_fixed_n_fn(n_val):
            return False

    if rQ:
        fw_len = len(A1) + len(pU) + len(rQ) + Lb + 5
        A_big = get_inf_pref(A1, pU, fw_len)
        R_big = get_inf_pref((), rQ, fw_len)
        L_dis = lcp_len(A_big, R_big)
        if L_dis < len(A_big) and L_dis < len(R_big):
            l1 = max(l_min, ceil_div(L_dis + Lb + 1, len(rQ)))
            for l_val in range(l_min, l1):
                if not check_fixed_l_fn(l_val):
                    return False
            return check_fixed_l_fn(l1)
        if not pU:
            l1 = max(l_min, ceil_div(len(A1) + Lb + 1, len(rQ)))
            for l_val in range(l_min, l1):
                if not check_fixed_l_fn(l_val):
                    return False
            return check_fixed_l_fn(l1)

    if not pU:
        if pQ:
            l1 = max(l_min, ceil_div(len(A1) + Lb + 1, len(pQ)))
            for l_val in range(l_min, l1):
                if not check_fixed_l_fn(l_val):
                    return False
            return check_fixed_l_fn(l1)
        l1 = max(l_min, ceil_div(len(A1) + Lb + 1, len(pW)) - c_n * n_min - c_0)
        for l_val in range(l_min, l1):
            if not check_fixed_l_fn(l_val):
                return False
        return check_fixed_l_fn(l1)

    def A_inf_at(pos, length):
        return get_inf_pref(A1, pU, pos + length)[pos:pos + length]

    if pQ:
        fw_len = len(A1) + len(s0) + len(pU) + len(pQ) + Lb + 5
        A_big = get_inf_pref(A1, pU, fw_len)
        S2_big = get_inf_pref(s0, pQ, fw_len)
        j1 = lcp_len(A_big, S2_big)
        if j1 < len(A_big) and j1 < len(S2_big):
            l1 = max(l_min, ceil_div(max(0, j1 + Lb + 1 - len(s0)), len(pQ)))
            for l_val in range(l_min, l1):
                if not check_fixed_l_fn(l_val):
                    return False
            l_min = l1
            a1 = -len(pU)
            b1 = len(rQ)
            c1 = j1 - len(A1) + len(pU)
            mod_n = lcm(perL, len(pU))
            for rn in range(mod_n):
                if exists_in_residue_ineq(a1, b1, c1, Lb, n_min, l_min, mod_n, rn, 1, 0):
                    n_rep = n_min + ((rn - n_min) % mod_n)
                    if b1 == 0 and (a1 * n_rep + c1 <= Lb):
                        continue
                    pL, exL = get_periodic_val(preL, perL, seqL, n_rep)
                    posA = len(A1) + (n_rep - 1) * len(pU)
                    if cmp_beta_from_prefs(fd, pL, exL, A_inf_at(posA, Lb), False) != -1:
                        return False
            if exists_in_residue_ineq(-a1, -b1, -c1, Lb, n_min, l_min, 1, 0, 1, 0):
                if cmp_beta_from_prefs(fd, A_big[j1:j1 + Lb], False, S2_big[j1:j1 + Lb], False) != -1:
                    return False
            for d in range(-Lb, Lb + 1):
                if b1 == 0:
                    rhs = d - c1
                    if rhs % a1 == 0:
                        nv = rhs // a1
                        if nv >= n_min and not check_fixed_n_fn(nv):
                            return False
                else:
                    sol = solve_linear_diophantine_ray(a1, b1, d - c1, n_min, l_min)
                    if sol[0] == "NONE":
                        continue
                    if sol[0] == "FINITE":
                        pairs = sol[1]
                    else:
                        _, n0, dn, l0, dl = sol
                        per_t = lcm(perL, len(pU))
                        pairs = [(n0 + dn * t, l0 + dl * t) for t in range(per_t)]
                    for nv, lv in pairs:
                        posA = len(A1) + (nv - 1) * len(pU)
                        posD = lv * len(rQ) + j1
                        pL, exL = get_periodic_val(preL, perL, seqL, nv)
                        if d >= 0:
                            prefV = (A_inf_at(posA, d) + S2_big[j1:j1 + Lb])[:Lb]
                            if cmp_beta_from_prefs(fd, pL, exL, prefV, False) != -1:
                                return False
                        else:
                            fullU = A_inf_at(posD, -d) + pL
                            if cmp_beta_from_prefs(fd, fullU[:Lb], exL and len(fullU) <= Lb, S2_big[j1:j1 + Lb], False) != -1:
                                return False
            return True

    if not pQ:
        s_tail = s0 + s1
        ph0 = 0
        len_prefix_l = len(rQ)
        len_prefix_c = 0
    else:
        s_tail = s1
        ph0 = len(s0)
        len_prefix_l = len(rQ) + len(pQ)
        len_prefix_c = len(s0)

    fw_len3 = len(A1) + ph0 + len(s_tail) + len(pU) + len(pW) + Lb + 5
    A_tail_big = A_inf_at(ph0, fw_len3)
    S3_big = get_inf_pref(s_tail, pW, fw_len3)
    j2 = lcp_len(A_tail_big, S3_big)
    if j2 < len(A_tail_big) and j2 < len(S3_big):
        if pW:
            if c_l == 1:
                l1 = max(l_min, ceil_div(max(0, j2 + Lb + 1 - len(s_tail)), len(pW)) - c_n * n_min - c_0)
                for lv in range(l_min, l1):
                    if not check_fixed_l_fn(lv):
                        return False
                l_min = l1
            elif c_n == 1:
                n1 = max(n_min, ceil_div(max(0, j2 + Lb + 1 - len(s_tail)), len(pW)) - c_0)
                for nv in range(n_min, n1):
                    if not check_fixed_n_fn(nv):
                        return False
                n_min = n1
        a2 = -len(pU)
        b2 = len_prefix_l
        c2 = len_prefix_c + j2 - len(A1) + len(pU)
        mod_n = lcm(perL, len(pU))
        for rn in range(mod_n):
            if exists_in_residue_ineq(a2, b2, c2, Lb, n_min, l_min, mod_n, rn, 1, 0):
                n_rep = n_min + ((rn - n_min) % mod_n)
                if b2 == 0 and (a2 * n_rep + c2 <= Lb):
                    continue
                pL, exL = get_periodic_val(preL, perL, seqL, n_rep)
                posA = len(A1) + (n_rep - 1) * len(pU)
                if cmp_beta_from_prefs(fd, pL, exL, A_inf_at(posA, Lb), False) != -1:
                    return False
        if pW:
            if exists_in_residue_ineq(-a2, -b2, -c2, Lb, n_min, l_min, 1, 0, 1, 0):
                if cmp_beta_from_prefs(fd, A_tail_big[j2:j2 + Lb], False, S3_big[j2:j2 + Lb], False) != -1:
                    return False
        else:
            for rn in range(perR):
                for rl in range(perR):
                    if exists_in_residue_ineq(-a2, -b2, -c2, Lb, n_min, l_min, perR, rn, perR, rl):
                        nv = n_min + ((rn - n_min) % perR)
                        lv = l_min + ((rl - l_min) % perR)
                        pR, exR = get_periodic_val(preR, perR, seqR, d_n * nv + d_l * lv + d_0)
                        fullV = s_tail[j2:] + pR
                        if cmp_beta_from_prefs(fd, A_tail_big[j2:j2 + Lb], False, fullV[:Lb], exR and len(fullV) <= Lb) != -1:
                            return False
        for d in range(-Lb, Lb + 1):
            if b2 == 0:
                rhs = d - c2
                if rhs % a2 == 0:
                    nv = rhs // a2
                    if nv >= n_min and not check_fixed_n_fn(nv):
                        return False
            else:
                sol = solve_linear_diophantine_ray(a2, b2, d - c2, n_min, l_min)
                if sol[0] == "NONE":
                    continue
                if sol[0] == "FINITE":
                    pairs = sol[1]
                else:
                    _, n0, dn, l0, dl = sol
                    per_t = lcm(lcm(perL, perR), len(pU))
                    pairs = [(n0 + dn * t, l0 + dl * t) for t in range(per_t)]
                for nv, lv in pairs:
                    posA = len(A1) + (nv - 1) * len(pU)
                    pL, exL = get_periodic_val(preL, perL, seqL, nv)
                    if pW:
                        remV, exV_rem = S3_big[j2:j2 + Lb], False
                    else:
                        pR, exR = get_periodic_val(preR, perR, seqR, d_n * nv + d_l * lv + d_0)
                        fullV = s_tail[j2:] + pR
                        remV, exV_rem = fullV[:Lb], (exR and len(fullV) <= Lb)
                    if d >= 0:
                        fullV2 = A_inf_at(posA, d) + remV
                        if cmp_beta_from_prefs(fd, pL, exL, fullV2[:Lb], exV_rem and len(fullV2) <= Lb) != -1:
                            return False
                    else:
                        fullU2 = A_tail_big[j2:j2 - d] + pL
                        if cmp_beta_from_prefs(fd, fullU2[:Lb], exL and len(fullU2) <= Lb, remV, exV_rem) != -1:
                            return False
        return True

    a = c_n * len(pW) - len(pU)
    b = len_prefix_l + c_l * len(pW)
    c = len_prefix_c + len(s_tail) + c_0 * len(pW) - len(A1) + len(pU)
    assert b == b_slope and b >= 1

    mod_n = lcm(perL, len(pU))
    for rn in range(mod_n):
        if exists_in_residue_ineq(a, b, c, Lb, n_min, l_min, mod_n, rn, 1, 0):
            n_rep = n_min + ((rn - n_min) % mod_n)
            pL, exL = get_periodic_val(preL, perL, seqL, n_rep)
            posA = len(A1) + (n_rep - 1) * len(pU)
            if cmp_beta_from_prefs(fd, pL, exL, A_inf_at(posA, Lb), False) != -1:
                return False

    while (l_min * len_prefix_l + len_prefix_c + len(s_tail) + (c_n * n_min + c_l * l_min + c_0) * len(pW)) < len(A1):
        if not check_fixed_l_fn(l_min):
            return False
        l_min += 1
    mod_nl = lcm(perR, len(pU))
    for rn in range(mod_nl):
        for rl in range(mod_nl):
            if exists_in_residue_ineq(-a, -b, -c, Lb, n_min, l_min, mod_nl, rn, mod_nl, rl):
                nv = n_min + ((rn - n_min) % mod_nl)
                lv = l_min + ((rl - l_min) % mod_nl)
                posB = lv * len_prefix_l + len_prefix_c + len(s_tail) + (c_n * nv + c_l * lv + c_0) * len(pW)
                pR, exR = get_periodic_val(preR, perR, seqR, d_n * nv + d_l * lv + d_0)
                if cmp_beta_from_prefs(fd, A_inf_at(posB, Lb), False, pR, exR) != -1:
                    return False

    for d in range(-Lb, Lb + 1):
        if d == 0 and hU == hW:
            assert a == 0
            rhs = -c
            if rhs % b == 0:
                l_star = rhs // b
                if l_star >= l_min and not check_fixed_l_fn(l_star):
                    return False
            continue
        sol = solve_linear_diophantine_ray(a, b, d - c, n_min, l_min)
        if sol[0] == "NONE":
            continue
        if sol[0] == "RAY_FIXED_L":
            if not check_fixed_l_fn(sol[2]):
                return False
            continue
        if sol[0] == "FINITE":
            pairs = sol[1]
        else:
            _, n0, dn, l0, dl = sol
            per_t = lcm(lcm(perL, perR), len(pU))
            pairs = [(n0 + dn * t, l0 + dl * t) for t in range(per_t)]
        for nv, lv in pairs:
            posA = len(A1) + (nv - 1) * len(pU)
            posB = lv * len_prefix_l + len_prefix_c + len(s_tail) + (c_n * nv + c_l * lv + c_0) * len(pW)
            pL, exL = get_periodic_val(preL, perL, seqL, nv)
            pR, exR = get_periodic_val(preR, perR, seqR, d_n * nv + d_l * lv + d_0)
            if d > 0:
                fullV = A_inf_at(posA, d) + pR
                if cmp_beta_from_prefs(fd, pL, exL, fullV[:Lb], exR and len(fullV) <= Lb) != -1:
                    return False
            elif d < 0:
                fullU = A_inf_at(posB, -d) + pL
                if cmp_beta_from_prefs(fd, fullU[:Lb], exL and len(fullU) <= Lb, pR, exR) != -1:
                    return False
            else:
                if cmp_beta_from_prefs(fd, pL, exL, pR, exR) != -1:
                    return False
    return True


def check_fixed_n_6C_core(fd, u_hat, r_hat, w1_hat, p_hat, beta_hat, k0, n_val):
    if not u_hat:
        return True
    F = fd["F"]
    E = fd["E"]
    C = fd["C"]
    C0 = fd["C0"]
    p_per = fd["p"]
    D_beta = fd["D_beta"]
    p_pref = fd["p_pref"]
    tau = fd["tau"]
    Lb = D_beta + 1

    if any(c not in C0 for c in r_hat):
        def gen_R(need_len):
            out = []
            cur = r_hat
            while len(out) < need_len:
                out.extend(cur)
                cur = apply_tup(E, cur)
            return tuple(out)

        K_read = solve_6C_inf_word_threshold(fd, u_hat, gen_R)
        K_star = k0
        lens_e = {c: 1 for c in C}
        tot = 0
        for _ in range(k0 - 1):
            tot += sum(lens_e[ch] for ch in r_hat)
            lens_e = {c: sum(lens_e[ch] for ch in E[c]) for c in C}
        while tot <= K_read:
            tot += sum(lens_e[ch] for ch in r_hat)
            lens_e = {c: sum(lens_e[ch] for ch in E[c]) for c in C}
            K_star += 1
        for k in range(k0, K_star + 1):
            vk = g_gap_tup(E, r_hat, w1_hat, p_hat, k) + beta_hat
            if eval_F_cmp_at_m(fd, u_hat, vk, n_val) != -1:
                return False
        return True

    i = 0
    while i < len(u_hat) and u_hat[i] in C0:
        i += 1
    if i == len(u_hat) or n_val == 0:
        c0_u_len = i
    else:
        gU = u_hat[i]
        hU = tau[gU]
        c0_u_len = i + len(p_pref[gU]) + (n_val - 1) * len(p_pref[hU])

    if r_hat:
        k1 = max(k0, ceil_div(c0_u_len + Lb + 2, len(r_hat)) + 1)
        for k in range(k0, k1 + 1):
            vk = g_gap_tup(E, r_hat, w1_hat, p_hat, k) + beta_hat
            if eval_F_cmp_at_m(fd, u_hat, vk, n_val) != -1:
                return False
        return True

    assert len(r_hat) == 0
    for rho in range(p_per):
        l_start = max(1, ceil_div(max(0, k0 - 1 - rho), p_per))
        if rho + 1 >= k0:
            vk = g_gap_tup(E, r_hat, w1_hat, p_hat, rho + 1) + beta_hat
            if eval_F_cmp_at_m(fd, u_hat, vk, n_val) != -1:
                return False
        w_rho = w1_hat
        for _ in range(rho):
            w_rho = apply_tup(E, w_rho)
        if not any(c not in C0 for c in w_rho):
            if not p_hat:
                vk = w_rho + beta_hat
                if eval_F_cmp_at_m(fd, u_hat, vk, n_val) != -1:
                    return False
            elif all(c in C0 for c in p_hat):
                k1 = max(k0, ceil_div(max(0, c0_u_len + Lb + 2 - len(w_rho)), len(p_hat)) + 1)
                l1 = max(l_start, ceil_div(max(0, k1 - 1 - rho), p_per))
                for l in range(l_start, l1 + 1):
                    vk = g_gap_tup(E, r_hat, w1_hat, p_hat, p_per * l + rho + 1) + beta_hat
                    if eval_F_cmp_at_m(fd, u_hat, vk, n_val) != -1:
                        return False
            else:
                p_rho = p_hat
                for _ in range(p_per + rho - 1):
                    p_rho = apply_tup(E, p_rho)
                j = 0
                while j < len(p_rho) and p_rho[j] in C0:
                    j += 1
                gP = p_rho[j]
                hP = tau[gP]
                if len(p_pref[hP]) > 0:
                    l1 = max(l_start, ceil_div(max(0, c0_u_len + Lb + 2 - len(w_rho) - j - len(p_pref[gP])), len(p_pref[hP])) + 2 - n_val)
                    for l in range(l_start, l1 + 1):
                        vk = g_gap_tup(E, r_hat, w1_hat, p_hat, p_per * l + rho + 1) + beta_hat
                        if eval_F_cmp_at_m(fd, u_hat, vk, n_val) != -1:
                            return False
                else:
                    u_n = u_hat
                    for _ in range(n_val):
                        u_n = apply_tup(F, u_n)
                    need = len(u_n) + Lb + 2
                    probe = min(need, max(16, 2 * Lb + 4))
                    while True:
                        preP, perP, seqP = pref_orbit(F, p_rho, probe)
                        l_grow = l_start
                        while len(w_rho) + len(get_periodic_val(preP, perP, seqP, n_val + l_grow - 1)) < probe:
                            l_grow += 1
                        need_bigger = False
                        if probe < need:
                            for l in range(l_grow, max(l_grow, preP + 1 - n_val) + perP):
                                pp = (w_rho + get_periodic_val(preP, perP, seqP, n_val + l - 1))[:probe]
                                Lc = lcp_len(u_n, pp)
                                if not (Lc < len(u_n) and Lc < len(pp) and Lc + Lb <= len(pp)):
                                    need_bigger = True
                                    break
                        if not need_bigger:
                            break
                        probe = min(need, probe * 2)
                    cap = need + 1
                    beta_n = pow_tup_pref(F, C, beta_hat, n_val, cap)
                    p_cur = ()
                    for j_idx in range(p_per * l_start + rho - 1, -1, -1):
                        if len(p_cur) >= cap:
                            break
                        seg = pow_tup_pref(E, C, p_hat, j_idx + n_val * p_per, cap - len(p_cur))
                        p_cur = p_cur + seg
                    p_blk_base = ()
                    for i_off in range(p_per - 1, -1, -1):
                        if len(p_blk_base) >= cap:
                            break
                        p_blk_base = p_blk_base + pow_tup_pref(E, C, p_hat, i_off + rho, cap - len(p_blk_base))
                    p_blk = pow_tup_pref(F, C, p_blk_base, n_val + l_start, cap)
                    for l in range(l_start, l_grow):
                        raw = w_rho + p_cur + beta_n
                        if cmp_beta_from_prefs(fd, u_n, True, raw[:need], len(raw) <= need) != -1:
                            return False
                        p_cur = (p_blk + p_cur)[:cap]
                        p_blk = apply_tup_pref(F, p_blk, cap)
                    for l in range(l_grow, max(l_grow, preP + 1 - n_val) + perP):
                        pp = (w_rho + get_periodic_val(preP, perP, seqP, n_val + l - 1))[:probe]
                        Lc = lcp_len(u_n, pp)
                        if cmp_beta_from_prefs(fd, u_n[Lc:Lc + Lb], len(u_n) - Lc <= Lb, pp[Lc:Lc + Lb], False) != -1:
                            return False
        else:
            j = 0
            while j < len(w_rho) and w_rho[j] in C0:
                j += 1
            gW = w_rho[j]
            hW = tau[gW]
            if len(p_pref[hW]) > 0:
                l1 = max(l_start, ceil_div(max(0, c0_u_len + Lb + 2 - j - len(p_pref[gW])), len(p_pref[hW])) + 1 - n_val)
                for l in range(l_start, l1 + 1):
                    vk = g_gap_tup(E, r_hat, w1_hat, p_hat, p_per * l + rho + 1) + beta_hat
                    if eval_F_cmp_at_m(fd, u_hat, vk, n_val) != -1:
                        return False
            else:
                u_n = u_hat
                for _ in range(n_val):
                    u_n = apply_tup(F, u_n)
                need = len(u_n) + Lb + 2
                probe = min(need, max(16, 2 * Lb + 4))
                while True:
                    preW, perW, seqW = pref_orbit(F, w_rho, probe)
                    l_grow = l_start
                    while len(get_periodic_val(preW, perW, seqW, n_val + l_grow)) < probe:
                        l_grow += 1
                    need_bigger = False
                    if probe < need:
                        for l in range(l_grow, max(l_grow, preW - n_val) + perW):
                            pw = get_periodic_val(preW, perW, seqW, n_val + l)[:probe]
                            Lc = lcp_len(u_n, pw)
                            if not (Lc < len(u_n) and Lc < len(pw) and Lc + Lb <= len(pw)):
                                need_bigger = True
                                break
                    if not need_bigger:
                        break
                    probe = min(need, probe * 2)
                cap = need + 1
                beta_n = pow_tup_pref(F, C, beta_hat, n_val, cap)
                p_cur = ()
                if p_hat:
                    for j_idx in range(p_per * l_start + rho - 1, -1, -1):
                        if len(p_cur) >= cap:
                            break
                        seg = pow_tup_pref(E, C, p_hat, j_idx + n_val * p_per, cap - len(p_cur))
                        p_cur = p_cur + seg
                    p_blk_base = ()
                    for i_off in range(p_per - 1, -1, -1):
                        if len(p_blk_base) >= cap:
                            break
                        p_blk_base = p_blk_base + pow_tup_pref(E, C, p_hat, i_off + rho, cap - len(p_blk_base))
                    p_blk = pow_tup_pref(F, C, p_blk_base, n_val + l_start, cap)
                else:
                    p_blk = ()
                for l in range(l_start, l_grow):
                    w_cur = get_periodic_val(preW, perW, seqW, n_val + l)
                    raw = w_cur + p_cur + beta_n
                    if cmp_beta_from_prefs(fd, u_n, True, raw[:need], len(raw) <= need) != -1:
                        return False
                    if p_hat:
                        p_cur = (p_blk + p_cur)[:cap]
                        p_blk = apply_tup_pref(F, p_blk, cap)
                for l in range(l_grow, max(l_grow, preW - n_val) + perW):
                    pw = get_periodic_val(preW, perW, seqW, n_val + l)[:probe]
                    Lc = lcp_len(u_n, pw)
                    if cmp_beta_from_prefs(fd, u_n[Lc:Lc + Lb], len(u_n) - Lc <= Lb, pw[Lc:Lc + Lb], False) != -1:
                        return False
    return True


def solve_6C_for_F(fd, u_hat, r_hat, w1_hat, p_hat, beta_hat, k0, n_start=0):
    C0 = fd["C0"]
    F = fd["F"]
    E = fd["E"]
    p_per = fd["p"]
    p_pref = fd["p_pref"]
    tau = fd["tau"]
    t_tail = fd["t_tail"]
    D_beta = fd["D_beta"]
    Lb = D_beta + 1

    def check_fixed_k(k_val):
        vk = g_gap_tup(E, r_hat, w1_hat, p_hat, k_val) + beta_hat
        return check_6B_all_strict_lt(fd, u_hat, vk, n_start)

    def check_fixed_n(n_val):
        return check_fixed_n_6C_core(fd, u_hat, r_hat, w1_hat, p_hat, beta_hat, k0, n_val)

    if not u_hat:
        return True

    if any(c not in C0 for c in r_hat):
        def gen_R(need_len):
            out = []
            cur = r_hat
            while len(out) < need_len:
                out.extend(cur)
                cur = apply_tup(E, cur)
            return tuple(out)

        K_read = solve_6C_inf_word_threshold(fd, u_hat, gen_R)
        K_star = k0
        tot = 0
        cur = r_hat
        for _ in range(k0 - 1):
            tot += len(cur)
            cur = apply_tup(E, cur)
        while tot <= K_read:
            tot += len(cur)
            cur = apply_tup(E, cur)
            K_star += 1
        for k in range(k0, K_star + 1):
            if not check_fixed_k(k):
                return False
        return True

    if all(c in C0 for c in u_hat):
        # F^n(u_hat) = u_hat is constant in n (can arise when pi_a(U0) == pi_a(alpha))
        u_len = len(u_hat)
        for rho in range(p_per):
            if rho + 1 >= k0:
                if not check_fixed_k(rho + 1):
                    return False
            l_start = max(1, ceil_div(max(0, k0 - 1 - rho), p_per))
            if r_hat:
                l1 = max(l_start, ceil_div(u_len + Lb + 2, len(r_hat) * p_per) + 1)
                for lv in range(l_start, l1 + 1):
                    if not check_fixed_k(p_per * lv + rho + 1):
                        return False
                continue
            w_rho = w1_hat
            for _ in range(rho):
                w_rho = apply_tup(E, w_rho)
            if not any(c not in C0 for c in w_rho):
                if not p_hat:
                    if not check_fixed_k(p_per * l_start + rho + 1):
                        return False
                elif all(c in C0 for c in p_hat):
                    l1 = max(l_start, ceil_div(max(0, u_len + Lb + 2 - len(w_rho)), len(p_hat) * p_per) + 1)
                    for lv in range(l_start, l1 + 1):
                        if not check_fixed_k(p_per * lv + rho + 1):
                            return False
                else:
                    p_rho = p_hat
                    for _ in range(p_per + rho - 1):
                        p_rho = apply_tup(E, p_rho)
                    j = 0
                    while j < len(p_rho) and p_rho[j] in C0:
                        j += 1
                    gP = p_rho[j]
                    hP = tau[gP]
                    if len(p_pref[hP]) > 0:
                        l1 = max(l_start, ceil_div(max(0, u_len + Lb + 2 - len(w_rho) - j - len(p_pref[gP])), len(p_pref[hP])) + 2)
                    elif any(c not in C0 for c in t_tail[hP]):
                        s0_c = w_rho + p_rho[:j] + p_pref[gP]
                        def gen_Fw_c(need_len, s0_c=s0_c, hP=hP):
                            cur = (hP,)
                            while len(s0_c) + len(cur) < need_len:
                                cur = apply_tup(F, cur)
                            return s0_c + cur
                        K_read = solve_6C_inf_word_threshold(fd, u_hat, gen_Fw_c)
                        l1 = l_start
                        while True:
                            e_pow = l1 - 2
                            if e_pow >= 0:
                                cur = (hP,)
                                for _ in range(e_pow):
                                    cur = apply_tup(F, cur)
                                    if len(s0_c) + len(cur) > K_read:
                                        break
                                if len(s0_c) + len(cur) > K_read:
                                    break
                            l1 += 1
                    else:
                        l1 = max(l_start, u_len + Lb + 4)
                    for lv in range(l_start, l1 + 1):
                        if not check_fixed_k(p_per * lv + rho + 1):
                            return False
            else:
                j = 0
                while j < len(w_rho) and w_rho[j] in C0:
                    j += 1
                gW = w_rho[j]
                hW = tau[gW]
                if len(p_pref[hW]) > 0:
                    l1 = max(l_start, ceil_div(max(0, u_len + Lb + 2 - j - len(p_pref[gW])), len(p_pref[hW])) + 2)
                elif any(c not in C0 for c in t_tail[hW]):
                    s0_c = w_rho[:j] + p_pref[gW]
                    def gen_Fw_c2(need_len, s0_c=s0_c, hW=hW):
                        cur = (hW,)
                        while len(s0_c) + len(cur) < need_len:
                            cur = apply_tup(F, cur)
                        return s0_c + cur
                    K_read = solve_6C_inf_word_threshold(fd, u_hat, gen_Fw_c2)
                    l1 = l_start
                    while True:
                        e_pow = l1 - 1
                        if e_pow >= 0:
                            cur = (hW,)
                            for _ in range(e_pow):
                                cur = apply_tup(F, cur)
                                if len(s0_c) + len(cur) > K_read:
                                    break
                            if len(s0_c) + len(cur) > K_read:
                                break
                        l1 += 1
                else:
                    l1 = max(l_start, u_len + Lb + 4)
                for lv in range(l_start, l1 + 1):
                    if not check_fixed_k(p_per * lv + rho + 1):
                        return False
        return True

    def split_growing_word(w):
        i = 0
        while i < len(w) and w[i] in C0:
            i += 1
        assert i < len(w)
        return w[:i], w[i], w[i + 1:]

    def build_R_orbit_for_growing(
        w_grow, rem_is_p_C0, p_rho_rem, pQ_rem, p_grow_next, beta_rem,
        d0_self, d0_next, l_ex_next, beta_shift
    ):
        _, gW, restW = split_growing_word(w_grow)
        hW = tau[gW]
        th = t_tail[hW]
        tg = t_tail[gW]
        base = tg + apply_tup(F, restW)
        if len(th) > 0 or any(c not in C0 for c in base):
            preR, perR, seqR = tail_L_orbit(fd, gW, restW, Lb)
            return preR, perR, seqR, 1, 1, d0_self, 1, hW
        if rem_is_p_C0 == "P_C0_POS":
            l_ex = Lb + 2
            full = (hW,) + base + get_inf_pref(p_rho_rem, pQ_rem, Lb + 2)
            return 0, 1, [(full[:Lb], False)], 0, 0, 0, l_ex, hW
        if rem_is_p_C0 == "P_GROW":
            preP, perP, seqP = exact_pref_orbit(F, p_grow_next, Lb)
            m_full = 0
            while m_full < len(seqP) and seqP[m_full][1]:
                m_full += 1
            seq_out = []
            for pp, exP in seqP:
                full = (hW,) + base + pp
                seq_out.append((full[:Lb], exP and len(full) <= Lb))
            return max(preP, m_full), perP, seq_out, 1, 1, d0_next, l_ex_next, hW
        preB, perB, seqB = exact_pref_orbit(F, beta_rem, Lb)
        seq_out = []
        for pb, exB in seqB:
            full = (hW,) + base + pb
            seq_out.append((full[:Lb], exB and len(full) <= Lb))
        return preB, perB, seq_out, 1, 0, beta_shift, 1, hW

    wU, gU, restU = split_growing_word(u_hat)
    hU = tau[gU]
    A1 = wU + p_pref[gU]
    pU = p_pref[hU]
    preL, perL, seqL = tail_L_orbit(fd, gU, restU, Lb)

    r_is_C0_pos = (len(r_hat) > 0)
    rQ = ()
    if r_is_C0_pos:
        cur = r_hat
        parts = []
        for _ in range(p_per):
            parts.extend(cur)
            cur = apply_tup(E, cur)
        rQ = tuple(parts)
    p_is_growing = any(c not in C0 for c in p_hat)
    p_is_C0_pos = (len(p_hat) > 0 and not p_is_growing)
    pQ = ()
    if p_is_C0_pos:
        cur = p_hat
        parts = []
        for _ in range(p_per):
            parts.append(cur)
            cur = apply_tup(E, cur)
        parts.reverse()
        pQ = tuple(ch for seg in parts for ch in seg)
    w1_is_growing = any(c not in C0 for c in w1_hat)

    for rho in range(p_per):
        if rho + 1 >= k0:
            if not check_fixed_k(rho + 1):
                return False
        l_start = max(1, ceil_div(max(0, k0 - 1 - rho), p_per))
        r_rho = ()
        if r_is_C0_pos:
            cur = r_hat
            parts = []
            for _ in range(rho):
                parts.extend(cur)
                cur = apply_tup(E, cur)
            r_rho = tuple(parts)
        w_rho = w1_hat
        for _ in range(rho):
            w_rho = apply_tup(E, w_rho)
        p_rho = ()
        if p_is_C0_pos:
            cur = p_hat
            parts = []
            for _ in range(rho):
                parts.append(cur)
                cur = apply_tup(E, cur)
            parts.reverse()
            p_rho = tuple(ch for seg in parts for ch in seg)

        def chk_l(l_val, rho=rho):
            return check_fixed_k(p_per * l_val + rho + 1)

        if not r_is_C0_pos and not w1_is_growing and not p_is_growing and not p_is_C0_pos:
            if not chk_l(l_start):
                return False
            continue

        if (r_is_C0_pos or p_is_C0_pos) and not w1_is_growing and not p_is_growing:
            wB, gB, restB = split_growing_word(beta_hat)
            hB = tau[gB]
            preR, perR, seqR = tail_L_orbit(fd, gB, restB, Lb)
            s0 = r_rho + w_rho + p_rho
            s1 = wB + p_pref[gB]
            pW = p_pref[hB]
            ok = solve_6C_linear_C0(
                fd, n_start, l_start,
                A1, pU, preL, perL, seqL, hU,
                rQ, s0, pQ, s1, pW, 1, 0, -1,
                preR, perR, seqR, 1, 0, 0, hB,
                chk_l, check_fixed_n,
            )
            if not ok:
                return False
            continue

        def p_term_t(t_step, rho=rho):
            res_p = p_hat
            for _ in range(t_step * (p_per - 1) + rho):
                res_p = apply_tup(E, res_p)
            return res_p

        if w1_is_growing:
            W_grow = w_rho
            c_lead = r_rho
            exp_shift = 0
            rem_mode = "P_GROW" if p_is_growing else ("P_C0_POS" if p_is_C0_pos else "BETA")
            p_next = p_term_t(1) if p_is_growing else ()
        else:
            W_grow = p_term_t(1)
            c_lead = r_rho + w_rho
            exp_shift = 1
            rem_mode = "P_GROW"
            p_next = p_term_t(2)
            if l_start <= 1:
                if not chk_l(1):
                    return False
                l_start = 2

        wG, gG, restG = split_growing_word(W_grow)
        hG = tau[gG]
        p_hG = p_pref[hG]

        if r_is_C0_pos or len(p_hG) > 0:
            preR, perR, seqR, dn_R, dl_R, d0_R, l_ex, hW = build_R_orbit_for_growing(
                W_grow, rem_mode, p_rho, pQ, p_next, beta_hat,
                -exp_shift, -(exp_shift + 1), exp_shift + 1, 0,
            )
            for lv in range(l_start, max(l_start, l_ex)):
                if not chk_l(lv):
                    return False
            l_st2 = max(l_start, l_ex)
            s0 = c_lead + wG + p_pref[gG]
            ok = solve_6C_linear_C0(
                fd, n_start, l_st2,
                A1, pU, preL, perL, seqL, hU,
                rQ, s0, (), (), p_hG, 1, 1, -1 - exp_shift,
                preR, perR, seqR, dn_R, dl_R, d0_R, hW,
                chk_l, check_fixed_n,
            )
            if not ok:
                return False
            continue

        s0 = c_lead + wG + p_pref[gG]
        thG = t_tail[hG]
        if any(c not in C0 for c in thG):
            def gen_Fw(need_len, s0=s0, hG=hG):
                cur = (hG,)
                while len(s0) + len(cur) < need_len:
                    cur = apply_tup(F, cur)
                return s0 + cur

            K_read = solve_6C_inf_word_threshold(fd, u_hat, gen_Fw)
            l_star = l_start
            while True:
                e_pow = l_star - exp_shift - 1
                if e_pow >= 0:
                    cur = (hG,)
                    for _ in range(e_pow):
                        cur = apply_tup(F, cur)
                        if len(s0) + len(cur) > K_read:
                            break
                    if len(s0) + len(cur) > K_read:
                        break
                l_star += 1
            for lv in range(l_start, l_star + 1):
                if not chk_l(lv):
                    return False
            continue

        n_st2 = max(1, n_start)
        for nv in range(n_start, n_st2):
            if not check_fixed_n(nv):
                return False
        l_st2 = max(l_start, Lb + 2 + exp_shift)
        for lv in range(l_start, l_st2):
            if not chk_l(lv):
                return False
        if len(pU) > 0 or A1 != s0 or hU != hG:
            if not chk_l(l_st2):
                return False
            continue

        u_new = t_tail[gU] + apply_tup(F, restU)

        def chk_l_prime(lp, exp_shift=exp_shift, chk_l=chk_l):
            return chk_l(lp + exp_shift)

        def chk_n_prime(np):
            return check_fixed_n(np + 1)

        l_p_start = max(1, l_st2 - exp_shift)
        if all(c in C0 for c in u_new):
            l_p_1 = max(l_p_start, ceil_div(len(u_new) + Lb + 2, len(thG)))
            for lp in range(l_p_start, l_p_1 + 1):
                if not chk_l_prime(lp):
                    return False
            continue
        wU2, gU2, restU2 = split_growing_word(u_new)
        hU2 = tau[gU2]
        A1_2 = wU2 + p_pref[gU2]
        pU2 = p_pref[hU2]
        preL2, perL2, seqL2 = tail_L_orbit(fd, gU2, restU2, Lb)
        n_st3 = max(2, n_st2)
        for nv in range(n_st2, n_st3):
            if not check_fixed_n(nv):
                return False
        w_next = t_tail[gG] + apply_tup(F, restG)
        if any(c not in C0 for c in w_next):
            wG2, gG2, restG2 = split_growing_word(w_next)
            hG2 = tau[gG2]
            preR2, perR2, seqR2, dn_R2, dl_R2, d0_R2, l_ex2, hW2 = build_R_orbit_for_growing(
                w_next, rem_mode, p_rho, pQ, p_next, beta_hat,
                0, 0, 1, 1,
            )
            for lp in range(l_p_start, max(l_p_start, l_ex2)):
                if not chk_l_prime(lp):
                    return False
            ok = solve_6C_linear_C0(
                fd, n_st3 - 1, max(l_p_start, l_ex2),
                A1_2, pU2, preL2, perL2, seqL2, hU2,
                thG, wG2 + p_pref[gG2], (), (), p_pref[hG2], 1, 1, -1,
                preR2, perR2, seqR2, dn_R2, dl_R2, d0_R2, hW2,
                chk_l_prime, chk_n_prime,
            )
        elif rem_mode == "P_GROW":
            wG2, gG2, restG2 = split_growing_word(p_next)
            hG2 = tau[gG2]
            p_next2 = p_term_t(exp_shift + 2)
            preR2, perR2, seqR2, dn_R2, dl_R2, d0_R2, l_ex2, hW2 = build_R_orbit_for_growing(
                p_next, "P_GROW", p_rho, pQ, p_next2, beta_hat,
                0, -1, 2, 1,
            )
            l_p_start2 = max(l_p_start, 2, l_ex2)
            for lp in range(l_p_start, l_p_start2):
                if not chk_l_prime(lp):
                    return False
            ok = solve_6C_linear_C0(
                fd, n_st3 - 1, l_p_start2,
                A1_2, pU2, preL2, perL2, seqL2, hU2,
                thG, w_next + wG2 + p_pref[gG2], (), (), p_pref[hG2], 1, 1, -1,
                preR2, perR2, seqR2, dn_R2, dl_R2, d0_R2, hW2,
                chk_l_prime, chk_n_prime,
            )
        else:
            wB2, gB2, restB2 = split_growing_word(beta_hat)
            hB2 = tau[gB2]
            preR2, perR2, seqR2 = tail_L_orbit(fd, gB2, restB2, Lb)
            s0_2 = w_next + p_rho + pQ * exp_shift
            s1_2 = wB2 + p_pref[gB2]
            ok = solve_6C_linear_C0(
                fd, n_st3 - 1, l_p_start,
                A1_2, pU2, preL2, perL2, seqL2, hU2,
                thG, s0_2, pQ, s1_2, p_pref[hB2], 1, 0, 0,
                preR2, perR2, seqR2, 1, 0, 1, hB2,
                chk_l_prime, chk_n_prime,
            )
        if not ok:
            return False
    return True


def proj_Aa(w, Aa_set):
    return "".join(c for c in w if c in Aa_set)


def strip_trailing_B(w, B_set):
    i = len(w)
    while i > 0 and w[i - 1] in B_set:
        i -= 1
    return w[:i], w[i:]


def strip_leading_B(w, B_set):
    i = 0
    while i < len(w) and w[i] in B_set:
        i += 1
    return w[:i], w[i:]


def check_fixed_m0_gap(G, A, order_map, rem_U, rf, w1f, pf, beta_w, k_min):
    # Exact fixed-m=0 check: forall k >= k_min, rem_U <lex g(sigma; k) + beta_w
    rem_ord = tuple(order_map[c] for c in rem_U)
    s_r, C_r, E_r, bt_r, ar_r = nielsen_reduce(G, A)
    t_m = len(A)
    k_sm = max(k_min, t_m + s_r + 3)
    for kv in range(k_min, k_sm):
        v_s = g_gap_str_pref(G, rf, w1f, pf, kv, len(rem_U) + 2) + beta_w
        if not (rem_ord < tuple(order_map[c] for c in v_s)):
            return False
    rf_t = pow_str_pref(G, rf, t_m, 1)
    if rf_t != "":
        for kv in range(k_sm, max(k_sm, t_m + len(rem_U) + 5) + 1):
            v_s = g_gap_str_pref(G, rf, w1f, pf, kv, len(rem_U) + 2) + beta_w
            if not (rem_ord < tuple(order_map[c] for c in v_s)):
                return False
            if len(g_gap_str_pref(G, rf, "", "", kv, len(rem_U) + 2)) >= len(rem_U) + 2:
                break
        return True
    r_c_str = ""
    cur_r = rf
    for _ in range(t_m):
        r_c_str += cur_r
        cur_r = apply_str(G, cur_r)
    Lc = lcp_len(rem_U, r_c_str)
    if Lc < len(rem_U) and Lc < len(r_c_str):
        return order_map[rem_U[Lc]] < order_map[r_c_str[Lc]]
    if Lc == len(rem_U):
        return True
    rem2 = tuple(order_map[c] for c in rem_U[Lc:])
    pts = []
    cp = pf
    for _ in range(s_r):
        pts.append(cp)
        cp = apply_str(G, cp)
    pts.reverse()
    tail_o = tuple(order_map[c] for c in ("".join(pts) + beta_w))
    if not C_r:
        return rem2 < tail_o
    fd1 = build_F_data(E_r, C_r, bt_r, order_map)
    C0 = fd1["C0"]
    F1 = fd1["F"]
    p1 = fd1["p"]
    bo = fd1["beta_ord"]

    def to_o(tup):
        return tuple(x for c in tup for x in bo[c])

    w1c = tuple(z for ch in w1f for z in ar_r[ch])
    pc = tuple(z for ch in pf for z in ar_r[ch])
    need = len(rem2) + 2
    for rho in range(p1):
        w_rho = w1c
        for _ in range(rho):
            w_rho = apply_tup(E_r, w_rho)
        l_st = max(1, ceil_div(max(0, k_sm - 1 - s_r - rho), p1))
        if any(c not in C0 for c in w_rho):
            preW, perW, seqW = pref_orbit(F1, w_rho, need)
            lv = l_st
            while len(to_o(get_periodic_val(preW, perW, seqW, lv))) < need:
                v_s = g_gap_str_pref(G, rf, w1f, pf, s_r + 1 + p1 * lv + rho, len(rem_U) + 2) + beta_w
                if not (rem_ord < tuple(order_map[c] for c in v_s)):
                    return False
                lv += 1
            for li in range(lv, max(lv, preW) + perW):
                if not (rem2 < to_o(get_periodic_val(preW, perW, seqW, li))):
                    return False
        else:
            wo = to_o(w_rho)
            if not pc:
                if not (rem2 < wo + tail_o):
                    return False
            elif all(c in C0 for c in pc):
                for lv in range(l_st, l_st + need + 3):
                    v_s = g_gap_str_pref(G, rf, w1f, pf, s_r + 1 + p1 * lv + rho, len(rem_U) + 2) + beta_w
                    if not (rem_ord < tuple(order_map[c] for c in v_s)):
                        return False
            else:
                p_rho = pc
                for _ in range(p1 + rho - 1):
                    p_rho = apply_tup(E_r, p_rho)
                preP, perP, seqP = pref_orbit(F1, p_rho, need)
                lv = l_st
                while len(wo) + len(to_o(get_periodic_val(preP, perP, seqP, lv - 1))) < need:
                    v_s = g_gap_str_pref(G, rf, w1f, pf, s_r + 1 + p1 * lv + rho, len(rem_U) + 2) + beta_w
                    if not (rem_ord < tuple(order_map[c] for c in v_s)):
                        return False
                    lv += 1
                for li in range(lv, max(lv, preP + 1) + perP):
                    if not (rem2 < wo + to_o(get_periodic_val(preP, perP, seqP, li - 1))):
                        return False
    return True


def solve_6C_full(G, A, Aa_list, B_set, U0, alpha_w, beta_w, r, w1, p, k0, order_map):
    Aa_set = set(Aa_list)
    Ga = {c: proj_Aa(G[c], Aa_set) for c in Aa_list}

    xa = proj_Aa(alpha_w, Aa_set)
    ya = proj_Aa(U0, Aa_set)
    m1 = solve_6A_prefix(Ga, Aa_list, xa, ya, include_zero=True)
    if m1 is None:
        pre, per, seq = solve_6B(G, A, U0, alpha_w, order_map)
        return all(get_periodic_val(pre, per, seq, m) == -1 for m in range(pre + per))

    curU, curA = U0, alpha_w
    for _ in range(m1):
        if not (tuple(order_map[c] for c in curU) < tuple(order_map[c] for c in curA)):
            return False
        curU = apply_str(G, curU)
        curA = apply_str(G, curA)

    U0_s = curU
    alpha_s, _ = strip_trailing_B(curA, B_set)
    curB = beta_w
    for _ in range(m1):
        curB = apply_str(G, curB)
    _, beta_s = strip_leading_B(curB, B_set)
    k0_s = k0 + m1

    xa_s = proj_Aa(alpha_s, Aa_set)
    ya_s = proj_Aa(U0_s, Aa_set)
    assert ya_s.startswith(xa_s) and len(ya_s) >= len(xa_s)
    cnt = 0
    idx = 0
    while cnt < len(xa_s):
        if U0_s[idx] in Aa_set:
            cnt += 1
        idx += 1
    alpha_prime = U0_s[:idx]
    rem_U0 = U0_s[idx:]

    A_aug = list(A) + [("BAR", x) for x in Aa_list]
    G_aug = {}
    for c in A:
        G_aug[c] = tuple(G[c])
    for x in Aa_list:
        pre_x, _ = strip_trailing_B(G[x], B_set)
        G_aug[("BAR", x)] = tuple(pre_x[:-1]) + (("BAR", pre_x[-1]),)
    ord_aug = dict(order_map)
    for x in Aa_list:
        ord_aug[("BAR", x)] = order_map[x]

    ap_aug = tuple(alpha_prime[:-1]) + (("BAR", alpha_prime[-1]),)
    as_aug = tuple(alpha_s[:-1]) + (("BAR", alpha_s[-1]),)
    pre_d, per_d, seq_d = solve_6B(G_aug, A_aug, ap_aug, as_aug, ord_aug)
    for m in range(pre_d + per_d):
        if get_periodic_val(pre_d, per_d, seq_d, m) == 1:
            return False
    if all(get_periodic_val(pre_d, per_d, seq_d, m) == -1 for m in range(pre_d + per_d)):
        return True

    s_red, C, E, beta_tup, alpha_red = nielsen_reduce(G, A)

    def to_C(w):
        return tuple(z for ch in w for z in alpha_red[ch])

    def check_fixed_m_original(m_val):
        if m_val >= s_red and C:
            fd1 = build_F_data(E, C, beta_tup, order_map)
            q_val, t_val = divmod(m_val - s_red, fd1["p"])
            uc, rc, w1c, pc, bc = to_C(rem_U0), to_C(r), to_C(w1), to_C(p), to_C(beta_s)
            for _ in range(t_val):
                uc = apply_tup(E, uc)
                rc = apply_tup(E, rc)
                w1c = apply_tup(E, w1c)
                pc = apply_tup(E, pc)
                bc = apply_tup(E, bc)
            return check_fixed_n_6C_core(fd1, uc, rc, w1c, pc, bc, k0_s, q_val)
        u_m = rem_U0
        rm, w1m, pm, bm = r, w1, p, beta_s
        for _ in range(m_val):
            u_m = apply_str(G, u_m)
            rm = apply_str(G, rm)
            w1m = apply_str(G, w1m)
            pm = apply_str(G, pm)
            bm = apply_str(G, bm)
        return check_fixed_m0_gap(G, A, order_map, u_m, rm, w1m, pm, bm, k0_s)

    m_cut = max(pre_d, s_red)
    for m in range(m_cut):
        if get_periodic_val(pre_d, per_d, seq_d, m) == 0:
            if not check_fixed_m_original(m):
                return False

    if not C:
        return False

    fd = build_F_data(E, C, beta_tup, order_map, extra_mult=per_d)
    Q = fd["p"]
    uc, rc, w1c, pc, bc = to_C(rem_U0), to_C(r), to_C(w1), to_C(p), to_C(beta_s)
    for t in range(Q):
        n_st = ceil_div(max(0, m_cut - s_red - t), Q)
        m_rep = s_red + n_st * Q + t
        if get_periodic_val(pre_d, per_d, seq_d, m_rep) == 0:
            if not solve_6C_for_F(fd, uc, rc, w1c, pc, bc, k0_s, n_st):
                return False
        uc = apply_tup(E, uc)
        rc = apply_tup(E, rc)
        w1c = apply_tup(E, w1c)
        pc = apply_tup(E, pc)
        bc = apply_tup(E, bc)
    return True


# ==================== 5. Complete Lyndon Decider (Theorems 6.3, 7.2, 7.3) ====================

def reachable_alphabet(f, start):
    seen = {start}
    stack = [start]
    while stack:
        c = stack.pop()
        for ch in f[c]:
            if ch not in seen:
                seen.add(ch)
                stack.append(ch)
    return seen


def compute_F_k_primitive(Ga, Aa, k):
    a = Aa[0]
    w = a
    while len(w) < 2:
        w = apply_str(Ga, w)
    f2 = set()
    frontier = {w[i:i + 2] for i in range(len(w) - 1)}
    while frontier:
        f2 |= frontier
        nxt = set()
        for pair in frontier:
            img = apply_str(Ga, pair)
            for i in range(len(img) - 1):
                p2 = img[i:i + 2]
                if p2 not in f2:
                    nxt.add(p2)
        frontier = nxt
    if k == 2:
        return f2
    imgs = {c: c for c in Aa}
    while min(len(imgs[c]) for c in Aa) < max(1, k - 1):
        imgs = {c: apply_str(Ga, imgs[c]) for c in Aa}
    fk = set()
    for pair in f2:
        s = imgs[pair[0]] + imgs[pair[1]]
        for i in range(len(s) - k + 1):
            fk.add(s[i:i + k])
    return fk


def compute_return_words_primitive(Ga, Aa, vn, n):
    f3 = compute_F_k_primitive(Ga, Aa, 3)
    imgs = {c: c for c in Aa}
    for _ in range(n + 1):
        imgs = {c: apply_str(Ga, imgs[c]) for c in Aa}
    R = set()
    for tri in f3:
        s = imgs[tri[0]] + imgs[tri[1]] + imgs[tri[2]]
        pos = []
        idx = 0
        while True:
            j = s.find(vn, idx)
            if j == -1:
                break
            pos.append(j)
            idx = j + 1
        for i in range(len(pos) - 1):
            R.add(s[pos[i]:pos[i + 1]])
    return sorted(R)


def check_certificate_H1_H2_H3(Ga, Aa, n, vn, vn1):
    Rn = compute_return_words_primitive(Ga, Aa, vn, n)
    if len(Rn) < 2:
        return False, Rn
    imgs_a = set()
    for r in Rn:
        w = r
        for _ in range(len(Aa)):
            w = apply_str(Ga, w)
        if w in imgs_a:
            return False, Rn
        imgs_a.add(w)
    max_r = max(len(r) for r in Rn)
    L_u = max_r + len(vn1) + 1
    f2 = compute_F_k_primitive(Ga, Aa, 2)
    imgs_m = {c: c for c in Aa}
    while min(len(imgs_m[c]) for c in Aa) < L_u - 1:
        imgs_m = {c: apply_str(Ga, imgs_m[c]) for c in Aa}
    u_factors = set()
    for pair in f2:
        s = imgs_m[pair[0]] + imgs_m[pair[1]]
        idx = 0
        limit = len(s) - L_u + 1
        while idx < limit:
            j = s.find(vn, idx)
            if j == -1 or j >= limit:
                break
            u_factors.add(s[j:j + L_u])
            idx = j + 1
    for u in u_factors:
        j_next = u.find(vn, 1)
        assert j_next != -1
        r1 = u[:j_next]
        gu = apply_str(Ga, u)
        gr1_len = len(apply_str(Ga, r1))
        j_bad = gu.find(vn1, 1, gr1_len + len(vn1) - 1)
        if j_bad != -1 and j_bad < gr1_len:
            return False, Rn
    occ = []
    idx = 0
    while True:
        j = vn1.find(vn, idx)
        if j == -1:
            break
        occ.append(j)
        idx = j + 1
    r_prefix = vn1[:occ[-1]]
    tau_n = vn1[occ[-1]:]
    need_len = len(r_prefix) + max_r + len(vn)
    imgs_m2 = {c: c for c in Aa}
    while min(len(imgs_m2[c]) for c in Aa) < need_len - 1:
        imgs_m2 = {c: apply_str(Ga, imgs_m2[c]) for c in Aa}
    s_candidates = set()
    for pair in f2:
        s_str = imgs_m2[pair[0]] + imgs_m2[pair[1]]
        idx = 0
        while True:
            j = s_str.find(r_prefix + vn, idx)
            if j == -1:
                break
            j2 = s_str.find(vn, j + len(r_prefix) + 1)
            if j2 != -1:
                s_cand = s_str[j + len(r_prefix):j2]
                if s_cand in Rn:
                    s_candidates.add(s_cand)
            idx = j + 1
    for s_cand in s_candidates:
        sv = s_cand + vn
        if not sv.startswith(tau_n):
            if solve_6A_prefix(Ga, Aa, tau_n, sv, include_zero=False) is not None:
                return False, Rn
    return True, Rn


def decide_lyndon(f, A_ordered):
    a = A_ordered[0]
    assert f[a].startswith(a)
    R_a = reachable_alphabet(f, a)
    A = [c for c in A_ordered if c in R_a]
    f = {c: f[c] for c in A}
    order_map = {c: i for i, c in enumerate(A)}

    u = f[a][1:]
    ut = u
    for _ in range(len(A)):
        ut = apply_str(f, ut)
    assert ut != ""

    R_u = set()
    for ch in u:
        R_u |= reachable_alphabet(f, ch)
    if a not in R_u:
        return True

    Aa = [c for c in A if a in reachable_alphabet(f, c)]
    Aa_set = set(Aa)
    B_set = set(A) - Aa_set
    fa = {c: proj_Aa(f[c], Aa_set) for c in Aa}

    if not B_set:
        L_idemp = 1
    else:
        L_end_1 = {c: fa[c][-1] for c in Aa}
        F_1 = {c: fa[c][0] for c in Aa}
        cur_L = dict(L_end_1)
        cur_F = dict(F_1)
        L_idemp = 1
        while any(cur_L[cur_L[c]] != cur_L[c] or cur_F[cur_F[c]] != cur_F[c] for c in Aa):
            L_idemp += 1
            cur_L = {c: L_end_1[cur_L[c]] for c in Aa}
            cur_F = {c: F_1[cur_F[c]] for c in Aa}
    f_L0 = pow_str(f, A, L_idemp)
    G = f_L0
    while True:
        Ga = {c: proj_Aa(G[c], Aa_set) for c in Aa}
        if all(set(Ga[c]) == Aa_set for c in Aa):
            break
        G = compose_str(f_L0, G, A)
    Ga = {c: proj_Aa(G[c], Aa_set) for c in Aa}

    vn = a
    n = 0
    periodic_v = None
    cert_N0 = None
    while True:
        vn1 = apply_str(Ga, vn)
        max_p = min(len(vn) + 2, len(vn1) // 2)
        for p_len in range(1, max_p + 1):
            v_cand = vn1[:p_len]
            if (v_cand + v_cand).find(v_cand, 1) < p_len:
                continue
            gv = apply_str(Ga, v_cand)
            if len(gv) >= 2 * p_len and len(gv) % p_len == 0:
                if gv == v_cand * (len(gv) // p_len):
                    periodic_v = v_cand
                    break
        if periodic_v is not None:
            break
        ok_cert, _ = check_certificate_H1_H2_H3(Ga, Aa, n, vn, vn1)
        if ok_cert:
            cert_N0 = n
            break
        vn = vn1
        n += 1

    # ----- CASE B -----
    if periodic_v is not None:
        if not B_set:
            return False
        v = periodic_v
        p_len = len(v)

        def get_psi(Ga_m):
            b = [0]
            for c in v:
                b.append(b[-1] + len(Ga_m[c]))
            return [b[i] % p_len for i in range(p_len)]

        psi1 = get_psi(Ga)
        cur_psi = list(psi1)
        m_psi = 1
        while any(cur_psi[cur_psi[i]] != cur_psi[i] for i in range(p_len)):
            m_psi += 1
            cur_psi = [psi1[cur_psi[i]] for i in range(p_len)]
        if m_psi > 1:
            G = pow_str(G, A, m_psi)
            Ga = {c: proj_Aa(G[c], Aa_set) for c in Aa}
        dG = len(apply_str(Ga, v)) // p_len
        assert dG >= 2

        b_starts = [0]
        pref_B_v = []
        suf_B_v = []
        internal_gaps_in_c = []
        for c in v:
            gc = G[c]
            pb, rest = strip_leading_B(gc, B_set)
            core, sb = strip_trailing_B(rest, B_set)
            pref_B_v.append(pb)
            suf_B_v.append(sb)
            gaps_c = []
            cur_g = []
            seen_first = False
            for ch in core:
                if ch in Aa_set:
                    if seen_first:
                        gaps_c.append("".join(cur_g))
                        cur_g = []
                    seen_first = True
                else:
                    cur_g.append(ch)
            internal_gaps_in_c.append(gaps_c)
            b_starts.append(b_starts[-1] + len(Ga[c]))
        b_gap = [b_starts[s + 1] - 1 for s in range(p_len)]
        b_gap_set = set(b_gap)
        int_gap_map = {}
        for s in range(p_len):
            base_idx = b_starts[s]
            for off, gw in enumerate(internal_gaps_in_c[s]):
                int_gap_map[base_idx + off] = gw
        u_bnd = [suf_B_v[s] for s in range(p_len)]
        v_bnd = [pref_B_v[(s + 1) % p_len] for s in range(p_len)]
        psi_gap = [b_gap[s] % p_len for s in range(p_len)]
        assert all(psi_gap[psi_gap[s]] == psi_gap[s] for s in range(p_len))

        I0_B = {s: set() for s in range(p_len)}
        for idx_g, gw in int_gap_map.items():
            I0_B[idx_g % p_len].add(gw)
        I1_B = {s: set() for s in range(p_len)}
        for s0 in range(p_len):
            s1 = psi_gap[s0]
            for w0 in I0_B[s0]:
                I1_B[s1].add(u_bnd[s0] + apply_str(G, w0) + v_bnd[s0])
        G_B = {}
        for s in range(p_len):
            fixed_s = set(I0_B[s]) | set(I1_B[s])
            fams_s = []
            if psi_gap[s] == s:
                for w1 in sorted(I1_B[s]):
                    fams_s.append((u_bnd[s], w1, v_bnd[s]))
            G_B[s] = (sorted(fixed_s), fams_s)

        def prefix_w_Aa(N):
            memo_g = {}

            def get_gap(idx):
                if idx in memo_g:
                    return memo_g[idx]
                q_i, r_i = divmod(idx, dG * p_len)
                if r_i not in b_gap_set:
                    res = int_gap_map[r_i]
                else:
                    s0 = b_gap.index(r_i)
                    pre_idx = q_i * p_len + s0
                    res = u_bnd[s0] + apply_str(G, get_gap(pre_idx)) + v_bnd[s0]
                memo_g[idx] = res
                return res

            out = []
            for i in range(N):
                out.append(v[i % p_len])
                if i < N - 1:
                    out.append(get_gap(i))
            return "".join(out), get_gap

        def build_window_configs(W_len, M_depth, r_mod):
            mod_M = (dG ** M_depth) * p_len
            cur_b = [s for s in range(p_len)]
            for _ in range(M_depth):
                cur_b = [(idx // p_len) * dG * p_len + b_gap[idx % p_len] for idx in cur_b]
            deep_pos = {cur_b[s]: s for s in range(p_len)}
            _, get_gap = prefix_w_Aa(1)
            deep_hits = []
            fixed_gaps = []
            for off in range(W_len):
                j_mod = (r_mod + off) % mod_M
                if j_mod in deep_pos:
                    deep_hits.append((off, deep_pos[j_mod]))
                    fixed_gaps.append(None)
                else:
                    fixed_gaps.append(get_gap(j_mod))
            assert len(deep_hits) <= 1
            if not deep_hits:
                parts = []
                for off in range(W_len + 1):
                    parts.append(v[(r_mod + off) % p_len])
                    if off < W_len:
                        parts.append(fixed_gaps[off])
                return [("FIXED", "".join(parts))]
            off0, s_orig = deep_hits[0]
            u_M = ""
            v_M = ""
            s_cur = s_orig
            for _ in range(M_depth):
                u_M = u_bnd[s_cur] + apply_str(G, u_M)
                v_M = apply_str(G, v_M) + v_bnd[s_cur]
                s_cur = psi_gap[s_cur]
            alpha_parts = []
            for off in range(off0 + 1):
                alpha_parts.append(v[(r_mod + off) % p_len])
                if off < off0:
                    alpha_parts.append(fixed_gaps[off])
            alpha_w = "".join(alpha_parts)
            beta_parts = []
            for off in range(off0 + 1, W_len + 1):
                beta_parts.append(v[(r_mod + off) % p_len])
                if off < W_len:
                    beta_parts.append(fixed_gaps[off])
            beta_w = "".join(beta_parts)
            fixed_s, fams_s = G_B[s_orig]
            configs = []
            for gw in fixed_s:
                gm = gw
                for _ in range(M_depth):
                    gm = apply_str(G, gm)
                configs.append(("FIXED", alpha_w + u_M + gm + v_M + beta_w))
            for rf, w1f, pf in fams_s:
                configs.append(("FAM", alpha_w, beta_w, rf, w1f, pf, 2 + M_depth))
            return list(dict.fromkeys(configs))

        M_p = 1
        Ga_pow = dict(Ga)
        while min(len(Ga_pow[c]) for c in Aa) <= p_len:
            M_p += 1
            Ga_pow = compose_str(Ga, Ga_pow, Aa)
        U_B1, _ = prefix_w_Aa(p_len + 1)
        u_b1_ord = tuple(order_map[c] for c in U_B1)
        mod_Mp = (dG ** M_p) * p_len
        for r_mod in range(mod_Mp):
            if r_mod % p_len != 0 and v[r_mod % p_len] == a:
                for cfg in build_window_configs(p_len, M_p, r_mod):
                    if cfg[0] == "FIXED":
                        if not (u_b1_ord < tuple(order_map[c] for c in cfg[1])):
                            return False
                    else:
                        _, alpha_w, beta_w, rf, w1f, pf, k_min = cfg
                        if not U_B1.startswith(alpha_w):
                            if not (u_b1_ord < tuple(order_map[c] for c in alpha_w)):
                                return False
                        else:
                            if not check_fixed_m0_gap(G, A, order_map, U_B1[len(alpha_w):], rf, w1f, pf, beta_w, k_min):
                                return False

        E_ac = 1 if p_len == 1 else 2
        D = (dG ** (E_ac + 1)) * p_len
        M_D = 1
        Ga_pow = dict(Ga)
        while min(len(Ga_pow[c]) for c in Aa) <= D:
            M_D += 1
            Ga_pow = compose_str(Ga, Ga_pow, Aa)
        U_B2, _ = prefix_w_Aa(D + 1)
        mod_MD = (dG ** M_D) * p_len
        q6b_B = solve_6B_with_cache(G, A, order_map)
        seen_b2 = set()
        for r_mod in range(0, mod_MD, p_len):
            if r_mod % (dG * p_len) == 0:
                continue
            for cfg in build_window_configs(D, M_D, r_mod):
                if cfg in seen_b2:
                    continue
                seen_b2.add(cfg)
                if cfg[0] == "FIXED":
                    pre, per, seq = q6b_B(U_B2, cfg[1])
                    if not all(get_periodic_val(pre, per, seq, m) == -1 for m in range(pre + per)):
                        return False
                else:
                    _, alpha_w, beta_w, rf, w1f, pf, k_min = cfg
                    if not solve_6C_full(G, A, Aa, B_set, U_B2, alpha_w, beta_w, rf, w1f, pf, k_min, order_map):
                        return False
        return True

    # ----- CASE A -----
    N0 = cert_N0
    vN0 = a
    for _ in range(N0):
        vN0 = apply_str(Ga, vN0)
    vN01 = apply_str(Ga, vN0)

    if not B_set:
        fk0 = compute_F_k_primitive(Ga, Aa, len(vN0))
        vN0_ord = tuple(order_map[c] for c in vN0)
        for fac in fk0:
            if fac != vN0 and tuple(order_map[c] for c in fac) < vN0_ord:
                return False
        M_max = max(len(Ga[c]) for c in Aa)
        L_star = M_max * len(vN01)
        fL = compute_F_k_primitive(Ga, Aa, L_star)
        q6b = solve_6B_with_cache(G, A, order_map)
        for W in fL:
            if W.startswith(vN0) and not W.startswith(vN01):
                pre, per, seq = q6b(vN01, W)
                if not all(get_periodic_val(pre, per, seq, m) == -1 for m in range(pre + per)):
                    return False
        return True

    f2 = compute_F_k_primitive(Ga, Aa, 2)
    I0_A = {pair: set() for pair in f2}
    pref_B_a = {}
    suf_B_a = {}
    L_end_a = {}
    F_a = {}
    for c in Aa:
        gc = G[c]
        pb, rest = strip_leading_B(gc, B_set)
        core, sb = strip_trailing_B(rest, B_set)
        pref_B_a[c] = pb
        suf_B_a[c] = sb
        F_a[c] = core[0]
        L_end_a[c] = core[-1]
        prev_a = None
        cur_g = []
        for ch in core:
            if ch in Aa_set:
                if prev_a is not None:
                    I0_A[prev_a + ch].add("".join(cur_g))
                    cur_g = []
                prev_a = ch
            else:
                cur_g.append(ch)
    I1_A = {pair: set() for pair in f2}
    for pair in f2:
        x0, y0 = pair[0], pair[1]
        pair1 = L_end_a[x0] + F_a[y0]
        for w0 in I0_A[pair]:
            I1_A[pair1].add(suf_B_a[x0] + apply_str(G, w0) + pref_B_a[y0])
    G_A = {}
    for pair in f2:
        x, y = pair[0], pair[1]
        fixed_p = set(I0_A[pair]) | set(I1_A[pair])
        fams_p = []
        if L_end_a[x] == x and F_a[y] == y:
            for w1 in sorted(I1_A[pair]):
                fams_p.append((suf_B_a[x], w1, pref_B_a[y]))
        G_A[pair] = (sorted(fixed_p), fams_p)

    def prefix_w_Aa_caseA(N):
        w = a
        while len(proj_Aa(w, Aa_set)) < N:
            w = apply_str(G, w)
        cnt = 0
        idx = 0
        while cnt < N:
            if w[idx] in Aa_set:
                cnt += 1
            idx += 1
        return w[:idx]

    def enum_windows_caseA(W_len, pred_x):
        M = 1
        G_pow = dict(G)
        Ga_pow = dict(Ga)
        while min(len(Ga_pow[c]) for c in Aa) <= W_len:
            M += 1
            G_pow = compose_str(G, G_pow, A)
            Ga_pow = {c: proj_Aa(G_pow[c], Aa_set) for c in Aa}
        configs = []
        for pair in sorted(f2):
            x, y = pair[0], pair[1]
            gx_a, gy_a = Ga_pow[x], Ga_pow[y]
            s_a = gx_a + gy_a
            gx_w, gy_w = G_pow[x], G_pow[y]
            pos_x = [i for i, ch in enumerate(gx_w) if ch in Aa_set]
            pos_y = [i for i, ch in enumerate(gy_w) if ch in Aa_set]
            for off in range(len(gx_a)):
                sub_a = s_a[off:off + W_len]
                if len(sub_a) < W_len or not pred_x(sub_a):
                    continue
                if off + W_len <= len(gx_a):
                    end_pos = pos_x[off + W_len - 1] + 1
                    configs.append(("FIXED", gx_w[pos_x[off]:end_pos]))
                else:
                    alpha_part_with_suf = gx_w[pos_x[off]:]
                    rem_a = W_len - (len(gx_a) - off)
                    beta_part_with_pref = gy_w[:pos_y[rem_a - 1] + 1]
                    alpha_core, suf_xM = strip_trailing_B(alpha_part_with_suf, B_set)
                    pref_yM, beta_core = strip_leading_B(beta_part_with_pref, B_set)
                    fixed_p, fams_p = G_A[pair]
                    for gw in fixed_p:
                        gm = apply_str(G_pow, gw)
                        configs.append(("FIXED", alpha_core + suf_xM + gm + pref_yM + beta_core))
                    for rf, w1f, pf in fams_p:
                        configs.append(("FAM", alpha_core, beta_core, rf, w1f, pf, 2 + M))
        return list(dict.fromkeys(configs))

    U_A1 = prefix_w_Aa_caseA(len(vN0))
    u1_ord = tuple(order_map[c] for c in U_A1)
    for cfg in enum_windows_caseA(len(vN0), lambda sub: sub[0] == a and sub != vN0):
        if cfg[0] == "FIXED":
            if not (u1_ord < tuple(order_map[c] for c in cfg[1])):
                return False
        else:
            _, alpha_w, beta_w, rf, w1f, pf, k_min = cfg
            if not U_A1.startswith(alpha_w):
                if not (u1_ord < tuple(order_map[c] for c in alpha_w)):
                    return False
            else:
                if not check_fixed_m0_gap(G, A, order_map, U_A1[len(alpha_w):], rf, w1f, pf, beta_w, k_min):
                    return False

    M_max = max(len(Ga[c]) for c in Aa)
    L_star = M_max * len(vN01)
    U_A2 = prefix_w_Aa_caseA(len(vN01))
    q6b_A = solve_6B_with_cache(G, A, order_map)
    for cfg in enum_windows_caseA(L_star, lambda sub: sub.startswith(vN0) and not sub.startswith(vN01)):
        if cfg[0] == "FIXED":
            pre, per, seq = q6b_A(U_A2, cfg[1])
            if not all(get_periodic_val(pre, per, seq, m) == -1 for m in range(pre + per)):
                return False
        else:
            _, alpha_w, beta_w, rf, w1f, pf, k_min = cfg
            if not solve_6C_full(G, A, Aa, B_set, U_A2, alpha_w, beta_w, rf, w1f, pf, k_min, order_map):
                return False
    return True


# ==================== 6. Theorem C: Return-Word Order-Isomorphism ====================

def check_return_word_iso(f, A_ordered, max_m=7):
    a = A_ordered[0]
    order_map = {c: i for i, c in enumerate(A_ordered)}
    G = dict(f)
    while not all(set(G[c]) == set(A_ordered) for c in A_ordered):
        G = {c: apply_str(f, G[c]) for c in A_ordered}
    states = []
    un = a
    for n in range(max_m + 1):
        Rn = compute_return_words_primitive(G, A_ordered, un, n)
        if len(Rn) < 2:
            return False, ("PERIODIC", n)
        Rn_ord = sorted(Rn, key=lambda r: tuple(order_map[c] for c in (r + un)))
        idx_map = {r: i for i, r in enumerate(Rn_ord)}
        w_pref = un
        while w_pref.find(un, 1) == -1:
            w_pref = apply_str(G, w_pref)
        r1 = w_pref[:w_pref.find(un, 1)]
        r1_idx = idx_map[r1]
        theta = []
        for r in Rn_ord:
            gr = apply_str(G, r)
            s = gr + un
            pos = []
            i = 0
            while i < len(gr):
                j = s.find(un, i)
                if j == -1 or j >= len(gr):
                    break
                pos.append(j)
                i = j + 1
            pos.append(len(gr))
            theta.append(tuple(idx_map[gr[pos[t]:pos[t + 1]]] for t in range(len(pos) - 1)))
        sig = (len(Rn_ord), r1_idx, tuple(theta))
        fk = compute_F_k_primitive(G, A_ordered, len(un))
        un_ord = tuple(order_map[c] for c in un)
        if not all(tuple(order_map[c] for c in fac) >= un_ord for fac in fk):
            return False, ("FAIL_MIN_FACTOR", n)
        lens_n = tuple(len(r) for r in Rn_ord)
        for k, (sig_k, lens_k, r1_len_k) in enumerate(states):
            if sig == sig_k and len(r1) > r1_len_k and all(lens_n[t] >= lens_k[t] for t in range(len(lens_n))):
                return True, ("ISO_CERT", k, n, len(Rn_ord), r1_idx)
        states.append((sig, lens_n, len(r1)))
        un = apply_str(G, un)
    return None, ("BOUND",)


# ==================== 7. Duval Ground-Truth & Complete Verification Suite ====================

def duval_ground_truth(f, A_ordered, max_len=25000):
    order_map = {c: i for i, c in enumerate(A_ordered)}
    w = A_ordered[0]
    for _ in range(30):
        nw = apply_str(f, w)
        if len(nw) == len(w):
            break
        w = nw
        if len(w) >= max_len:
            break
    w_ord = tuple(order_map[c] for c in w[:max_len])
    for per in range(1, min(200, len(w_ord) // 4)):
        if w_ord[:4 * per] == w_ord[:per] * 4:
            p_str = w[:per]
            fp = apply_str(f, p_str)
            if len(fp) >= per and len(fp) % per == 0 and fp == p_str * (len(fp) // per):
                return False
    return is_lyndon_prefix_duval(w_ord)


def main():
    audit = ast_self_audit(__file__)
    print(
        "AST_SELF_AUDIT=PASS imports={} binops={} augops={} fconsts={} open_calls={} nodes={}".format(
            *audit
        )
    )

    # 1. Verify Prefix-Nielsen Reduction + exact DAG delay (Theorem 3.2) on 100 pseudo-random morphisms
    rng = IntLCG(42)
    A4 = ["0", "1", "2", "3"]
    for _ in range(100):
        H = {c: "".join(rng.choice(A4) for _ in range(rng.randint(0, 3))) for c in A4}
        s, C, E, beta_tup, alpha = nielsen_reduce(H, A4)
        D_E = exact_decoding_delay(E, C)
        D_beta = exact_decoding_delay(beta_tup, C)
        if C:
            assert D_E <= sum(len(E[c]) for c in C) - len(C)
        for c in A4:
            w = c
            for _ in range(s):
                w = apply_str(H, w)
            u = alpha[c]
            for _ in range(3):
                out = "".join("".join(beta_tup[z]) for z in u)
                assert out == w
                w = apply_str(H, w)
                u = apply_tup(E, u)
        if len(C) >= 2:
            for _ in range(4):
                i1 = rng.randint(0, len(C) - 1)
                i2 = (i1 + rng.randint(1, len(C) - 1)) % len(C)
                U = (C[i1],) + tuple(rng.choice(C) for _ in range(8))
                V = (C[i2],) + tuple(rng.choice(C) for _ in range(8))
                assert lcp_len(apply_tup(E, U), apply_tup(E, V)) <= D_E
                bU = tuple(ch for z in U for ch in beta_tup[z])
                bV = tuple(ch for z in V for ch in beta_tup[z])
                assert lcp_len(bU, bV) <= D_beta
    print("THM_3_2_NIELSEN_DELAY_OK tests=100")

    # 2. Verify Problem 6A & Problem 6B (Theorems 4.1 & 4.2)
    assert solve_6A_prefix({"a": "ab", "b": "aa"}, ["a", "b"], "a", "b") is None
    assert solve_6A_prefix({"a": "ab", "b": "a"}, ["a", "b"], "a", "ba") == 2
    assert solve_6A_prefix({"a": "ab", "b": "a"}, ["a", "b"], "b", "a") == 1
    assert solve_6A_prefix({"a": "aba", "b": "ab"}, ["a", "b"], "ba", "a") is None

    adv_6B = [
        ({"0": "01", "1": "00"}, "0", "1"),
        ({"0": "01", "1": "00", "2": "20"}, "02", "12"),
        ({"0": "0", "1": "001", "2": "02"}, "1", "000002"),
        ({"0": "0", "1": "01", "2": "002", "3": "13", "4": "104"}, "3", "4"),
        ({"0": "0", "1": "01", "2": "002", "3": "13", "4": "014"}, "3", "000004"),
        ({"0": "01", "1": "10", "2": ""}, "021", "120"),
        ({"0": "12", "1": "1221", "2": "2112"}, "01", "10"),
        ({"0": "0", "1": "1", "2": "012", "3": "0013"}, "2", "3"),
        ({"0": "00", "1": "01", "2": "002"}, "01", "2"),
        ({"0": "0", "1": "01", "2": "12", "3": "23", "4": "214"}, "3", "4"),
    ]
    for H, u, v in adv_6B:
        A = sorted(H.keys())
        pre, per, seq = solve_6B(H, A, u, v)
        cu, cv = u, v
        for m in range(14):
            if len(cu) > 60000 or len(cv) > 60000:
                break
            assert cmp_lex(cu, cv) == get_periodic_val(pre, per, seq, m)
            cu, cv = apply_str(H, cu), apply_str(H, cv)
    rng6b = IntLCG(2026)
    A3 = ["0", "1", "2"]
    for t in range(100):
        A = A3 if t < 50 else A4
        H = {c: "".join(rng6b.choice(A) for _ in range(rng6b.randint(0, 3))) for c in A}
        u = "".join(rng6b.choice(A) for _ in range(rng6b.randint(1, 4)))
        v = "".join(rng6b.choice(A) for _ in range(rng6b.randint(1, 4)))
        pre, per, seq = solve_6B(H, A, u, v)
        cu, cv = u, v
        for m in range(12):
            if len(cu) > 50000 or len(cv) > 50000:
                break
            assert cmp_lex(cu, cv) == get_periodic_val(pre, per, seq, m)
            cu, cv = apply_str(H, cu), apply_str(H, cv)
    print("THM_4_1_4_2_6A_6B_OK adv=10 rand=100")

    # 3. Verify Problem 6C (Theorem 5.1) on 13 tricky 2-variable families
    cases_6c = [
        ({"a": "a01a", "0": "0", "1": "01"}, ["a", "0", "1"], "00a", "1", "0", "", "a", 2),
        ({"a": "a01a", "0": "0", "1": "01"}, ["a", "0", "1"], "01a", "0", "1", "", "a", 2),
        ({"a": "a01a", "0": "0", "1": "01"}, ["a", "0", "1"], "1a", "0", "1", "", "a", 2),
        ({"a": "a01a", "0": "0", "1": "01"}, ["a", "0", "1"], "00a", "0", "01", "0", "a", 2),
        ({"a": "a012a", "0": "0", "1": "01", "2": "002"}, ["a", "0", "1", "2"], "2a", "0", "1", "", "a", 2),
        ({"a": "a012a", "0": "0", "1": "10", "2": "12"}, ["a", "0", "1", "2"], "1a", "", "1", "0", "a", 2),
        ({"a": "a012a", "0": "0", "1": "10", "2": "12"}, ["a", "0", "1", "2"], "100a", "", "1", "", "a", 2),
        ({"a": "a012a", "0": "0", "1": "12", "2": "21"}, ["a", "0", "1", "2"], "1a", "", "1", "", "a", 2),
        ({"a": "a012a", "0": "0", "1": "", "2": "20"}, ["a", "0", "1", "2"], "2a", "1", "2", "0", "a", 2),
        # Regression 1: empty C0 with period-2 tau (1->21, 2->12) in II-5b(i)
        ({"a": "a12a", "1": "21", "2": "12"}, ["a", "1", "2"], "1a", "", "1", "2", "a", 2),
        # Regression 2: Subcase B3 with preR > preL (d_l == 0, non-trivial beta orbit)
        ({"a": "a01a", "0": "0", "1": "01", "2": "210a"}, ["a", "0", "1", "2"], "0a", "0", "0", "0", "2", 2),
        # Regression 3: P_GROW spillover when t(h_w) == '' (1->01) and p_hat is growing (2->02)
        ({"a": "a012a", "0": "0", "1": "01", "2": "02"}, ["a", "0", "1", "2"], "01a", "0", "1", "2", "a", 2),
        # Regression 4: II-5b(ii) with w_next in C0* and P_GROW (1->10, p_hat=2->02)
        ({"a": "a012a", "0": "0", "1": "10", "2": "02"}, ["a", "0", "1", "2"], "10a", "", "1", "2", "a", 2),
    ]
    for G, A, u_w, r_w, w1_w, p_w, b_w, k0 in cases_6c:
        order_map = {c: i for i, c in enumerate(A)}
        s, C, E, bt, alpha = nielsen_reduce(G, A)
        fd = build_F_data(E, C, bt, order_map)
        pred = True
        for m in range(s):
            u_m = u_w
            rm, w1m, pm, bm = r_w, w1_w, p_w, b_w
            for _ in range(m):
                u_m = apply_str(G, u_m)
                rm, w1m, pm, bm = apply_str(G, rm), apply_str(G, w1m), apply_str(G, pm), apply_str(G, bm)
            if not check_fixed_m0_gap(G, A, order_map, u_m, rm, w1m, pm, bm, k0):
                pred = False
        if pred and C:
            def to_C(w):
                return tuple(z for ch in w for z in alpha[ch])
            uc, rc, w1c, pc, bc = to_C(u_w), to_C(r_w), to_C(w1_w), to_C(p_w), to_C(b_w)
            for _ in range(fd["p"]):
                if not solve_6C_for_F(fd, uc, rc, w1c, pc, bc, k0, 0):
                    pred = False
                    break
                uc, rc = apply_tup(E, uc), apply_tup(E, rc)
                w1c, pc, bc = apply_tup(E, w1c), apply_tup(E, pc), apply_tup(E, bc)
        gt = True
        for k in range(k0, k0 + 10):
            vk_str = g_gap_str_pref(G, r_w, w1_w, p_w, k, 30000) + b_w
            cu, cv = u_w, vk_str
            for _ in range(10):
                if len(cu) > 30000 or len(cv) > 30000:
                    break
                if not (tuple(order_map[c] for c in cu) < tuple(order_map[c] for c in cv)):
                    gt = False
                    break
                cu, cv = apply_str(G, cu), apply_str(G, cv)
            if not gt:
                break
        assert pred == gt
    # 3b. Regression B2 & B2': solve_6C_full when pi_a(U0) == pi_a(alpha)
    G_b2 = {"a": "ab", "b": "ab", "c": "c", "d": "d"}
    A_b2 = ["a", "b", "c", "d"]
    om_b2 = {c: i for i, c in enumerate(A_b2)}
    assert solve_6C_full(G_b2, A_b2, ["a", "b"], {"c", "d"}, "acb", "adb", "a", "", "c", "", 2, om_b2) is True
    assert solve_6C_full(G_b2, A_b2, ["a", "b"], {"c", "d"}, "adb", "acb", "a", "", "c", "", 2, om_b2) is False
    # B2 with d_m == 0 and nonempty trailing B-suffix in C0^+
    assert solve_6C_full(G_b2, A_b2, ["a", "b"], {"c", "d"}, "acbc", "acb", "a", "", "d", "", 2, om_b2) is True
    assert solve_6C_full(G_b2, A_b2, ["a", "b"], {"c", "d"}, "acbd", "acb", "a", "", "c", "", 2, om_b2) is False
    # B2' with d_m == 0 and growing B-suffix (u_hat in C_B^* \ C_0^*, u_new in C0^*): II-5b(ii) exp_shift=0,1 and I-A
    G_b2p = {"a": "ab", "b": "ab", "c": "c", "d": "dc", "e": "e"}
    A_b2p_t = ["a", "b", "e", "c", "d"]
    om_b2p_t = {c: i for i, c in enumerate(A_b2p_t)}
    A_b2p_f = ["a", "b", "c", "d", "e"]
    om_b2p_f = {c: i for i, c in enumerate(A_b2p_f)}
    assert solve_6C_full(G_b2p, A_b2p_t, ["a", "b"], {"c", "d", "e"}, "abde", "ab", "a", "", "d", "", 2, om_b2p_t) is True
    assert solve_6C_full(G_b2p, A_b2p_f, ["a", "b"], {"c", "d", "e"}, "abde", "ab", "a", "", "d", "", 2, om_b2p_f) is False
    assert solve_6C_full(G_b2p, A_b2p_t, ["a", "b"], {"c", "d", "e"}, "abde", "ab", "a", "", "", "d", 3, om_b2p_t) is True
    assert solve_6C_full(G_b2p, A_b2p_f, ["a", "b"], {"c", "d", "e"}, "abde", "ab", "a", "", "", "d", 3, om_b2p_f) is False
    assert solve_6C_full(G_b2p, A_b2p_t, ["a", "b"], {"c", "d", "e"}, "abde", "ab", "a", "d", "c", "", 2, om_b2p_t) is True
    assert solve_6C_full(G_b2p, A_b2p_f, ["a", "b"], {"c", "d", "e"}, "abde", "ab", "a", "d", "c", "", 2, om_b2p_f) is False
    print("THM_5_1_6C_OK families={} b2_reg=10".format(len(cases_6c)))

    # 4. Verify Complete Lyndon Decision Procedure (Theorems 6.3, 7.2, 7.3) on 36 curated benchmarks
    benchmarks = [
        ("Richomme07_p105", {"a": "aba", "b": "bb"}, ["a", "b"], True, True),
        ("Fibonacci", {"a": "ab", "b": "a"}, ["a", "b"], False, True),
        ("Fib_conj", {"a": "aab", "b": "ab"}, ["a", "b"], True, True),
        ("Thue_Morse", {"a": "ab", "b": "ba"}, ["a", "b"], False, True),
        ("Period_Doubling", {"a": "ab", "b": "aa"}, ["a", "b"], False, True),
        ("Single_a_ab_omega", {"a": "ab", "b": "b"}, ["a", "b"], True, True),
        ("Purely_periodic", {"a": "ab", "b": "ab"}, ["a", "b"], False, True),
        ("Scout2_prim_tern", {"a": "aab", "b": "c", "c": "ab"}, ["a", "b", "c"], True, True),
        ("Attack3_non_ord", {"a": "aabc", "b": "cab", "c": "bac"}, ["a", "b", "c"], True, True),
        ("Delay_f1", {"a": "abcad", "b": "b", "c": "c", "d": "bd"}, ["a", "b", "c", "d"], False, True),
        ("Delay_f2", {"a": "abbcad", "b": "b", "c": "c", "d": "bd"}, ["a", "b", "c", "d"], False, True),
        ("Delay_f4", {"a": "abbbbcad", "b": "b", "c": "c", "d": "bd"}, ["a", "b", "c", "d"], False, True),
        ("Delay_f5", {"a": "abbbbbcad", "b": "b", "c": "c", "d": "bd"}, ["a", "b", "c", "d"], False, True),
        ("Delay_f10", {"a": "a" + "b" * 10 + "cad", "b": "b", "c": "c", "d": "bd"}, ["a", "b", "c", "d"], False, False),
        ("Delay_f25", {"a": "a" + "b" * 25 + "cad", "b": "b", "c": "c", "d": "bd"}, ["a", "b", "c", "d"], False, False),
        ("TM_plus_B_delay", {"a": "abbbcd", "b": "b", "c": "cad", "d": "bd"}, ["a", "b", "c", "d"], False, True),
        ("CaseB_p2_Lyndon", {"a": "acb", "b": "adb", "c": "c", "d": "dc"}, ["a", "b", "c", "d"], True, True),
        ("CaseB_p2_nonLyn", {"a": "acb", "b": "adb", "c": "c", "d": "dc"}, ["a", "b", "d", "c"], False, True),
        ("Tern_depth5_1", {"a": "ab", "b": "c", "c": "ba"}, ["a", "b", "c"], False, True),
        ("Tern_depth5_2", {"a": "ab", "b": "bc", "c": "ba"}, ["a", "b", "c"], False, True),
        ("Erasing_Fib_nonLyn", {"a": "acb", "b": "a", "c": ""}, ["a", "b", "c"], False, True),
        ("Erasing_Lyndon", {"a": "aacb", "b": "ab", "c": ""}, ["a", "b", "c"], True, True),
        ("Erasing_fail", {"a": "abca", "b": "a", "c": ""}, ["a", "b", "c"], False, True),
        ("Fib_B_grow", {"a": "aab", "b": "ac", "c": "cc"}, ["a", "b", "c"], True, True),
        ("CaseA_Fib_B_lin", {"a": "aacb", "b": "adb", "c": "c", "d": "cd"}, ["a", "b", "c", "d"], True, True),
        ("CaseA_Fib_B_er", {"a": "aacdb", "b": "adb", "c": "", "d": "dc"}, ["a", "b", "c", "d"], True, True),
        ("CaseA_Fib_B_er2", {"a": "aacdb", "b": "adb", "c": "", "d": "dc"}, ["a", "c", "d", "b"], True, True),
        ("CaseA_TM_in_B", {"a": "aacb", "b": "adb", "c": "cd", "d": "dc"}, ["a", "b", "c", "d"], True, True),
        ("CaseB_TM_in_B", {"a": "aca", "c": "cd", "d": "dc"}, ["a", "c", "d"], True, True),
        ("CaseB_disg_per1", {"a": "aba", "b": "c", "c": "c"}, ["a", "b", "c"], False, True),
        ("CaseB_disg_per2", {"a": "aca", "c": ""}, ["a", "c"], False, True),
        ("CaseB_disg_per3", {"a": "acb", "b": "adb", "c": "c", "d": "c"}, ["a", "b", "c", "d"], False, True),
        ("CaseB_B_cycle1", {"a": "acda", "c": "d", "d": "c"}, ["a", "c", "d"], False, True),
        ("CaseB_B_cycle2", {"a": "aca", "c": "d", "d": "c"}, ["a", "c", "d"], False, True),
        ("NonElem_prim1", {"a": "aabaac", "b": "ab", "c": "ab"}, ["a", "b", "c"], True, True),
        ("NonElem_prim2", {"a": "aabc", "b": "ac", "c": "ac"}, ["a", "b", "c"], True, True),
        # R1 audit regressions (B3: s_aug > s_red with growing r; N4: Case B p=3 2-cycle psi)
        ("Audit_B3_1", {"a": "abc", "b": "abd", "c": "cc", "d": "dd"}, ["a", "b", "c", "d"], True, True),
        ("Audit_B3_2", {"a": "abac", "b": "abad", "c": "cc", "d": "dd"}, ["a", "b", "c", "d"], True, True),
        ("Audit_B3_3", {"a": "aabc", "b": "aabd", "c": "cc", "d": "dd"}, ["a", "b", "c", "d"], True, True),
        ("Audit_B3_4", {"a": "acbc", "b": "acbd", "c": "cd", "d": "dc"}, ["a", "b", "c", "d"], True, True),
        ("Audit_B3_5", {"a": "abc", "b": "abd", "c": "dc", "d": "dd"}, ["a", "b", "c", "d"], True, True),
        ("Audit_N4_p3", {"a": "adb", "b": "cea", "c": "bdc", "d": "d", "e": "ed"}, ["a", "b", "c", "d", "e"], True, True),
    ]
    for name, f_m, A_ord, exp, check_duval in benchmarks:
        res = decide_lyndon(f_m, A_ord)
        assert res == exp, (name, res, exp)
        if check_duval:
            assert res == duval_ground_truth(f_m, A_ord), (name, res)

    # 5. Pseudo-random end-to-end stress test (60 morphisms across CaseA+B, CaseB+B, General3)
    rng_e2e = IntLCG(20261229)
    rand_tested = 0
    rand_lyndon = 0
    for trial in range(75):
        if rand_tested >= 60:
            break
        if rand_tested < 20:
            A = ["a", "b", "c", "d"]
            f_m = {
                "a": "a" + rng_e2e.choice(["a", "ab", "ac", "ad", "b"]) + rng_e2e.choice(["b", "cb", "db", "ab"]),
                "b": rng_e2e.choice(["a", "c", "d", ""]) + rng_e2e.choice(["ab", "ba", "a", "ac", "ad"]),
                "c": "".join(rng_e2e.choice(["c", "d"]) for _ in range(rng_e2e.randint(0, 2))),
                "d": "".join(rng_e2e.choice(["c", "d"]) for _ in range(rng_e2e.randint(0, 2))),
            }
        elif rand_tested < 40:
            A = ["a", "b", "c", "d"]
            f_m = {
                "a": "a" + rng_e2e.choice(["c", "d", "cd", ""]) + "b" + rng_e2e.choice(["c", "d", ""]),
                "b": rng_e2e.choice(["c", "d", ""]) + "a" + rng_e2e.choice(["c", "d", ""]) + "b",
                "c": "".join(rng_e2e.choice(["c", "d"]) for _ in range(rng_e2e.randint(0, 2))),
                "d": "".join(rng_e2e.choice(["c", "d"]) for _ in range(rng_e2e.randint(0, 2))),
            }
        else:
            A = ["a", "b", "c"]
            f_m = {
                "a": "a" + "".join(rng_e2e.choice(A) for _ in range(rng_e2e.randint(1, 3))),
                "b": "".join(rng_e2e.choice(A) for _ in range(rng_e2e.randint(0, 3))),
                "c": "".join(rng_e2e.choice(A) for _ in range(rng_e2e.randint(0, 3))),
            }
        ut = f_m["a"][1:]
        for _ in range(len(A)):
            ut = apply_str(f_m, ut)
        if ut == "":
            continue
        res = decide_lyndon(f_m, A)
        gt = duval_ground_truth(f_m, A, max_len=25000)
        if res != gt:
            gt = duval_ground_truth(f_m, A, max_len=150000)
        assert res == gt, (trial, f_m, res, gt)
        if res:
            rand_lyndon += 1
        rand_tested += 1
    print("THM_A_DECIDE_LYNDON_OK benchmarks={} rand={} rand_lyndon={}".format(
        len(benchmarks), rand_tested, rand_lyndon
    ))

    # 6. Verify Theorem C (Return-Word Order-Isomorphism) on 9 primitive morphisms
    prim_tests = [
        ({"a": "aab", "b": "ab"}, ["a", "b"], True),
        ({"a": "ab", "b": "a"}, ["a", "b"], False),
        ({"a": "ab", "b": "ba"}, ["a", "b"], False),
        ({"a": "ab", "b": "aa"}, ["a", "b"], False),
        ({"a": "aab", "b": "c", "c": "ab"}, ["a", "b", "c"], True),
        ({"a": "aabc", "b": "cab", "c": "bac"}, ["a", "b", "c"], True),
        ({"a": "ab", "b": "c", "c": "ba"}, ["a", "b", "c"], False),
        ({"a": "ab", "b": "bc", "c": "ba"}, ["a", "b", "c"], False),
        ({"a": "aabaac", "b": "ab", "c": "ab"}, ["a", "b", "c"], True),
    ]
    iso_certs = 0
    for f_m, A_ord, exp in prim_tests:
        res, info = check_return_word_iso(f_m, A_ord)
        assert res == exp, (f_m, res, exp, info)
        if res:
            iso_certs += 1
    print("THM_C_RETURN_WORD_ISO_OK total={} certified_lyndon={}".format(len(prim_tests), iso_certs))

    # 7. Verify Theorem D structural counterexamples
    # 7a. Delay family f_K for K = 1..5: finite Lyndon for n=0..K+1, not even Lyndon prefix at n=K+2!
    for K in range(1, 6):
        fK = {"a": "a" + "b" * K + "cad", "b": "b", "c": "c", "d": "bd"}
        w = "a"
        for n in range(K + 3):
            if n <= K + 1:
                assert is_finite_lyndon(w)
            else:
                assert not is_lyndon_prefix_duval(w)
            w = apply_str(fK, w)
    # 7b. Primitive ternary L(w)-order violation: f(a)=aabc, f(b)=cab, f(c)=bac
    f_non_ord = {"a": "aabc", "b": "cab", "c": "bac"}
    w3 = apply_str(f_non_ord, apply_str(f_non_ord, "a"))
    assert "ab" in w3 and "ac" in w3
    assert "ab" < "ac" and apply_str(f_non_ord, "ac") < apply_str(f_non_ord, "ab")
    assert decide_lyndon(f_non_ord, ["a", "b", "c"]) is True
    # 7c. Exact D0L-LEX-DOMINANCE reduction gadget (sentinels a < b0 < z0 < B0 < a1) across 9 instances (incl. B1 prefix regressions)
    gadget_tests = [
        ({"0": "01", "1": "00"}, ["0", "1"], "0", "1"),
        ({"0": "0", "1": "01"}, ["0", "1"], "01", "1"),
        ({"0": "0", "1": "01"}, ["0", "1"], "1", "01"),
        ({"0": "0", "1": "001", "2": "02"}, ["0", "1", "2"], "0002", "1"),
        ({"0": "0", "1": "001", "2": "02"}, ["0", "1", "2"], "1", "0002"),
        ({"0": "01", "1": "10"}, ["0", "1"], "0", "01"),
        ({"0": "01", "1": "10"}, ["0", "1"], "0", "0"),
        # Regression B1: h^k(v0) <_pref h^k(u0) (must return False!)
        ({"0": "0"}, ["0"], "00", "0"),
        ({"0": "01", "1": "10"}, ["0", "1"], "01", "0"),
    ]
    for h, B0, u0, v0 in gadget_tests:
        pre, per, seq = solve_6B(h, B0, u0, v0)
        dom_ok = all(get_periodic_val(pre, per, seq, k) <= 0 for k in range(pre + per))
        # Alphabet order: a < b (b0) < c (z0) < B0 (d, e, ...) < z (a1)
        cmap = {"a": "a", "b0": "b", "z0": "c", "a1": "z"}
        for idx, ch in enumerate(B0):
            cmap[ch] = chr(ord("d") + idx)
        A_s = ["a", "b", "c"] + [cmap[ch] for ch in B0] + ["z"]
        f_s = {cmap[ch]: "".join(cmap[x] for x in h[ch]) for ch in B0}
        f_s["a"] = "a" + "".join(cmap[x] for x in u0) + "bz"
        f_s["z"] = "a" + "".join(cmap[x] for x in v0) + "c"
        f_s["b"] = "b"
        f_s["c"] = "c"
        assert decide_lyndon(f_s, A_s) == dom_ok
        assert duval_ground_truth(f_s, A_s, max_len=20000) == dom_ok
    print("THM_D_OBSTRUCTIONS_OK delay_K=1..5 non_ord_prim=True gadget_instances={}".format(len(gadget_tests)))
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
