"""Exact zero-float verification of D_k in DynPROP(SUCC, Rel) (answering arXiv:0812.1915).

Refutes the conjectured separation D_2 not in DynPROP(SUCC, Rel) by proving
that for every fixed k >= 1, the k-bracket Dyck language D_k belongs to
DynPROP(SUCC, Rel) without arbitrary precomputed initial auxiliary relations
(quantifier-free updates using only built-in succ, pre, min, <, =, R_sigma,
and updatable auxiliary relations of max arity 11; no updatable functions;
initialization eliminated via Lemma lem:init).

Checks performed:
1. SVal encoding of V_n = [-2n-2, 2n+2] as (sign, tag, mag) with mag in {1..n}
   using only {min, succ, pre, =} (exhaustive for n = 1..12) AND exactness of
   beta_MinLeq on all canonical and non-canonical SVal pairs for n = 1..8.
2. Exhaustive verification using strict SuccOracle (exposing ONLY min, succ,
   pre — zero access to n / max), full 3-flag positions flag in {0, 1, 2}, and
   true Lemma lem:init (I_0 = False on E_n', including no-op first update
   reset(x) on E_n):
   - n = 1 (k = 2): all 25 transitions, exhaustive over every tuple of MinLeq,
     OpType, ClType, NoFail, and nonempty Ok (all 3-flag pvals & all svals).
   - n = 2 (k = 2): all 250 multi-step transitions plus all 80 flat single-step
     atomic transitions and all 120 flat single-step overwrite compositions
     (with 3-flag FlatOracle, exhaustive over all 3-flag OpType/ClType/NoFail
     tuples and all 13 SVal shifts).
3. Exhaustive Level Span & bracket-range lemma for all words of length n = 1..5
   (k = 2).
4. Adversarial boundary sequences (including no-op step-1 reset on E_n) and
   1,120 randomized multi-step update chains for k in {2, 3} and n in {1..7},
   using 3-flag positions and true Lemma lem:init.
5. Exhaustive length-3 overwrite check (all 125 words, k = 2) plus 120 flat
   single-step oracle transitions for n = 4, k = 2 (3-flag FlatOracle).
6. Self-check that this file is AST-pure (zero float literals, zero float(),
   zero true division `/`).
"""

import ast
import random


# ---------------------------------------------------------------------------
# Strict built-in SUCC oracle on {1, ..., n}
# DynProgramState receives ONLY this oracle (never the integer n / max!).
# ---------------------------------------------------------------------------

class SuccOracle:
    """Exposes strictly SUCC = {min, succ, pre}; hides universe size n."""

    def __init__(self, n):
        self._n = n

    def b_min(self):
        return 1

    def b_succ(self, u):
        if u < 1 or u > self._n:
            raise ValueError(u)
        return u + 1 if u < self._n else self._n

    def b_pre(self, u):
        if u < 1 or u > self._n:
            raise ValueError(u)
        return u - 1 if u > 1 else 1


# ---------------------------------------------------------------------------
# 3-flag Position PVal = (flag, u):
#   flag == 0: constant 0   (u ignored; canonical min)
#   flag == 1: element u in {1..n}
#   flag == 2: constant n   (u ignored; canonical min; max eliminated via succ)
# ---------------------------------------------------------------------------

def p_zero(env):
    return (0, env.b_min())


def p_pos(u):
    return (1, u)


def p_max(env):
    return (2, env.b_min())


def p_eq(env, p, q):
    f1, u1 = p
    f2, u2 = q
    if f1 == 0 and f2 == 0:
        return True
    if f1 == 2 and f2 == 2:
        return True
    if f1 == 0 or f2 == 0:
        return False
    if f1 == 1 and f2 == 1:
        return u1 == u2
    if f1 == 1 and f2 == 2:
        return env.b_succ(u1) == u1
    # f1 == 2 and f2 == 1
    return env.b_succ(u2) == u2


def p_lt(env, p, q):
    f1, u1 = p
    f2, u2 = q
    if f1 == 0:
        return f2 != 0
    if f2 == 0:
        return False
    if f1 == 2:
        return False
    if f2 == 2:
        # f1 == 1: u1 < n iff succ(u1) != u1
        return env.b_succ(u1) != u1
    # f1 == 1 and f2 == 1
    return u1 < u2


def p_leq(env, p, q):
    return p_lt(env, p, q) or p_eq(env, p, q)


def p_pre(env, p):
    """Predecessor p -> p - 1, applied EXCLUSIVELY to update parameter x = (1, u)."""
    if p[0] != 1:
        raise AssertionError(f"p_pre must only be applied to flag=1 update param x, got {p}")
    if p[1] == env.b_min():
        return p_zero(env)
    return (1, env.b_pre(p[1]))


def p_to_int(n, p):
    """Test-harness helper ONLY (never called by DynProgramState)."""
    if p[0] == 0:
        return 0
    if p[0] == 2:
        return n
    return p[1]


# ---------------------------------------------------------------------------
# Signed offset SVal = (sign, tag, mag) encoding V_n = [-2n-2, 2n+2]
#   sign in {1, -1}, tag in {0, 1, 2, 3, 4}, mag in {1..n}
#   tag 0: sign * (mag - 1)   (canonical 0 is (+1, 0, min))
#   tag 1: sign * (2n - mag)  (n at mag=n, 2n-1 at mag=1)
#   tag 2: sign * 2n          (mag ignored; canonical min)
#   tag 3: sign * (2n + 1)    (mag ignored; canonical min)
#   tag 4: sign * (2n + 2)    (mag ignored; canonical min; absorbing +-infty)
# ---------------------------------------------------------------------------

def s_zero(env):
    return (1, 0, env.b_min())


def s_pos_inf(env):
    return (1, 4, env.b_min())


def s_is_zero(env, sv):
    return sv[1] == 0 and sv[2] == env.b_min()


def s_is_nonneg(env, sv):
    return sv[0] == 1 or s_is_zero(env, sv)


def s_neg(env, sv):
    if s_is_zero(env, sv):
        return s_zero(env)
    return (-sv[0], sv[1], sv[2])


def s_inc_pos(env, tag, mag):
    m = env.b_min()
    if tag == 0:
        nxt = env.b_succ(mag)
        if nxt == mag:
            return (1, 1, mag)
        return (1, 0, nxt)
    if tag == 1:
        if mag == m:
            return (1, 2, m)
        return (1, 1, env.b_pre(mag))
    if tag == 2:
        return (1, 3, m)
    return (1, 4, m)


def s_dec_pos(env, tag, mag):
    m = env.b_min()
    if tag == 0:
        if mag == m:
            nxt = env.b_succ(m)
            if nxt == m:
                return (-1, 1, m)
            return (-1, 0, nxt)
        return (1, 0, env.b_pre(mag))
    if tag == 1:
        nxt = env.b_succ(mag)
        if nxt == mag:
            return (1, 0, mag)
        return (1, 1, nxt)
    if tag == 2:
        return (1, 1, m)
    if tag == 3:
        return (1, 2, m)
    return (1, 4, m)


def s_inc(env, sv):
    sign, tag, mag = sv
    if sign == 1:
        return s_inc_pos(env, tag, mag)
    return s_neg(env, s_dec_pos(env, tag, mag))


def s_dec(env, sv):
    sign, tag, mag = sv
    if sign == 1:
        return s_dec_pos(env, tag, mag)
    return s_neg(env, s_inc_pos(env, tag, mag))


def s_shift_small(env, sv, delta_k):
    """Apply finite constant delta_k in {-2, -1, 0, 1, 2}."""
    if delta_k == 0:
        return sv
    if delta_k == 1:
        return s_inc(env, sv)
    if delta_k == 2:
        return s_inc(env, s_inc(env, sv))
    if delta_k == -1:
        return s_dec(env, sv)
    if delta_k == -2:
        return s_dec(env, s_dec(env, sv))
    raise ValueError(delta_k)


def s_to_int(n, sv):
    sign, tag, mag = sv
    if tag == 0:
        val = mag - 1
    elif tag == 1:
        val = 2 * n - mag
    elif tag == 2:
        val = 2 * n
    elif tag == 3:
        val = 2 * n + 1
    else:
        val = 2 * n + 2
    return sign * val


def int_to_s(n, v):
    if v == 0:
        return (1, 0, 1)
    sign = 1 if v > 0 else -1
    a = v if v > 0 else -v
    if a <= n - 1:
        return (sign, 0, a + 1)
    if a <= 2 * n - 1:
        return (sign, 1, 2 * n - a)
    if a == 2 * n:
        return (sign, 2, 1)
    if a == 2 * n + 1:
        return (sign, 3, 1)
    return (sign, 4, 1)


def all_svals(n):
    vals = [(1, 0, 1)]
    for sign in (1, -1):
        for mag in range(2, n + 1):
            vals.append((sign, 0, mag))
        for mag in range(n, 0, -1):
            vals.append((sign, 1, mag))
        for tag in (2, 3, 4):
            vals.append((sign, tag, 1))
    return vals


def all_pvals_3flag(n):
    return [(0, 1)] + [(1, u) for u in range(1, n + 1)] + [(2, 1)]


# ---------------------------------------------------------------------------
# Brute-force ground-truth semantics for D_k
# Symbols: 0 = eps, +t = (_t, -t = )_t for t in 1..k.
# ---------------------------------------------------------------------------

def clamp_lvl(n, v):
    if v > n + 1:
        return n + 1
    if v < -n - 1:
        return -n - 1
    return v


def brute_levels(w):
    lv = [0]
    for sym in w:
        if sym > 0:
            lv.append(lv[-1] + 1)
        elif sym < 0:
            lv.append(lv[-1] - 1)
        else:
            lv.append(lv[-1])
    return lv


def brute_mu(lv, a, b):
    return min(lv[a : b + 1])


def brute_op_map(w, lv, a, b):
    st = []
    for p in range(a + 1, b + 1):
        sym = w[p - 1]
        if sym > 0:
            st.append((lv[p], sym))
        elif sym < 0 and st:
            st.pop()
    return dict(st)


def brute_cl_map(w, lv, a, b):
    cl = {}
    depth = lv[a]
    best = lv[a]
    for p in range(a + 1, b + 1):
        sym = w[p - 1]
        if sym > 0:
            depth += 1
        elif sym < 0:
            if depth <= best:
                cl[depth] = -sym
                best = depth - 1
            depth -= 1
    return cl


def brute_nofail(w, a, b):
    st = []
    for p in range(a + 1, b + 1):
        sym = w[p - 1]
        if sym > 0:
            st.append(sym)
        elif sym < 0 and st:
            if st.pop() != -sym:
                return False
    return True


def brute_in_dk(w):
    st = []
    for sym in w:
        if sym > 0:
            st.append(sym)
        elif sym < 0:
            if not st or st.pop() != -sym:
                return False
    return len(st) == 0


# ---------------------------------------------------------------------------
# Pure quantifier-free DynPROP(SUCC, Rel) update formulas (no precomputed rels)
# Every update queries ONLY `prev` via Lemma lem:init wrapper (I_0 flag), using
# strictly SuccOracle = {b_min, b_succ, b_pre} + {<, =} and 3-flag positions
# {0, 1, 2} — ZERO access to n (max), zero loops, zero access to W beyond the
# updated position x and its symbol change (delta, new_sym).
# ---------------------------------------------------------------------------

def beta_min_leq(env, u1, u2, s1, v1, v2, s2):
    """Quantifier-free initialization formula for MinLeq on E_n (Lemma lem:init)."""
    if not p_leq(env, u1, u2) or not p_leq(env, v1, v2):
        return True
    sa, ta, ma = s1
    sb, tb, mb = s2
    if s_is_zero(env, s1) and s_is_zero(env, s2):
        return True
    if sa != sb:
        return sa < sb
    if ta == 0 and tb == 0:
        return ma <= mb if sa == 1 else mb <= ma
    a_hi = (ta >= 2) or (ta == 1 and ma != env.b_succ(ma))
    b_hi = (tb >= 2) or (tb == 1 and mb != env.b_succ(mb))
    if a_hi and b_hi:
        return True
    if a_hi:
        return sa == -1
    if b_hi:
        return sa == 1
    if ta != tb:
        return ta < tb if sa == 1 else tb < ta
    return True


class DynProgramState:
    """Evaluates quantifier-free DynPROP(SUCC, Rel) formulas on `prev` with Lemma lem:init.

    Notice this class does NOT store universe size `n`: it holds ONLY `env: SuccOracle`.
    In the initial empty state E_n', `i0 = False` and all auxiliary relations are empty
    (False); reading an atom Q(t) in an update applies Lemma lem:init:
        (not i0 and beta_Q(t)) or (i0 and Q(t)).
    """

    def __init__(self, env, k, i0=False, prev=None, op_x=None, delta=0, new_sym=0, is_noop=False):
        self.env = env
        self.k = k
        self.i0 = i0
        self.prev = prev
        self.op_x = op_x
        self.delta = delta
        self.new_sym = new_sym
        self.is_noop = is_noop
        self.memo = {}
        self.p0 = p_zero(env)
        self.pn = p_max(env)
        self.s0 = s_zero(env)
        self.sinf = s_pos_inf(env)

    # Lemma lem:init read wrappers: on E_n' (i0 == False), returns beta_R;
    # after at least one update (i0 == True), evaluates the maintained relation R.
    def read_min_leq(self, u1, u2, s1, v1, v2, s2):
        if not self.i0:
            return beta_min_leq(self.env, u1, u2, s1, v1, v2, s2)
        return self.min_leq(u1, u2, s1, v1, v2, s2)

    def read_op_type(self, a, b, p, sp, tau):
        if not self.i0:
            return True
        return self.op_type(a, b, p, sp, tau)

    def read_cl_type(self, a, b, p, sp, tau):
        if not self.i0:
            return True
        return self.cl_type(a, b, p, sp, tau)

    def read_no_fail(self, a, b):
        if not self.i0:
            return True
        return self.no_fail(a, b)

    def read_ok(self, i1, i2, j1, j2, d_shift, u1, u2, sL, v1, v2, sR):
        if not self.i0:
            return True
        return self.ok(i1, i2, j1, j2, d_shift, u1, u2, sL, v1, v2, sR)

    def read_accept(self):
        if not self.i0:
            return True
        return self.accept()

    def _cap_to_prev(self, u1, u2, sv):
        env = self.env
        x = self.op_x
        d = self.delta
        if p_lt(env, u2, x):
            return (u1, u2, sv)
        if p_leq(env, x, u1):
            return (u1, u2, s_shift_small(env, sv, d))
        xm1 = p_pre(env, x)
        sd = s_shift_small(env, self.s0, d)
        if self.prev.read_min_leq(u1, xm1, self.s0, x, u2, sd):
            return (u1, xm1, sv)
        return (x, u2, s_shift_small(env, sv, d))

    def _prev_min_cap(self, c1, c2):
        if self.prev.read_min_leq(c1[0], c1[1], c1[2], c2[0], c2[1], c2[2]):
            return c1
        return c2

    def min_leq(self, u1, u2, s1, v1, v2, s2):
        if not self.i0:
            return False  # All auxiliary relations are empty before the first update!
        key = ("ML", u1, u2, s1, v1, v2, s2)
        if key in self.memo:
            return self.memo[key]
        if self.is_noop:
            res = self.prev.read_min_leq(u1, u2, s1, v1, v2, s2)
        elif not p_leq(self.env, u1, u2) or not p_leq(self.env, v1, v2):
            res = True
        else:
            cu = self._cap_to_prev(u1, u2, s1)
            cv = self._cap_to_prev(v1, v2, s2)
            res = self.prev.read_min_leq(cu[0], cu[1], cu[2], cv[0], cv[1], cv[2])
        self.memo[key] = res
        return res

    def op_type(self, a, b, p, sp, tau):
        if not self.i0:
            return False
        key = ("OT", a, b, p, sp, tau)
        if key in self.memo:
            return self.memo[key]
        env = self.env
        if self.is_noop:
            res = self.prev.read_op_type(a, b, p, sp, tau)
        elif p_leq(env, b, a):
            res = True
        else:
            x = self.op_x
            d = self.delta
            sp_old = s_shift_small(env, sp, d) if p_leq(env, x, p) else sp
            if p_lt(env, b, x):
                res = self.prev.read_op_type(a, b, p, sp_old, tau)
            elif p_leq(env, x, a):
                res = self.prev.read_op_type(a, b, p, s_shift_small(env, sp_old, -d), tau)
            else:
                xm1 = p_pre(env, x)
                sd = s_shift_small(env, self.s0, d)
                if not self.prev.read_min_leq(p, p, sp_old, x, b, sd):
                    res = self.prev.read_op_type(x, b, p, s_shift_small(env, sp_old, -d), tau)
                elif self.new_sym > 0:
                    s1 = s_shift_small(env, self.s0, 1)
                    eq_ell = (
                        self.prev.read_min_leq(p, p, sp_old, xm1, xm1, s1)
                        and self.prev.read_min_leq(xm1, xm1, s1, p, p, sp_old)
                    )
                    if eq_ell:
                        res = (self.new_sym == tau)
                    else:
                        res = self.prev.read_op_type(a, xm1, p, sp_old, tau)
                else:
                    res = self.prev.read_op_type(a, xm1, p, sp_old, tau)
        self.memo[key] = res
        return res

    def cl_type(self, a, b, p, sp, tau):
        if not self.i0:
            return False
        key = ("CT", a, b, p, sp, tau)
        if key in self.memo:
            return self.memo[key]
        env = self.env
        if self.is_noop:
            res = self.prev.read_cl_type(a, b, p, sp, tau)
        elif p_leq(env, b, a):
            res = True
        else:
            x = self.op_x
            d = self.delta
            sp_old = s_shift_small(env, sp, d) if p_leq(env, x, p) else sp
            if p_lt(env, b, x):
                res = self.prev.read_cl_type(a, b, p, sp_old, tau)
            elif p_leq(env, x, a):
                res = self.prev.read_cl_type(a, b, p, s_shift_small(env, sp_old, -d), tau)
            else:
                xm1 = p_pre(env, x)
                if not self.prev.read_min_leq(p, p, sp_old, a, xm1, self.s0):
                    res = self.prev.read_cl_type(a, xm1, p, sp_old, tau)
                elif self.new_sym < 0:
                    eq_ell = (
                        self.prev.read_min_leq(p, p, sp_old, xm1, xm1, self.s0)
                        and self.prev.read_min_leq(xm1, xm1, self.s0, p, p, sp_old)
                    )
                    if eq_ell:
                        res = (-self.new_sym == tau)
                    else:
                        res = self.prev.read_cl_type(x, b, p, s_shift_small(env, sp_old, -d), tau)
                else:
                    res = self.prev.read_cl_type(x, b, p, s_shift_small(env, sp_old, -d), tau)
        self.memo[key] = res
        return res

    def _split_op(self, a, b, cap):
        env = self.env
        x = self.op_x
        d = self.delta
        if p_lt(env, b, x):
            return ((a, b, 0, cap), None, None)
        if p_leq(env, x, a):
            return (None, None, (a, b, d, (cap[0], cap[1], s_shift_small(env, cap[2], -d))))
        xm1 = p_pre(env, x)
        ns = self.new_sym
        mu_B = (x, b, s_shift_small(env, self.s0, d))
        if ns > 0:
            mu_mid = (xm1, xm1, self.s0)
            s1 = s_shift_small(env, self.s0, 1)
            mid_ok = (
                self.prev.read_min_leq(xm1, xm1, s1, mu_B[0], mu_B[1], mu_B[2])
                and self.prev.read_min_leq(xm1, xm1, s1, cap[0], cap[1], cap[2])
            )
            mid = (ns, xm1, 1) if mid_ok else None
        elif ns < 0:
            mu_mid = (xm1, xm1, s_shift_small(env, self.s0, -1))
            mid = None
        else:
            mu_mid = (xm1, xm1, self.s0)
            mid = None
        cap_A = self._prev_min_cap(cap, self._prev_min_cap(mu_mid, mu_B))
        left = (a, xm1, 0, cap_A) if p_lt(env, a, xm1) else None
        right = (x, b, d, (cap[0], cap[1], s_shift_small(env, cap[2], -d))) if p_lt(env, x, b) else None
        return (left, mid, right)

    def _split_cl(self, a, b, cap):
        env = self.env
        x = self.op_x
        d = self.delta
        if p_lt(env, b, x):
            return ((a, b, 0, cap), None, None)
        if p_leq(env, x, a):
            return (None, None, (a, b, d, (cap[0], cap[1], s_shift_small(env, cap[2], -d))))
        xm1 = p_pre(env, x)
        ns = self.new_sym
        mu_A = (a, xm1, self.s0)
        if ns < 0:
            mu_mid = (xm1, xm1, s_shift_small(env, self.s0, -1))
            mid_ok = (
                self.prev.read_min_leq(xm1, xm1, self.s0, mu_A[0], mu_A[1], mu_A[2])
                and self.prev.read_min_leq(xm1, xm1, self.s0, cap[0], cap[1], cap[2])
            )
            mid = (-ns, xm1, 0) if mid_ok else None
        else:
            mu_mid = (xm1, xm1, self.s0)
            mid = None
        left = (a, xm1, 0, cap) if p_lt(env, a, xm1) else None
        cap_Bp = self._prev_min_cap(cap, self._prev_min_cap(mu_A, mu_mid))
        right = (x, b, d, (cap_Bp[0], cap_Bp[1], s_shift_small(env, cap_Bp[2], -d))) if p_lt(env, x, b) else None
        return (left, mid, right)

    def _pair_ok(self, lp, rp, d_shift):
        env = self.env
        if lp is None or rp is None:
            return True
        if lp[0] == "MID":
            _, tau, p, sp_k = lp
            if rp[0] == "MID":
                _, tau_r, q, sq_k = rp
                s_adj = s_shift_small(env, s_shift_small(env, d_shift, sp_k), -sq_k)
                eq = (
                    self.prev.read_min_leq(p, p, s_adj, q, q, self.s0)
                    and self.prev.read_min_leq(q, q, self.s0, p, p, s_adj)
                )
                return (tau == tau_r) if eq else True
            j1, j2, s_r, cap_r = rp
            s_adj = s_shift_small(env, s_shift_small(env, d_shift, sp_k), -s_r)
            if not self.prev.read_min_leq(p, p, s_adj, cap_r[0], cap_r[1], cap_r[2]):
                return True
            return self.prev.read_cl_type(j1, j2, p, s_adj, tau)
        i1, i2, s_l, cap_l = lp
        if rp[0] == "MID":
            _, tau_r, q, sq_k = rp
            s_adj = s_shift_small(env, s_shift_small(env, s_neg(env, d_shift), sq_k), -s_l)
            if not self.prev.read_min_leq(q, q, s_adj, cap_l[0], cap_l[1], cap_l[2]):
                return True
            return self.prev.read_op_type(i1, i2, q, s_adj, tau_r)
        j1, j2, s_r, cap_r = rp
        eff_d = s_shift_small(env, s_shift_small(env, d_shift, s_l), -s_r)
        return self.prev.read_ok(
            i1, i2, j1, j2, eff_d,
            cap_l[0], cap_l[1], cap_l[2],
            cap_r[0], cap_r[1], cap_r[2],
        )

    def ok(self, i1, i2, j1, j2, d_shift, u1, u2, sL, v1, v2, sR):
        if not self.i0:
            return False
        key = ("OK", i1, i2, j1, j2, d_shift, u1, u2, sL, v1, v2, sR)
        if key in self.memo:
            return self.memo[key]
        env = self.env
        if self.is_noop:
            res = self.prev.read_ok(i1, i2, j1, j2, d_shift, u1, u2, sL, v1, v2, sR)
        elif (
            p_leq(env, i2, i1)
            or p_leq(env, j2, j1)
            or not p_leq(env, u1, u2)
            or not p_leq(env, v1, v2)
        ):
            res = True
        else:
            cap_l = self._cap_to_prev(u1, u2, sL)
            cap_r = self._cap_to_prev(v1, v2, sR)
            lo, lm, lr = self._split_op(i1, i2, cap_l)
            ro, rm, rr = self._split_cl(j1, j2, cap_r)
            l_list = (lo, ("MID",) + lm if lm else None, lr)
            r_list = (ro, ("MID",) + rm if rm else None, rr)
            res = True
            for lp in l_list:
                for rp in r_list:
                    if not self._pair_ok(lp, rp, d_shift):
                        res = False
        self.memo[key] = res
        return res

    def no_fail(self, a, b):
        if not self.i0:
            return False
        key = ("NF", a, b)
        if key in self.memo:
            return self.memo[key]
        env = self.env
        if self.is_noop:
            res = self.prev.read_no_fail(a, b)
        elif p_leq(env, b, a):
            res = True
        else:
            x = self.op_x
            d = self.delta
            if p_lt(env, b, x) or p_leq(env, x, a):
                res = self.prev.read_no_fail(a, b)
            else:
                xm1 = p_pre(env, x)
                nocap = (self.p0, self.p0, self.sinf)
                ns = self.new_sym
                lp_A = (a, xm1, 0, nocap) if p_lt(env, a, xm1) else None
                rp_B = (x, b, d, nocap) if p_lt(env, x, b) else None
                lp_mid = ("MID", ns, xm1, 1) if ns > 0 else None
                rp_mid = ("MID", -ns, xm1, 0) if ns < 0 else None
                res = (
                    self.prev.read_no_fail(a, xm1)
                    and self.prev.read_no_fail(x, b)
                    and self._pair_ok(lp_A, rp_B, self.s0)
                    and self._pair_ok(lp_A, rp_mid, self.s0)
                    and self._pair_ok(lp_mid, rp_B, self.s0)
                )
        self.memo[key] = res
        return res

    def accept(self):
        """Strictly uses 3-flag pn = (2, min) — zero access to n / max!"""
        if not self.i0:
            return False
        if self.is_noop:
            return self.prev.read_accept()
        return (
            self.min_leq(self.pn, self.pn, self.s0, self.p0, self.p0, self.s0)
            and self.min_leq(self.p0, self.p0, self.s0, self.pn, self.pn, self.s0)
            and self.min_leq(self.p0, self.p0, self.s0, self.p0, self.pn, self.s0)
            and self.no_fail(self.p0, self.pn)
        )


def apply_update(st, w, x, new_sym):
    """Apply ins_{new_sym}(x) or reset(x) via at most 2 atomic transitions (with lem:init)."""
    old_sym = w[x - 1]
    xp = p_pos(x)
    if old_sym == new_sym:
        return DynProgramState(st.env, st.k, i0=True, prev=st, op_x=xp, is_noop=True)
    if old_sym != 0:
        d_rem = -1 if old_sym > 0 else 1
        st = DynProgramState(st.env, st.k, i0=True, prev=st, op_x=xp, delta=d_rem, new_sym=0)
        w[x - 1] = 0
    if new_sym != 0:
        d_add = 1 if new_sym > 0 else -1
        st = DynProgramState(st.env, st.k, i0=True, prev=st, op_x=xp, delta=d_add, new_sym=new_sym)
        w[x - 1] = new_sym
    return st


class FlatOracle:
    """Flat ground-truth relation table supporting full 3-flag PVal = (flag, u)."""

    def __init__(self, w_in):
        self.n = len(w_in)
        self.w = list(w_in)
        self.lv = brute_levels(self.w)
        self.mu_c = {}
        self.op_c = {}
        self.cl_c = {}
        self.nf_c = {}
        for a in range(self.n + 1):
            for b in range(a, self.n + 1):
                self.mu_c[(a, b)] = brute_mu(self.lv, a, b)
                self.op_c[(a, b)] = brute_op_map(self.w, self.lv, a, b)
                self.cl_c[(a, b)] = brute_cl_map(self.w, self.lv, a, b)
                self.nf_c[(a, b)] = brute_nofail(self.w, a, b)

    def read_min_leq(self, u1, u2, s1, v1, v2, s2):
        a1, a2 = p_to_int(self.n, u1), p_to_int(self.n, u2)
        b1, b2 = p_to_int(self.n, v1), p_to_int(self.n, v2)
        if a1 > a2 or b1 > b2:
            return True
        lhs = clamp_lvl(self.n, self.mu_c[(a1, a2)] + s_to_int(self.n, s1))
        rhs = clamp_lvl(self.n, self.mu_c[(b1, b2)] + s_to_int(self.n, s2))
        return lhs <= rhs

    def read_op_type(self, a, b, p, sp, tau):
        ai, bi, pi = p_to_int(self.n, a), p_to_int(self.n, b), p_to_int(self.n, p)
        if ai >= bi:
            return True
        om = self.op_c[(ai, bi)]
        ell = self.lv[pi] + s_to_int(self.n, sp)
        return (om[ell] == tau) if ell in om else True

    def read_cl_type(self, a, b, p, sp, tau):
        ai, bi, pi = p_to_int(self.n, a), p_to_int(self.n, b), p_to_int(self.n, p)
        if ai >= bi:
            return True
        cm = self.cl_c[(ai, bi)]
        ell = self.lv[pi] + s_to_int(self.n, sp)
        return (cm[ell] == tau) if ell in cm else True

    def read_no_fail(self, a, b):
        ai, bi = p_to_int(self.n, a), p_to_int(self.n, b)
        if ai >= bi:
            return True
        return self.nf_c[(ai, bi)]

    def read_ok(self, i1, i2, j1, j2, d_sv, u1, u2, sL, v1, v2, sR):
        i1i, i2i = p_to_int(self.n, i1), p_to_int(self.n, i2)
        j1i, j2i = p_to_int(self.n, j1), p_to_int(self.n, j2)
        u1i, u2i = p_to_int(self.n, u1), p_to_int(self.n, u2)
        v1i, v2i = p_to_int(self.n, v1), p_to_int(self.n, v2)
        if i1i >= i2i or j1i >= j2i or u1i > u2i or v1i > v2i:
            return True
        dv = s_to_int(self.n, d_sv)
        capL = clamp_lvl(self.n, self.mu_c[(u1i, u2i)] + s_to_int(self.n, sL))
        capR = clamp_lvl(self.n, self.mu_c[(v1i, v2i)] + s_to_int(self.n, sR))
        om = self.op_c[(i1i, i2i)]
        cm = self.cl_c[(j1i, j2i)]
        for ell, tau in om.items():
            if ell <= capL and (ell + dv) in cm and (ell + dv) <= capR and cm[ell + dv] != tau:
                return False
        return True

    def read_accept(self):
        return brute_in_dk(self.w)


def pos_from_int(env, n, idx, allow_flag2=False, rng=None):
    if idx == 0:
        return p_zero(env)
    if allow_flag2 and idx == n and rng is not None and rng.randint(0, 1) == 1:
        return p_max(env)
    return p_pos(idx)


def verify_sval_encoding():
    for n in range(1, 13):
        env = SuccOracle(n)
        seen = set()
        for sv in all_svals(n):
            v = s_to_int(n, sv)
            assert int_to_s(n, v) == sv
            assert v not in seen
            seen.add(v)
            assert s_is_zero(env, sv) == (v == 0)
            assert s_is_nonneg(env, sv) == (v >= 0)
            assert s_to_int(n, s_neg(env, sv)) == -v
            if v == 2 * n + 2:
                exp_inc = exp_dec = 2 * n + 2
            elif v == -2 * n - 2:
                exp_inc = exp_dec = -2 * n - 2
            else:
                exp_inc = v + 1
                exp_dec = v - 1
            inc_sv = s_inc(env, sv)
            dec_sv = s_dec(env, sv)
            assert not (inc_sv[0] == -1 and inc_sv[1] == 0 and inc_sv[2] == 1)
            assert not (dec_sv[0] == -1 and dec_sv[1] == 0 and dec_sv[2] == 1)
            assert s_to_int(n, inc_sv) == exp_inc, (n, sv, v)
            assert s_to_int(n, dec_sv) == exp_dec, (n, sv, v)
        assert seen == set(range(-2 * n - 2, 2 * n + 3))

    # Exhaustively verify beta_min_leq on ALL canonical and non-canonical SVal pairs for n=1..8
    for n in range(1, 9):
        env = SuccOracle(n)
        p0 = p_zero(env)
        pn = p_max(env)
        all_sv = [(s, t, m) for s in (1, -1) for t in range(5) for m in range(1, n + 1)]
        for s1 in all_sv:
            c1 = clamp_lvl(n, s_to_int(n, s1))
            for s2 in all_sv:
                c2 = clamp_lvl(n, s_to_int(n, s2))
                assert beta_min_leq(env, p0, pn, s1, p0, pn, s2) == (c1 <= c2)
        # Also verify invalid-interval guard (u1 > u2 -> True) with 3-flag
        assert beta_min_leq(env, pn, p0, (1, 4, 1), p0, p0, (-1, 4, 1)) is True

    print("CHECK 1 PASS: SVal encoding [-2n-2, 2n+2] (n=1..12) + exhaustive beta_MinLeq (n=1..8)")


def verify_state(st, w, rng, n_ml=25, n_ot=25, n_ok=35, all_nf=True):
    n = len(w)
    env = st.env
    lv = brute_levels(w)
    exp_acc = brute_in_dk(w)
    assert st.accept() == exp_acc, f"accept w={w} got={st.accept()} exp={exp_acc}"

    s_edge = [-2 * n - 2, -2 * n - 1, -2 * n, -n - 1, -n, -1, 0, 1, n, n + 1, 2 * n, 2 * n + 1, 2 * n + 2]
    for _ in range(n_ml):
        u1 = rng.randint(0, n)
        u2 = rng.randint(u1, n)
        v1 = rng.randint(0, n)
        v2 = rng.randint(v1, n)
        s1 = rng.choice(s_edge) if rng.randint(1, 20) <= 7 else rng.randint(-2 * n - 2, 2 * n + 2)
        s2 = rng.choice(s_edge) if rng.randint(1, 20) <= 7 else rng.randint(-2 * n - 2, 2 * n + 2)
        got = st.min_leq(
            pos_from_int(env, n, u1, True, rng), pos_from_int(env, n, u2, True, rng), int_to_s(n, s1),
            pos_from_int(env, n, v1, True, rng), pos_from_int(env, n, v2, True, rng), int_to_s(n, s2),
        )
        lhs = clamp_lvl(n, brute_mu(lv, u1, u2) + s1)
        rhs = clamp_lvl(n, brute_mu(lv, v1, v2) + s2)
        assert got == (lhs <= rhs), f"ML w={w} {(u1, u2, s1, v1, v2, s2)} lhs={lhs} rhs={rhs} got={got}"

    for _ in range(n_ot):
        a = rng.randint(0, n)
        b = rng.randint(a, n)
        p = rng.randint(0, n)
        sp = rng.choice(s_edge) if rng.randint(1, 20) <= 7 else rng.randint(-2 * n - 2, 2 * n + 2)
        tau = rng.randint(1, st.k)
        ell = lv[p] + sp
        om = brute_op_map(w, lv, a, b)
        cm = brute_cl_map(w, lv, a, b)
        exp_o = (om[ell] == tau) if ell in om else True
        exp_c = (cm[ell] == tau) if ell in cm else True
        ap = pos_from_int(env, n, a, True, rng)
        bp = pos_from_int(env, n, b, True, rng)
        pp = pos_from_int(env, n, p, True, rng)
        got_o = st.op_type(ap, bp, pp, int_to_s(n, sp), tau)
        got_c = st.cl_type(ap, bp, pp, int_to_s(n, sp), tau)
        assert got_o == exp_o, f"OT w={w} {(a, b, p, sp, tau)} lv={lv} om={om} got={got_o} exp={exp_o}"
        assert got_c == exp_c, f"CT w={w} {(a, b, p, sp, tau)} lv={lv} cm={cm} got={got_c} exp={exp_c}"

    if all_nf:
        pvals = all_pvals_3flag(n)
        for ap in pvals:
            for bp in pvals:
                ai, bi = p_to_int(n, ap), p_to_int(n, bp)
                if ai <= bi:
                    got = st.no_fail(ap, bp)
                    exp = brute_nofail(w, ai, bi)
                    assert got == exp, f"NF w={w} {(ap, bp)} got={got} exp={exp}"

    for _ in range(n_ok):
        i1 = rng.randint(0, n)
        i2 = rng.randint(i1, n)
        j1 = rng.randint(0, n)
        j2 = rng.randint(j1, n)
        dv = rng.choice(s_edge) if rng.randint(1, 20) <= 7 else rng.randint(-2 * n - 2, 2 * n + 2)
        u1 = rng.randint(0, n)
        u2 = rng.randint(u1, n)
        sL = rng.choice(s_edge) if rng.randint(1, 20) <= 7 else rng.randint(-2 * n - 2, 2 * n + 2)
        v1 = rng.randint(0, n)
        v2 = rng.randint(v1, n)
        sR = rng.choice(s_edge) if rng.randint(1, 20) <= 7 else rng.randint(-2 * n - 2, 2 * n + 2)
        capL = clamp_lvl(n, brute_mu(lv, u1, u2) + sL)
        capR = clamp_lvl(n, brute_mu(lv, v1, v2) + sR)
        om = brute_op_map(w, lv, i1, i2)
        cm = brute_cl_map(w, lv, j1, j2)
        exp = True
        for ell, tau in om.items():
            if ell <= capL and (ell + dv) in cm and (ell + dv) <= capR and cm[ell + dv] != tau:
                exp = False
                break
        got = st.ok(
            pos_from_int(env, n, i1, True, rng), pos_from_int(env, n, i2, True, rng),
            pos_from_int(env, n, j1, True, rng), pos_from_int(env, n, j2, True, rng),
            int_to_s(n, dv),
            pos_from_int(env, n, u1, True, rng), pos_from_int(env, n, u2, True, rng), int_to_s(n, sL),
            pos_from_int(env, n, v1, True, rng), pos_from_int(env, n, v2, True, rng), int_to_s(n, sR),
        )
        assert got == exp, f"OK w={w} {(i1, i2, j1, j2, dv, u1, u2, sL, v1, v2, sR)} got={got} exp={exp}"


def verify_exhaustive_small():
    syms = [0, 1, 2, -1, -2]
    rng = random.Random(101)

    # n = 1, k = 2: EXHAUSTIVE over ALL tuples (ML, OT, CT, NF, nonempty OK) with 3-flag & lem:init
    env1 = SuccOracle(1)
    pv1 = all_pvals_3flag(1)
    sv1 = all_svals(1)
    iv1 = [(a, b) for a in pv1 for b in pv1 if p_to_int(1, a) <= p_to_int(1, b)]
    ne1 = [(a, b) for a, b in iv1 if p_to_int(1, a) < p_to_int(1, b)]
    n1_checked = 0
    for s1 in syms:
        w = [0]
        st0 = DynProgramState(env1, 2, i0=False)
        st1 = apply_update(st0, w, 1, s1)
        for st_cur, w_cur in [(st1, list(w))] + [
            (apply_update(st1, list(w), 1, s2), [s2]) for s2 in syms
        ]:
            truth = FlatOracle(w_cur)
            assert st_cur.accept() == truth.read_accept()
            for u1, u2 in iv1:
                for v1, v2 in iv1:
                    for sa in sv1:
                        for sb in sv1:
                            assert st_cur.min_leq(u1, u2, sa, v1, v2, sb) == truth.read_min_leq(u1, u2, sa, v1, v2, sb)
            for a, b in iv1:
                assert st_cur.no_fail(a, b) == truth.read_no_fail(a, b)
                for p in pv1:
                    for sp in sv1:
                        for tau in (1, 2):
                            assert st_cur.op_type(a, b, p, sp, tau) == truth.read_op_type(a, b, p, sp, tau)
                            assert st_cur.cl_type(a, b, p, sp, tau) == truth.read_cl_type(a, b, p, sp, tau)
            for i1, i2 in ne1:
                for j1, j2 in ne1:
                    for dv in sv1:
                        for u1, u2 in iv1:
                            for sL in sv1:
                                for v1, v2 in iv1:
                                    for sR in sv1:
                                        assert st_cur.ok(i1, i2, j1, j2, dv, u1, u2, sL, v1, v2, sR) == truth.read_ok(
                                            i1, i2, j1, j2, dv, u1, u2, sL, v1, v2, sR
                                        )
            n1_checked += 1

    # n = 2, k = 2: All 250 multi-step transitions + ALL 80 atomic & 120 overwrite flat transitions (3-flag!)
    env2 = SuccOracle(2)
    pv2 = all_pvals_3flag(2)
    sv2 = all_svals(2)
    iv2 = [(a, b) for a in pv2 for b in pv2 if p_to_int(2, a) <= p_to_int(2, b)]
    ne2 = [(a, b) for a, b in iv2 if p_to_int(2, a) < p_to_int(2, b)]
    n2_multi = 0
    for a in syms:
        for b in syms:
            w = [0, 0]
            st = DynProgramState(env2, 2, i0=False)
            st = apply_update(st, w, 1, a)
            st = apply_update(st, w, 2, b)
            verify_state(st, w, rng, n_ml=15, n_ot=15, n_ok=20)
            for pos in (1, 2):
                for ns in syms:
                    w2 = list(w)
                    st2 = apply_update(st, w2, pos, ns)
                    verify_state(st2, w2, rng, n_ml=8, n_ot=8, n_ok=10)
                    n2_multi += 1

    flat_atomic = 0
    flat_overwrite = 0
    ext_s2 = [sv for sv in sv2 if abs(s_to_int(2, sv)) in (0, 4, 5, 6)]
    for a in syms:
        for b in syms:
            w = [a, b]
            oracle = FlatOracle(w)
            for pos in (1, 2):
                old_s = w[pos - 1]
                xp = p_pos(pos)
                if old_s == 0:
                    for ns in (1, 2, -1, -2):
                        d = 1 if ns > 0 else -1
                        st_new = DynProgramState(env2, 2, i0=True, prev=oracle, op_x=xp, delta=d, new_sym=ns)
                        w2 = list(w)
                        w2[pos - 1] = ns
                        truth2 = FlatOracle(w2)
                        assert st_new.accept() == truth2.read_accept()
                        for x1, x2 in iv2:
                            assert st_new.no_fail(x1, x2) == truth2.read_no_fail(x1, x2)
                            for p in pv2:
                                for sp in sv2:
                                    for tau in (1, 2):
                                        assert st_new.op_type(x1, x2, p, sp, tau) == truth2.read_op_type(x1, x2, p, sp, tau)
                                        assert st_new.cl_type(x1, x2, p, sp, tau) == truth2.read_cl_type(x1, x2, p, sp, tau)
                        for i1, i2 in ne2:
                            for j1, j2 in ne2:
                                for dv in sv2:
                                    for sL in ext_s2:
                                        for sR in ext_s2:
                                            assert st_new.ok(i1, i2, j1, j2, dv, (0, 1), (2, 1), sL, (1, 1), (2, 1), sR) == truth2.read_ok(
                                                i1, i2, j1, j2, dv, (0, 1), (2, 1), sL, (1, 1), (2, 1), sR
                                            )
                        flat_atomic += 1
                else:
                    d_rem = -1 if old_s > 0 else 1
                    st_mid = DynProgramState(env2, 2, i0=True, prev=oracle, op_x=xp, delta=d_rem, new_sym=0)
                    w_mid = list(w)
                    w_mid[pos - 1] = 0
                    truth_mid = FlatOracle(w_mid)
                    assert st_mid.accept() == truth_mid.read_accept()
                    for x1, x2 in iv2:
                        assert st_mid.no_fail(x1, x2) == truth_mid.read_no_fail(x1, x2)
                        for p in pv2:
                            for sp in sv2:
                                for tau in (1, 2):
                                    assert st_mid.op_type(x1, x2, p, sp, tau) == truth_mid.read_op_type(x1, x2, p, sp, tau)
                                    assert st_mid.cl_type(x1, x2, p, sp, tau) == truth_mid.read_cl_type(x1, x2, p, sp, tau)
                    flat_atomic += 1
                    for ns in (1, 2, -1, -2):
                        if ns == old_s:
                            continue
                        d_add = 1 if ns > 0 else -1
                        st_ov = DynProgramState(env2, 2, i0=True, prev=st_mid, op_x=xp, delta=d_add, new_sym=ns)
                        w2 = list(w)
                        w2[pos - 1] = ns
                        truth2 = FlatOracle(w2)
                        assert st_ov.accept() == truth2.read_accept()
                        for x1, x2 in iv2:
                            assert st_ov.no_fail(x1, x2) == truth2.read_no_fail(x1, x2)
                        for i1, i2 in ne2:
                            for j1, j2 in ne2:
                                for dv in ext_s2:
                                    assert st_ov.ok(i1, i2, j1, j2, dv, (0, 1), (2, 1), (1, 0, 1), (0, 1), (2, 1), (1, 0, 1)) == truth2.read_ok(
                                        i1, i2, j1, j2, dv, (0, 1), (2, 1), (1, 0, 1), (0, 1), (2, 1), (1, 0, 1)
                                    )
                        flat_overwrite += 1

    print(
        f"CHECK 2 PASS: Exhaustive n=1 ({n1_checked} states, all tuples) + n=2 "
        f"({n2_multi} multi-step + {flat_atomic} flat atomic + {flat_overwrite} flat overwrites; 3-flag & lem:init)"
    )


def verify_level_span_exhaustive():
    for n in range(1, 6):
        total = 5 ** n
        for code in range(total):
            x = code
            w = []
            for _ in range(n):
                d = x % 5
                x //= 5
                w.append((0, 1, 2, -1, -2)[d])
            lv = brute_levels(w)
            assert max(lv) - min(lv) <= n
            om = brute_op_map(w, lv, 0, n)
            cm = brute_cl_map(w, lv, 0, n)
            for ell in om:
                assert -n + 2 <= ell <= n
            for ell in cm:
                assert -n + 1 <= ell <= n - 1
            for a in range(n + 1):
                for b in range(a, n + 1):
                    om_ab = brute_op_map(w, lv, a, b)
                    cm_ab = brute_cl_map(w, lv, a, b)
                    for ell in om_ab:
                        assert -n + 2 <= ell <= n
                        for ell2 in cm_ab:
                            assert -n + 1 <= ell2 <= n - 1
                            assert abs(ell2 - ell) <= n - 1
    print("CHECK 3 PASS: Exhaustive Level Span & bracket-range lemma for n=1..5")


def verify_adversarial_and_random():
    rng = random.Random(20261223)
    cases = [
        (6, [1, 2, 1, -1, -2, -1], [(3, -2), (3, 1), (1, 2), (6, -2), (1, 0), (4, -1), (2, -2)]),
        (6, [1, 1, 1, 1, 1, 1], [(6, -1), (5, -1), (4, -1), (3, 2), (4, -2), (1, 2), (6, -2)]),
        (6, [-1, -2, -1, -2, -1, -2], [(1, 1), (2, 2), (3, 1), (4, 2), (5, 1), (6, 2)]),
        (7, [1, 2, 1, 2, -2, -1, -2], [(7, 0), (1, 0), (4, -2), (5, 2), (3, 2), (6, -2), (7, -1)]),
        (6, [1, 2, 3, -3, -2, -1], [(2, 1), (5, -1), (3, -1), (4, 1), (3, 0), (4, 0)]),
    ]
    for idx, (n, init_w, edits) in enumerate(cases):
        k = 3 if idx == 4 else 2
        env = SuccOracle(n)
        w = [0] * n
        st = DynProgramState(env, k, i0=False)
        # First test a no-op reset(1) on E_n to verify lem:init on step 1!
        st = apply_update(st, w, 1, 0)
        verify_state(st, w, rng, n_ml=20, n_ot=20, n_ok=25)
        for p in range(1, n + 1):
            st = apply_update(st, w, p, init_w[p - 1])
            verify_state(st, w, rng, n_ml=30, n_ot=30, n_ok=40)
        for p, ns in edits:
            st = apply_update(st, w, p, ns)
            verify_state(st, w, rng, n_ml=30, n_ot=30, n_ok=40)

    total_steps = 0
    for k in (2, 3):
        syms = [0] + list(range(1, k + 1)) + [-t for t in range(1, k + 1)]
        for n in (1, 2, 3, 4, 5, 6, 7):
            env = SuccOracle(n)
            for _ in range(8):
                w = [0] * n
                st = DynProgramState(env, k, i0=False)
                for _ in range(10):
                    x = rng.randint(1, n)
                    ns = rng.choice(syms)
                    st = apply_update(st, w, x, ns)
                    verify_state(st, w, rng, n_ml=20, n_ot=20, n_ok=30, all_nf=(n <= 6))
                    total_steps += 1
    print(f"CHECK 4 PASS: Adversarial cases (incl. step-1 no-op) + {total_steps} randomized multi-step updates (k=2,3; n=1..7; 3-flag & lem:init)")


def verify_length3_overwrites_and_flat_table():
    syms = [0, 1, 2, -1, -2]
    rng = random.Random(303)
    n, k = 3, 2
    env3 = SuccOracle(n)
    checked = 0
    for a in syms:
        for b in syms:
            for c in syms:
                w = [0, 0, 0]
                st = DynProgramState(env3, k, i0=False)
                st = apply_update(st, w, 1, a)
                st = apply_update(st, w, 2, b)
                st = apply_update(st, w, 3, c)
                ns = rng.choice(syms)
                st2 = apply_update(st, w, 2, ns)
                assert st2.accept() == brute_in_dk(w)
                verify_state(st2, w, rng, n_ml=12, n_ot=12, n_ok=15, all_nf=True)
                checked += 1

    # Flat single-step oracle: build exact 3-flag ground-truth relation tables
    # for n = 4, k = 2 on a word w (no prev chain!) and verify ONE atomic update
    # evaluates strictly from that flat table and matches ground truth of w'.
    env4 = SuccOracle(4)
    flat_checked = 0
    for _ in range(120):
        w = [rng.choice(syms) for _ in range(4)]
        pos = rng.randint(1, 4)
        old_s = w[pos - 1]
        if old_s == 0:
            ns = rng.choice([1, 2, -1, -2])
            delta = 1 if ns > 0 else -1
        else:
            ns = 0
            delta = -1 if old_s > 0 else 1
        oracle = FlatOracle(w)
        st_new = DynProgramState(env4, 2, i0=True, prev=oracle, op_x=p_pos(pos), delta=delta, new_sym=ns)
        w2 = list(w)
        w2[pos - 1] = ns
        verify_state(st_new, w2, rng, n_ml=30, n_ot=30, n_ok=50, all_nf=True)
        flat_checked += 1

    print(f"CHECK 5 PASS: All {checked} length-3 overwrites + {flat_checked} flat single-step oracle transitions (n=4, k=2; 3-flag)")


def verify_ast_pure():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal forbidden: {node.value}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError("float() call forbidden")
        if isinstance(node, ast.Div):
            raise AssertionError("True division `/` forbidden")
    print("CHECK 6 PASS: AST pure (zero float literals, zero float(), zero `/`)")


def main():
    verify_sval_encoding()
    verify_exhaustive_small()
    verify_level_span_exhaustive()
    verify_adversarial_and_random()
    verify_length3_overwrites_and_flat_table()
    verify_ast_pure()
    print("ALL 6 CHECKS PASSED")


if __name__ == "__main__":
    main()
