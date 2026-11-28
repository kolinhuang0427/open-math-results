#!/usr/bin/env python3
"""Exact finite-field verification of the DRATCertify MIP/EAC protocol.

Implements the complete multilinear polynomial encoding and every EAC gadget
of DRATCertify over GF(p) (pure integer arithmetic, zero floats, zero `/` divs):
  1. Verifies completeness on a genuine DRAT refutation requiring both clause
     deletion (d C) and non-RUP RAT additions, plus a tautological-resolvent
     RAT case and a pure-RUP-with-deletions (R_rat = 0) case, using the single
     packed slack(W, B) oracle and direct [A < B] active-partner comparators.
  2. Evaluates EAC gadget identities (G2)-(G6) and slack(W, B) at random GF(p)
     points AND verifies exact polynomial identity on the Boolean domain.
  3. Verifies soundness against 12 concrete cheating-prover attacks:
     (1) missing RAT partner, (2) duplicate RAT partner, (3) non-clause XOR
     trick, (4) clause resurrection on a satisfiable CNF, (5) cross-step/cyclic
     chain reuse, (6) false pivot, (7) out-of-bounds rupEnd(1) = 3 >= T_res,
     (8) out-of-bounds step(0)/partner(0) >= M, (9) modular key wraparound at
     p=1109 vs p=2129, (10)-(11) full cheating-prover DRATOracle instances of
     the out-of-bounds A_Z = 3 >= T_res quadratic-residue cancellation attacks
     over BOTH p = 2129 and p = 2^61 - 1 (confirming legacy combined L125
     passes while the split (G6) equations reject both), and (12) full
     cheating-prover DRATOracle instance of the out-of-bounds rupEnd linear
     cancellation attack (confirming legacy combined L133 passes while the
     split (G6) rupEnd equations reject it).
"""

import random

P = (1 << 61) - 1  # Mersenne prime 2^61 - 1


def bits_of(val, width):
    return [(val >> k) & 1 for k in range(width)]


def int_from_bits(bits):
    out = 0
    for k, b in enumerate(bits):
        out += (1 << k) * b
    return out


def chi_table(width, point, prime=P):
    """O(2^width) tree evaluation of chi_i(point) for all i in 0..2^width-1."""
    vals = [1]
    for k in range(width - 1, -1, -1):
        pk = point[k] % prime
        one_minus = (1 - pk) % prime
        nxt = []
        for v in vals:
            nxt.append((v * one_minus) % prime)
            nxt.append((v * pk) % prime)
        vals = nxt
    return vals


def arith_lit(lit, x_point, prime=P):
    """Arithmetization per Czerner et al. (2611.14783v2 L568-572):
    lit = 2*r (positive x_r) -> 1 - x_r
    lit = 2*r + 1 (negative ~x_r) -> x_r
    """
    var = lit >> 1
    pol = lit & 1
    xv = x_point[var] % prime
    return xv if pol == 1 else (1 - xv) % prime


def arith_clause(clause_lits, x_point, prime=P):
    """Arith{C} = 1 - prod_{l in C} Arith{l} (0 iff C falsified, 1 iff satisfied)."""
    prod = 1
    for lit in clause_lits:
        prod = (prod * arith_lit(lit, x_point, prime)) % prime
    return (1 - prod) % prime


def eval_succ(width, a_pt, b_pt, prime=P):
    """Multilinear indicator [B = A + 1] over {0,1}^width, O(width) arithmetic."""
    pref = [1] * (width + 1)
    for s in range(width):
        pref[s + 1] = (pref[s] * a_pt[s] * (1 - b_pt[s])) % prime
    suff = [1] * (width + 1)
    for s in range(width - 1, -1, -1):
        eq_s = (a_pt[s] * b_pt[s] + (1 - a_pt[s]) * (1 - b_pt[s])) % prime
        suff[s] = (suff[s + 1] * eq_s) % prime
    total = 0
    for r in range(width):
        term = (pref[r] * (1 - a_pt[r]) * b_pt[r] * suff[r + 1]) % prime
        total = (total + term) % prime
    return total


def eval_lt_const(width, a_pt, bound, prime=P):
    """Multilinear indicator [A < bound] where bound is a public integer."""
    if bound <= 0:
        return 0
    if bound >= (1 << width):
        return 1
    total = 0
    eq_pref = 1
    for r in range(width - 1, -1, -1):
        br = (bound >> r) & 1
        ar = a_pt[r] % prime
        if br == 1:
            total = (total + eq_pref * (1 - ar)) % prime
            eq_pref = (eq_pref * ar) % prime
        else:
            eq_pref = (eq_pref * (1 - ar)) % prime
    return total


def eval_lt_vars(width, a_pt, b_pt, prime=P):
    """Multilinear indicator [A < B] over two variable vectors A, B."""
    total = 0
    eq_suff = 1
    for r in range(width - 1, -1, -1):
        lt_r = ((1 - a_pt[r]) * b_pt[r]) % prime
        total = (total + eq_suff * lt_r) % prime
        eq_r = (a_pt[r] * b_pt[r] + (1 - a_pt[r]) * (1 - b_pt[r])) % prime
        eq_suff = (eq_suff * eq_r) % prime
    return total


class DRATOracle:
    """Explicit multilinear polynomial oracle for DRATCertify."""

    def __init__(
        self,
        n,
        phi_clauses,
        clauses,
        deletions,
        pivots,
        chain_clauses,
        chain_step,
        chain_from_tl1,
        chain_a1,
        chain_from_tl2,
        chain_a2,
        rup_end,
        rat_step,
        rat_partner,
        rat_end,
        rat_is_taut,
        custom_p_polys=None,
        custom_p_chain_polys=None,
        cstep_int_override=None,
        prime=P,
    ):
        self.n = n
        self.m = len(phi_clauses)
        self.phi_clauses = phi_clauses
        self.M = len(clauses)
        self.clauses = clauses
        self.d = deletions
        self.pivots = pivots  # None for non-RAT/initial, else bar_ell in 0..2n-1
        self.chain_clauses = chain_clauses
        self.chain_step = chain_step
        self.chain_from_tl1 = chain_from_tl1
        self.chain_a1 = chain_a1
        self.chain_from_tl2 = chain_from_tl2
        self.chain_a2 = chain_a2
        self.rup_end = rup_end
        self.rat_step = rat_step
        self.rat_partner = rat_partner
        self.rat_end = rat_end
        self.rat_is_taut = rat_is_taut
        self.T_res = len(chain_clauses)
        self.R_rat = len(rat_step)
        self.prime = prime

        # Exact bit widths matching PROOF.md Section 1
        self.y_bits = max(1, (self.M).bit_length())                       # ceil(log2(M+1)), fits 0..M inclusive
        self.l_bits = max(1, (2 * n - 1).bit_length())                    # ceil(log2(2n))
        self.w_bits = max(1, (max(2, self.R_rat) - 1).bit_length())       # ceil(log2(max(2, R_rat)))
        self.z_bits = max(1, (max(2, self.T_res) - 1).bit_length())       # ceil(log2(max(2, T_res)))
        self.k_ant = max(self.y_bits, self.z_bits)
        self.b_bits = max(2, (4 * self.y_bits - 1).bit_length())          # ceil(log2(4*|Y|))

        Y_dom = 1 << self.y_bits
        L_dom = 1 << self.l_bits
        W_dom = 1 << self.w_bits
        Z_dom = 1 << self.z_bits
        B_dom = 1 << self.b_bits

        self.custom_p_polys = custom_p_polys or {}
        self.custom_p_chain_polys = custom_p_chain_polys or {}

        # Literal membership pos(u, r), neg(u, r), lit(u, lam)
        self.pos = [[0] * n for _ in range(Y_dom)]
        self.neg = [[0] * n for _ in range(Y_dom)]
        self.lit = [[0] * L_dom for _ in range(Y_dom)]
        for u in range(self.M):
            for l in self.clauses[u]:
                r = l >> 1
                if l & 1:
                    self.neg[u][r] = 1
                else:
                    self.pos[u][r] = 1
                self.lit[u][l] = 1

        # Active RAT partner counts c(i) and prefix offsets s(i) for i in 0..M
        self.c = [0] * Y_dom
        for i in range(self.m, self.M):
            if self.pivots[i] is not None:
                bar_ell = self.pivots[i]
                cnt = 0
                for j in range(i):
                    if j < i < self.d[j] and self.lit[j][bar_ell] == 1:
                        cnt += 1
                self.c[i] = cnt
        self.s = [0] * Y_dom
        acc = 0
        for i in range(self.M):
            self.s[i] = acc
            acc += self.c[i]
        self.s[self.M] = acc

        # Single packed slack(W, B) bit-table storing delta [0..|Y|), eta [|Y|..2|Y|), gamma [2|Y|..4|Y|)
        self.step_int = [0] * W_dom
        self.partner_int = [0] * W_dom
        self.key = [0] * W_dom
        self.slack = [[0] * B_dom for _ in range(W_dom)]

        for t in range(self.R_rat):
            i = self.rat_step[t]
            j = self.rat_partner[t]
            self.step_int[t] = i
            self.partner_int[t] = j
            s_i = self.s[i] if i < Y_dom else 0
            c_i = self.c[i] if i < Y_dom else 0
            delta = (t - s_i) % prime
            eta = (c_i - 1 - delta) % prime
            d_bits = bits_of(delta, self.y_bits)
            e_bits = bits_of(eta, self.y_bits)
            for idx in range(self.y_bits):
                self.slack[t][idx] = d_bits[idx]
                self.slack[t][self.y_bits + idx] = e_bits[idx]
            self.key[t] = (self.M * i + j) % prime

        for t in range(self.R_rat - 1):
            diff = (self.key[t + 1] - self.key[t] - 1) % prime
            g_bits = bits_of(diff, 2 * self.y_bits)
            for idx in range(2 * self.y_bits):
                self.slack[t][2 * self.y_bits + idx] = g_bits[idx]

        self.d_int = [self.d[u] if u < self.M else 0 for u in range(Y_dom)]

        # Chain scalar table cstep_int(Z) over all Z in 0..Z_dom-1 (OOB unconstrained if overridden)
        self.cstep_int = [0] * Z_dom
        for z in range(self.T_res):
            self.cstep_int[z] = self.chain_step[z] % prime
        if cstep_int_override:
            for z_idx, val in cstep_int_override.items():
                self.cstep_int[z_idx] = val % prime

    def set_gamma_bits(self, t, val):
        g_bits = bits_of(val, 2 * self.y_bits)
        for idx in range(2 * self.y_bits):
            self.slack[t][2 * self.y_bits + idx] = g_bits[idx]

    def int_delta(self, t):
        return int_from_bits(self.slack[t][0 : self.y_bits])

    def int_eta(self, t):
        return int_from_bits(self.slack[t][self.y_bits : 2 * self.y_bits])

    def int_gamma(self, t):
        return int_from_bits(self.slack[t][2 * self.y_bits : 4 * self.y_bits])

    def eval_slack(self, w_pt, b_pt, prime=None):
        p = self.prime if prime is None else prime
        cw = chi_table(self.w_bits, w_pt, p)
        cb = chi_table(self.b_bits, b_pt, p)
        acc = 0
        for t in range(1 << self.w_bits):
            row = self.slack[t]
            row_val = 0
            for b in range(1 << self.b_bits):
                if row[b]:
                    row_val = (row_val + row[b] * cb[b]) % p
            if row_val:
                acc = (acc + cw[t] * row_val) % p
        return acc

    def eval_int_delta(self, w_pt, prime=None):
        p = self.prime if prime is None else prime
        acc = 0
        for j in range(self.y_bits):
            val = self.eval_slack(w_pt, bits_of(j, self.b_bits), p)
            acc = (acc + ((1 << j) % p) * val) % p
        return acc

    def eval_int_eta(self, w_pt, prime=None):
        p = self.prime if prime is None else prime
        acc = 0
        for j in range(self.y_bits):
            val = self.eval_slack(w_pt, bits_of(self.y_bits + j, self.b_bits), p)
            acc = (acc + ((1 << j) % p) * val) % p
        return acc

    def eval_int_gamma(self, w_pt, prime=None):
        p = self.prime if prime is None else prime
        acc = 0
        for j in range(2 * self.y_bits):
            val = self.eval_slack(w_pt, bits_of(2 * self.y_bits + j, self.b_bits), p)
            acc = (acc + ((1 << j) % p) * val) % p
        return acc

    def eval_p_at_u(self, u, x_pt, prime=None):
        p = self.prime if prime is None else prime
        if u in self.custom_p_polys:
            return self.custom_p_polys[u](x_pt) % p
        if u >= self.M:
            return 0
        return arith_clause(self.clauses[u], x_pt, p)

    def eval_p_chain_at_z(self, z, x_pt, prime=None):
        p = self.prime if prime is None else prime
        if z in self.custom_p_chain_polys:
            return self.custom_p_chain_polys[z](x_pt) % p
        if z >= self.T_res:
            return 0
        return arith_clause(self.chain_clauses[z], x_pt, p)


def verify_drat_eac_exhaustive(
    oracle,
    prime=None,
    legacy_merged_l125=False,
    legacy_merged_l133=False,
):
    """Exact verification of ALL DRATCertify EAC polynomials across ALL Boolean
    points (for DegreeReduction{...} == 0 identities) and random field points
    for multilinear identities, returning (ok, failing_gadget_name).
    """
    p = oracle.prime if prime is None else prime
    n = oracle.n
    m = oracle.m
    M = oracle.M
    R_rat = oracle.R_rat
    T_res = oracle.T_res
    Y_dom = 1 << oracle.y_bits
    L_dom = 1 << oracle.l_bits
    W_dom = 1 << oracle.w_bits
    B_dom = 1 << oracle.b_bits

    # Round-0 parameter & prime threshold: m < M < 2^{|Y|}, R_rat <= 2^{|W|}, T_res <= 2^{|Z|}, p > max(8M^2+4T, 4n)
    T_tot = M + R_rat + T_res
    if not (m < M < Y_dom and R_rat <= W_dom and T_res <= (1 << oracle.z_bits)):
        return False, "Round0(width_bounds)"
    if p <= max(8 * M * M + 4 * T_tot, 4 * n):
        return False, "Round0(prime_too_small)"

    all_x = [bits_of(mask, n) for mask in range(1 << n)]

    # 1. GadgetBinary(p), GadgetBinary(slack), GadgetInitial(p), GadgetEmptyClause(p)
    for u in range(M):
        for x_pt in all_x:
            pv = oracle.eval_p_at_u(u, x_pt, p)
            if (pv * (1 - pv)) % p != 0:
                return False, f"GadgetBinary(p) at u={u}"
            if u < m:
                if pv != arith_clause(oracle.phi_clauses[u], x_pt, p):
                    return False, f"GadgetInitial(p) at u={u}"
        if u == M - 1:
            for x_pt in all_x:
                if oracle.eval_p_at_u(u, x_pt, p) != 0:
                    return False, "GadgetEmptyClause(p)"

    for t in range(W_dom):
        for b in range(B_dom):
            sv = oracle.slack[t][b]
            if (sv * (1 - sv)) % p != 0:
                return False, f"GadgetBinary(slack) at t={t},b={b}"

    # 2. GadgetClause(p, pos, neg, lit)
    for u in range(M):
        for r in range(n):
            pr = oracle.pos[u][r]
            nr = oracle.neg[u][r]
            if (pr * (1 - pr)) % p != 0 or (nr * (1 - nr)) % p != 0:
                return False, f"GadgetBinary(pos/neg) at u={u},r={r}"
            if (pr * nr) % p != 0:
                return False, f"GadgetClause complementary at u={u},r={r}"
            if oracle.lit[u][2 * r] != pr or oracle.lit[u][2 * r + 1] != nr:
                return False, f"GadgetLitSync at u={u},r={r}"
            for x_pt in all_x:
                x1 = list(x_pt)
                x1[r] = 1
                x0 = list(x_pt)
                x0[r] = 0
                q1 = (1 - oracle.eval_p_at_u(u, x1, p)) % p
                q0 = (1 - oracle.eval_p_at_u(u, x0, p)) % p
                expr = ((1 - pr - nr) * (q1 - q0) + pr * q1 + nr * q0) % p
                if expr != 0:
                    return False, f"GadgetClause(q) at u={u},r={r},x={x_pt}"
        for lam in range(2 * n, L_dom):
            if oracle.lit[u][lam] != 0:
                return False, f"GadgetLitPadding at u={u},lam={lam}"

    # 3. GadgetRegressive(d): u < d(u) <= M for u < M
    for u in range(M):
        du = oracle.d_int[u]
        if not (u < du <= M):
            return False, f"GadgetRegressive(d) at u={u}, d={du}"

    # 4. GadgetPivot: piv(i, bar_ell) valid, i < m or i >= M => not RAT, ell_i in C_i
    for i in range(M):
        piv = oracle.pivots[i]
        is_rat = 1 if piv is not None else 0
        if i < m and is_rat != 0:
            return False, f"GadgetPivot(initial) at i={i}"
        if is_rat:
            if not (0 <= piv < 2 * n):
                return False, f"GadgetPivot(range) at i={i}"
            ell_i = piv ^ 1
            if oracle.lit[i][ell_i] != 1:
                return False, f"GadgetPivot(ell in C_i) at i={i}"

    # 5. GadgetCount(c) & GadgetOffset(s)
    for i in range(Y_dom):
        expected_c = 0
        if i < M and oracle.pivots[i] is not None:
            bar_ell = oracle.pivots[i]
            for j in range(M):
                if j < i < oracle.d_int[j] and oracle.lit[j][bar_ell] == 1:
                    expected_c += 1
        if (oracle.c[i] - expected_c) % p != 0:
            return False, f"GadgetCount at i={i}"
    if oracle.s[0] % p != 0 or (oracle.s[M] - R_rat) % p != 0:
        return False, "GadgetOffset(endpoints)"
    for i in range(M):
        if (oracle.s[i + 1] - oracle.s[i] - oracle.c[i]) % p != 0:
            return False, f"GadgetOffset(succ) at i={i}"

    # 6. GadgetTaskTable (t in 0..R_rat-1): packed slack(W, B) & direct [A < B] active comparators
    for t in range(R_rat):
        i = oracle.rat_step[t]
        j = oracle.rat_partner[t]
        if not (0 <= i < M) or i < m or oracle.pivots[i] is None:
            return False, f"GadgetTask(step) at t={t}"
        if not (0 <= j < M):
            return False, f"GadgetTask(partner) at t={t}"
        # Slice bounds via single packed slack(W, B)
        delta_t = oracle.int_delta(t)
        eta_t = oracle.int_eta(t)
        if (t - oracle.s[i] - delta_t) % p != 0:
            return False, f"GadgetTask(slice_low) at t={t}"
        if (oracle.c[i] - 1 - delta_t - eta_t) % p != 0:
            return False, f"GadgetTask(slice_high) at t={t}"
        # Active partner validity via direct [Y <= Y'] and [Y'' <= Y] comparators
        i_bits = bits_of(i, oracle.y_bits)
        j_bits = bits_of(j, oracle.y_bits)
        dj_bits = bits_of(oracle.d_int[j], oracle.y_bits)
        le_ij = (1 - eval_lt_vars(oracle.y_bits, j_bits, i_bits, p)) % p
        le_dji = (1 - eval_lt_vars(oracle.y_bits, i_bits, dj_bits, p)) % p
        if le_ij != 0 or le_dji != 0:
            return False, f"GadgetTask(active) at t={t}"
        # Partner contains bar_ell_i
        if oracle.lit[j][oracle.pivots[i]] != 1:
            return False, f"GadgetTask(lit) at t={t}"
        # Key = M * i + j & strict order via packed slack(W, B)
        if (oracle.key[t] - (M * i + j)) % p != 0:
            return False, f"GadgetTask(key) at t={t}"
        if t + 1 < R_rat:
            g_t = oracle.int_gamma(t)
            if (oracle.key[t + 1] - oracle.key[t] - 1 - g_t) % p != 0:
                return False, f"GadgetTask(strict_order) at t={t}"

    # 7. GadgetChainValid & GadgetResolution (exact K_ant-bit pointer split equations)
    y_mask = (1 << oracle.y_bits) - 1
    z_mask = (1 << oracle.z_bits) - 1
    for z in range(T_res):
        i = oracle.chain_step[z]
        if (oracle.cstep_int[z] - i) % p != 0:
            return False, f"GadgetChain(cstep_int) at z={z}"
        if not (m <= i < M):
            return False, f"GadgetChain(step) at z={z}"
        ants = [
            (oracle.chain_from_tl1[z], oracle.chain_a1[z]),
            (oracle.chain_from_tl2[z], oracle.chain_a2[z]),
        ]
        resolved_ants = []
        for from_tl, a in ants:
            if not (0 <= a < (1 << oracle.k_ant)):
                return False, f"GadgetChain(a_range) at z={z}, a={a}"
            if from_tl == 1:
                a_y = a & y_mask
                a_hi_y = a >> oracle.y_bits
                # Four separate Deg equations (PROOF.md G6 fromTL_k=1)
                if a_hi_y % p != 0:
                    return False, f"GadgetChain(active_hi) at z={z}, a={a}"
                if a_y >= M:
                    return False, f"GadgetChain(active_oob) at z={z}, a={a}"
                if i <= a_y:
                    return False, f"GadgetChain(active_lt) at z={z}, a={a}"
                if oracle.d_int[a_y] <= i:
                    return False, f"GadgetChain(active_del) at z={z}, a={a}"
                resolved_ants.append((1, a_y))
            else:
                a_z = a & z_mask
                a_hi_z = a >> oracle.z_bits
                le_z_az = 1 if z <= a_z else 0
                cstep_diff = (oracle.cstep_int[z] - oracle.cstep_int[a_z]) % p
                if legacy_merged_l125:
                    # Legacy broken combined L125 sum (Re-Audit 1 Defect A)
                    merged = (a_hi_z + le_z_az + cstep_diff * cstep_diff) % p
                    if merged != 0:
                        return False, f"GadgetChain(legacy_l125) at z={z}, a={a}"
                else:
                    # Patched three separate Deg_{Z,A} equations (PROOF.md G6 fromTL_k=0)
                    if a_hi_z % p != 0:
                        return False, f"GadgetChain(chain_ant_hi) at z={z}, a={a}"
                    if le_z_az != 0:
                        return False, f"GadgetChain(chain_ant_lt) at z={z}, a={a}"
                    if cstep_diff != 0:
                        return False, f"GadgetChain(chain_ant_step) at z={z}, a={a}"
                resolved_ants.append((0, a_z))

        for x_pt in all_x:
            pz = oracle.eval_p_chain_at_z(z, x_pt, p)
            if (pz * (1 - pz)) % p != 0:
                return False, f"GadgetBinary(p_chain) at z={z}"
            pa1 = (
                oracle.eval_p_at_u(resolved_ants[0][1], x_pt, p)
                if resolved_ants[0][0] == 1
                else oracle.eval_p_chain_at_z(resolved_ants[0][1], x_pt, p)
            )
            pa2 = (
                oracle.eval_p_at_u(resolved_ants[1][1], x_pt, p)
                if resolved_ants[1][0] == 1
                else oracle.eval_p_chain_at_z(resolved_ants[1][1], x_pt, p)
            )
            if (pa1 * pa2 * (1 - pz)) % p != 0:
                return False, f"GadgetResolution at z={z}, x={x_pt}"

    # 8. GadgetTaskEnds: RUP steps and RAT tasks (split [T_res <= Z] and cstep checks)
    for i in range(m, M):
        if oracle.pivots[i] is None:
            if i not in oracle.rup_end:
                return False, f"GadgetRupEnd(missing) at i={i}"
            z = oracle.rup_end[i]
            if not (0 <= z < (1 << oracle.z_bits)):
                return False, f"GadgetRupEnd(z_range) at i={i}"
            oob_flag = 1 if T_res <= z else 0
            cstep_diff = (i - oracle.cstep_int[z]) % p
            if legacy_merged_l133:
                # Legacy broken combined L133 sum (Re-Audit 1 Defect B)
                if (oob_flag + cstep_diff) % p != 0:
                    return False, f"GadgetRupEnd(legacy_l133) at i={i}"
            else:
                if oob_flag != 0:
                    return False, f"GadgetRupEnd(oob) at i={i}"
                if cstep_diff != 0:
                    return False, f"GadgetRupEnd(step) at i={i}"
            for x_pt in all_x:
                pz = oracle.eval_p_chain_at_z(z, x_pt, p)
                pi = oracle.eval_p_at_u(i, x_pt, p)
                if (pz * (1 - pi)) % p != 0:
                    return False, f"GadgetRupEnd(impl) at i={i}, x={x_pt}"

    for t in range(R_rat):
        i = oracle.rat_step[t]
        j = oracle.rat_partner[t]
        bar_ell = oracle.pivots[i]
        var = bar_ell >> 1
        ell_true_val = 1 if (bar_ell & 1) == 1 else 0
        if oracle.rat_is_taut[t] == 1:
            for x_pt in all_x:
                x_flip = list(x_pt)
                x_flip[var] = ell_true_val
                q_i = (1 - oracle.eval_p_at_u(i, x_pt, p)) % p
                q_j_flip = (1 - oracle.eval_p_at_u(j, x_flip, p)) % p
                if (q_i * q_j_flip) % p != 0:
                    return False, f"GadgetRatTaut at t={t}, x={x_pt}"
        else:
            z = oracle.rat_end[t]
            if not (0 <= z < T_res) or (oracle.cstep_int[z] - i) % p != 0:
                return False, f"GadgetRatEnd(step/oob) at t={t}"
            for x_pt in all_x:
                x_flip = list(x_pt)
                x_flip[var] = ell_true_val
                pz = oracle.eval_p_chain_at_z(z, x_pt, p)
                q_i = (1 - oracle.eval_p_at_u(i, x_pt, p)) % p
                q_j_flip = (1 - oracle.eval_p_at_u(j, x_flip, p)) % p
                if (pz * q_i * q_j_flip) % p != 0:
                    return False, f"GadgetRatEnd(impl) at t={t}, x={x_pt}"

    # 9. Algebraic EAC consistency checks at random GF(p) points
    rng = random.Random(42)
    for _ in range(3):
        yp_pt = [rng.randrange(p) for _ in range(oracle.y_bits)]
        cyp = chi_table(oracle.y_bits, yp_pt, p)
        diff_at_yp = 0
        for i in range(M):
            bar_ell = oracle.pivots[i]
            cnt_i = 0
            if bar_ell is not None:
                i_bits = bits_of(i, oracle.y_bits)
                for j in range(M):
                    j_bits = bits_of(j, oracle.y_bits)
                    lt_ji = eval_lt_vars(oracle.y_bits, j_bits, i_bits, p)
                    lt_id = eval_lt_const(oracle.y_bits, i_bits, oracle.d_int[j], p)
                    cnt_i = (cnt_i + lt_ji * lt_id * oracle.lit[j][bar_ell]) % p
            diff_at_yp = (diff_at_yp + cyp[i] * ((oracle.c[i] - cnt_i) % p)) % p
        if diff_at_yp != 0:
            return False, "GadgetCount(GF_p DegreeReduction{Y'})"

    for _ in range(3):
        y_pt = [rng.randrange(p) for _ in range(oracle.y_bits)]
        yp_pt = [rng.randrange(p) for _ in range(oracle.y_bits)]
        cy = chi_table(oracle.y_bits, y_pt, p)
        cyp = chi_table(oracle.y_bits, yp_pt, p)
        acc = 0
        for i in range(M):
            diff = (oracle.s[i + 1] - oracle.s[i] - oracle.c[i]) % p
            acc = (acc + cy[i] * cyp[i + 1] * diff) % p
        if acc != 0:
            return False, "GadgetOffset(GF_p Succ)"

    r_bits = max(1, (n - 1).bit_length())
    for _ in range(3):
        y_pt = [rng.randrange(p) for _ in range(oracle.y_bits)]
        r_pt = [rng.randrange(p) for _ in range(r_bits)]
        l_pt = [rng.randrange(p) for _ in range(oracle.l_bits)]
        cy = chi_table(oracle.y_bits, y_pt, p)
        cr = chi_table(r_bits, r_pt, p)
        cl = chi_table(oracle.l_bits, l_pt, p)
        pos_neg_acc = 0
        lit_oob_acc = 0
        piv_oob_acc = 0
        israt_m_acc = 0
        for u in range(M):
            for r in range(n):
                pos_neg_acc = (pos_neg_acc + cy[u] * cr[r] * oracle.pos[u][r] * oracle.neg[u][r]) % p
            for lam in range(2 * n, L_dom):
                lit_oob_acc = (lit_oob_acc + cy[u] * cl[lam] * oracle.lit[u][lam]) % p
                if oracle.pivots[u] == lam:
                    piv_oob_acc = (piv_oob_acc + cy[u] * cl[lam]) % p
            if u < m and oracle.pivots[u] is not None:
                israt_m_acc = (israt_m_acc + cy[u]) % p
        if pos_neg_acc or lit_oob_acc or piv_oob_acc or israt_m_acc:
            return False, "GadgetDegGuards(GF_p G2/G3)"

    # Random GF(p) check of packed slack(W, B) binary, slice bounds (L104), and strict key order (L106)
    for _ in range(3):
        w_pt = [rng.randrange(p) for _ in range(oracle.w_bits)]
        wp_pt = [rng.randrange(p) for _ in range(oracle.w_bits)]
        b_pt = [rng.randrange(p) for _ in range(oracle.b_bits)]
        cw = chi_table(oracle.w_bits, w_pt, p)
        cwp = chi_table(oracle.w_bits, wp_pt, p)
        cb = chi_table(oracle.b_bits, b_pt, p)
        slack_bin_acc = 0
        for t in range(W_dom):
            for b in range(B_dom):
                sv = oracle.slack[t][b]
                slack_bin_acc = (slack_bin_acc + cw[t] * cb[b] * sv * (1 - sv)) % p
        if slack_bin_acc != 0:
            return False, "GadgetBinary(GF_p slack)"

        # Verify Pev-projection consistency at random w_pt against direct table evaluation
        ev_delta = oracle.eval_int_delta(w_pt, p)
        ev_eta = oracle.eval_int_eta(w_pt, p)
        ev_gamma = oracle.eval_int_gamma(w_pt, p)
        tab_delta = 0
        tab_eta = 0
        tab_gamma = 0
        for t in range(W_dom):
            tab_delta = (tab_delta + cw[t] * oracle.int_delta(t)) % p
            tab_eta = (tab_eta + cw[t] * oracle.int_eta(t)) % p
            tab_gamma = (tab_gamma + cw[t] * oracle.int_gamma(t)) % p
        if ev_delta != tab_delta or ev_eta != tab_eta or ev_gamma != tab_gamma:
            return False, "GadgetSlackPev(GF_p)"

        slice_low_acc = 0
        slice_high_acc = 0
        strict_ord_acc = 0
        for t in range(R_rat):
            i = oracle.rat_step[t]
            slice_low_acc = (slice_low_acc + cw[t] * (t - oracle.s[i] - oracle.int_delta(t))) % p
            slice_high_acc = (slice_high_acc + cw[t] * (oracle.c[i] - 1 - oracle.int_delta(t) - oracle.int_eta(t))) % p
            if t + 1 < R_rat:
                strict_ord_acc = (
                    strict_ord_acc + cw[t] * cwp[t + 1] * (oracle.key[t + 1] - oracle.key[t] - 1 - oracle.int_gamma(t))
                ) % p
        if slice_low_acc or slice_high_acc or strict_ord_acc:
            return False, "GadgetTaskSlack(GF_p L104/L106)"

    return True, "OK"


def build_benchmark_1_non_rup_rat_with_deletion():
    """4-variable UNSAT CNF where step 9 is NON-RUP RAT requiring deletion d(8)=9."""
    x0, nx0 = 0, 1
    x1, nx1 = 2, 3
    x2, nx2 = 4, 5
    x3, nx3 = 6, 7

    phi = [
        [x0, x1, x2],    # 0
        [x0, x1, nx2],   # 1
        [x0, nx1, x2],   # 2
        [x0, nx1, nx2],  # 3
        [nx0, x1, x2],   # 4
        [nx0, x1, nx2],  # 5
        [nx0, nx1, x2],  # 6
        [nx0, nx1, nx2], # 7
        [nx0, x3],       # 8: prevents (x0) from being RAT until deleted!
    ]
    clauses = list(phi) + [
        [x0],   # 9  (RAT on x0)
        [x1],   # 10 (RAT on x1)
        [],     # 11 (RUP -> empty clause)
    ]
    M = len(clauses)
    deletions = [M] * M
    deletions[8] = 9
    pivots = [None] * M
    pivots[9] = nx0
    pivots[10] = nx1

    chain_clauses = []
    chain_step = []
    chain_from_tl1 = []
    chain_a1 = []
    chain_from_tl2 = []
    chain_a2 = []

    def add_res(step, f1, a1, f2, a2, res_clause):
        idx = len(chain_clauses)
        chain_clauses.append(res_clause)
        chain_step.append(step)
        chain_from_tl1.append(f1)
        chain_a1.append(a1)
        chain_from_tl2.append(f2)
        chain_a2.append(a2)
        return idx

    rat_step = []
    rat_partner = []
    rat_end = []
    rat_is_taut = []
    rup_end = {}

    for j in [4, 5, 6, 7]:
        c_idx = j - 4
        z = add_res(9, 1, c_idx, 1, c_idx, clauses[c_idx])
        rat_step.append(9)
        rat_partner.append(j)
        rat_end.append(z)
        rat_is_taut.append(0)

    z = add_res(10, 1, 0, 1, 0, clauses[0])
    rat_step.append(10); rat_partner.append(2); rat_end.append(z); rat_is_taut.append(0)
    z = add_res(10, 1, 1, 1, 1, clauses[1])
    rat_step.append(10); rat_partner.append(3); rat_end.append(z); rat_is_taut.append(0)
    z = add_res(10, 1, 9, 1, 4, [x1, x2])
    rat_step.append(10); rat_partner.append(6); rat_end.append(z); rat_is_taut.append(0)
    z = add_res(10, 1, 9, 1, 5, [x1, nx2])
    rat_step.append(10); rat_partner.append(7); rat_end.append(z); rat_is_taut.append(0)

    z1 = add_res(11, 1, 9, 1, 6, [nx1, x2])
    z2 = add_res(11, 0, z1, 1, 10, [x2])
    z3 = add_res(11, 1, 9, 1, 7, [nx1, nx2])
    z4 = add_res(11, 0, z3, 1, 10, [nx2])
    z5 = add_res(11, 0, z2, 0, z4, [])
    rup_end[11] = z5

    return DRATOracle(
        4, phi, clauses, deletions, pivots,
        chain_clauses, chain_step,
        chain_from_tl1, chain_a1, chain_from_tl2, chain_a2,
        rup_end, rat_step, rat_partner, rat_end, rat_is_taut,
    )


def build_benchmark_2_taut_and_pure_rat():
    """3-variable UNSAT proof exercising pure-literal RAT (c(i)=0) and tautological RAT resolvent."""
    x0, nx0 = 0, 1
    x1, nx1 = 2, 3
    x2, nx2 = 4, 5
    phi = [
        [x0, x1],   # 0
        [nx0, x1],  # 1
        [nx1],      # 2
        [nx1, nx2], # 3
    ]
    clauses = list(phi) + [
        [x1, x2],  # 4: RAT on x2, partner 3=(~x1 v ~x2) -> TAUTOLOGY
        [x0, x2],  # 5: RAT on x2 after d[3]=5 -> c(5)=0 (0 partners)
        [],        # 6: RUP ()
    ]
    M = len(clauses)
    deletions = [M] * M
    deletions[3] = 5
    pivots = [None] * M
    pivots[4] = nx2
    pivots[5] = nx2

    chain_clauses = []
    chain_step = []
    chain_from_tl1, chain_a1, chain_from_tl2, chain_a2 = [], [], [], []

    def add_res(step, f1, a1, f2, a2, res_clause):
        idx = len(chain_clauses)
        chain_clauses.append(res_clause)
        chain_step.append(step)
        chain_from_tl1.append(f1); chain_a1.append(a1)
        chain_from_tl2.append(f2); chain_a2.append(a2)
        return idx

    rat_step = [4]
    rat_partner = [3]
    rat_end = [0]
    rat_is_taut = [1]

    z1 = add_res(6, 1, 0, 1, 1, [x1])
    z2 = add_res(6, 0, z1, 1, 2, [])
    rup_end = {6: z2}

    return DRATOracle(
        3, phi, clauses, deletions, pivots,
        chain_clauses, chain_step,
        chain_from_tl1, chain_a1, chain_from_tl2, chain_a2,
        rup_end, rat_step, rat_partner, rat_end, rat_is_taut,
    )


def build_benchmark_3_pure_rup_r_rat_zero():
    """Pure RUP proof with deletions (R_rat = 0)."""
    x0, nx0, x1, nx1 = 0, 1, 2, 3
    phi = [[x0], [nx0, x1], [nx1]]
    clauses = list(phi) + [[x1], []]
    M = len(clauses)
    deletions = [M] * M
    deletions[0] = 4
    pivots = [None] * M
    chain_clauses = [[x1], []]
    chain_step = [3, 4]
    chain_from_tl1 = [1, 1]
    chain_a1 = [0, 3]
    chain_from_tl2 = [1, 1]
    chain_a2 = [1, 2]
    rup_end = {3: 0, 4: 1}
    return DRATOracle(
        2, phi, clauses, deletions, pivots,
        chain_clauses, chain_step,
        chain_from_tl1, chain_a1, chain_from_tl2, chain_a2,
        rup_end, [], [], [], [],
    )


def run_adversarial_attacks():
    # Attack 1: Omitting active RAT partner j=7 at step 9 in Benchmark 1
    bad1 = build_benchmark_1_non_rup_rat_with_deletion()
    bad1.rat_step.pop(3)
    bad1.rat_partner.pop(3)
    bad1.rat_end.pop(3)
    bad1.rat_is_taut.pop(3)
    bad1.R_rat -= 1
    ok, msg = verify_drat_eac_exhaustive(bad1)
    assert not ok, f"Attack 1 unexpectedly passed: {msg}"

    # Attack 2: Duplicate RAT partner [4, 4, 5, 6] instead of [4, 5, 6, 7]
    bad2 = build_benchmark_1_non_rup_rat_with_deletion()
    bad2.rat_partner[1] = 4
    bad2.key[1] = bad2.M * bad2.rat_step[1] + 4
    bad2.set_gamma_bits(0, (bad2.key[1] - bad2.key[0] - 1) % P)
    bad2.set_gamma_bits(1, (bad2.key[2] - bad2.key[1] - 1) % P)
    ok, msg = verify_drat_eac_exhaustive(bad2)
    assert not ok, f"Attack 2 unexpectedly passed: {msg}"

    # Attack 3: Non-clause XOR function p_9(X) = x0 XOR x1 on derived clause u=9
    bad3 = build_benchmark_1_non_rup_rat_with_deletion()
    bad3.custom_p_polys[9] = lambda x: (x[0] ^ x[1])
    ok, msg = verify_drat_eac_exhaustive(bad3)
    assert not ok and "GadgetClause" in msg, f"Attack 3 wrong outcome: {ok}, {msg}"

    # Attack 4: On a SATISFIABLE CNF, try to cheat by resurrecting deleted clause
    sat_phi = [[0], [2]]  # x0 and x1 -> SAT
    bad4 = DRATOracle(
        2, sat_phi, sat_phi + [[]], [2, 3, 3], [None, None, None],
        [[]], [2], [1], [0], [1], [1], {2: 0}, [], [], [], [],
    )
    ok, msg = verify_drat_eac_exhaustive(bad4)
    assert not ok, f"Attack 4 unexpectedly passed: {msg}"

    # Attack 5: Cross-step / cyclic chain reuse (step 11 uses cyclic z=T_res-1 -> T_res-1)
    bad5 = build_benchmark_1_non_rup_rat_with_deletion()
    bad5.chain_from_tl1[-1] = 0
    bad5.chain_a1[-1] = bad5.T_res - 1
    ok, msg = verify_drat_eac_exhaustive(bad5)
    assert not ok and "chain_ant" in msg, f"Attack 5 wrong outcome: {ok}, {msg}"

    # Attack 6: False pivot ell_i not in C_i (step 9 claims pivot x1 instead of x0)
    bad6 = build_benchmark_1_non_rup_rat_with_deletion()
    bad6.pivots[9] = 3
    ok, msg = verify_drat_eac_exhaustive(bad6)
    assert not ok and "GadgetPivot" in msg, f"Attack 6 wrong outcome: {ok}, {msg}"

    # Attack 7 (Pass-1 Defect 1): Out-of-bounds rupEnd(1) = 3 >= T_res = 3 on SAT phi = (x0)
    x0, nx0 = 0, 1
    bad7 = DRATOracle(
        1, [[x0]], [[x0], []], [2, 2], [None, None],
        [[x0], [x0], [x0]], [1, 1, 1], [1, 1, 1], [0, 0, 0], [1, 1, 1], [0, 0, 0],
        {1: 3}, [], [], [], [],
    )
    ok, msg = verify_drat_eac_exhaustive(bad7)
    assert not ok and "GadgetRupEnd" in msg, f"Attack 7 wrong outcome: {ok}, {msg}"

    # Attack 8 (Pass-1 Defect 2): Out-of-bounds step(0) = 9, partner(0) = 8 >= M = 8 on SAT phi = (~x0)
    phi8 = [[nx0]]
    clauses8 = [[nx0]] * 6 + [[x0], []]
    dels8 = [8] + [6] * 5 + [8, 8]
    pivs8 = [None] * 6 + [nx0, None]
    bad8 = DRATOracle(
        1, phi8, clauses8, dels8, pivs8,
        [[nx0]] * 5 + [[]], [1, 2, 3, 4, 5, 7],
        [1, 1, 1, 1, 1, 1], [0, 0, 0, 0, 0, 0],
        [1, 1, 1, 1, 1, 1], [0, 0, 0, 0, 0, 6],
        {1: 0, 2: 1, 3: 2, 4: 3, 5: 4, 7: 5},
        [9], [8], [0], [1],
    )
    ok, msg = verify_drat_eac_exhaustive(bad8)
    assert not ok and "GadgetTask(step)" in msg, f"Attack 8 wrong outcome: {ok}, {msg}"

    # Attack 9 (Pass-1 Defect 3): M=16, T=20 wraparound key check at p=1109 vs p=2129
    M9, T9, y_bits9 = 16, 20, 5
    p_old = 1109
    assert p_old > 4 * M9 * M9 + 4 * T9 and p_old <= 8 * M9 * M9 + 4 * T9
    gamma_bad = (100 - 254 - 1) % p_old
    assert gamma_bad == 954 and gamma_bad < (1 << (2 * y_bits9))
    p_new = 2129
    assert p_new > 8 * M9 * M9 + 4 * T9 and (1 << (2 * y_bits9)) < p_new // 2
    assert ((100 - 254 - 1) % p_new) >= (1 << (2 * y_bits9))

    # Attack 10 (Re-Audit 1 Defect A, p = 2129): Full cheating-prover DRATOracle on SAT phi = (x0)
    # M = 2 (C0=(x0), C1=bot), T_res = 3, A_{hi,Z} = 0, A_Z = 3 >= T_res, r = 372 (372^2 == -1 mod 2129)
    p10 = 2129
    r10 = 372
    assert (r10 * r10 + 1) % p10 == 0
    bad10 = DRATOracle(
        1,
        [[x0]],
        [[x0], []],
        [2, 2],
        [None, None],
        [[], [x0], [x0]],
        [1, 1, 1],
        [0, 1, 1],
        [3, 0, 0],
        [0, 1, 1],
        [3, 0, 0],
        {1: 0},
        [], [], [], [],
        custom_p_chain_polys={3: (lambda _x: 0)},
        cstep_int_override={3: (1 - r10) % p10},
        prime=p10,
    )
    ok_legacy10, msg_legacy10 = verify_drat_eac_exhaustive(bad10, prime=p10, legacy_merged_l125=True)
    assert ok_legacy10, f"Attack 10 should break legacy L125 at p=2129: {msg_legacy10}"
    ok_fixed10, msg_fixed10 = verify_drat_eac_exhaustive(bad10, prime=p10, legacy_merged_l125=False)
    assert not ok_fixed10 and "chain_ant" in msg_fixed10, f"Attack 10 wrong fixed outcome: {ok_fixed10}, {msg_fixed10}"

    # Attack 11 (Re-Audit 1 Defect A, p = 2^61 - 1): Full cheating-prover DRATOracle on SAT phi = (x0)
    # M = 8 (C0=(x0), C1..C6=(x0) pure-literal RAT on x0 with c(u)=0, C7=bot RUP),
    # T_res = 3 (|Y|=4, |Z|=2, K_ant=4), a_k(0) = 11 -> A_{hi,Z} = 2, A_Z = 3 >= T_res,
    # r = 1033321771269002680 (r^2 == -3 mod 2^61-1)
    r11 = 1033321771269002680
    assert (r11 * r11 + 3) % P == 0
    bad11 = DRATOracle(
        1,
        [[x0]],
        [[x0]] * 7 + [[]],
        [8] * 8,
        [None] + [nx0] * 6 + [None],
        [[], [x0], [x0]],
        [7, 7, 7],
        [0, 1, 1],
        [11, 0, 0],
        [0, 1, 1],
        [11, 0, 0],
        {7: 0},
        [], [], [], [],
        custom_p_chain_polys={3: (lambda _x: 0)},
        cstep_int_override={3: (7 - r11) % P},
        prime=P,
    )
    ok_legacy11, msg_legacy11 = verify_drat_eac_exhaustive(bad11, prime=P, legacy_merged_l125=True)
    assert ok_legacy11, f"Attack 11 should break legacy L125 at p=2^61-1: {msg_legacy11}"
    ok_fixed11, msg_fixed11 = verify_drat_eac_exhaustive(bad11, prime=P, legacy_merged_l125=False)
    assert not ok_fixed11 and "chain_ant" in msg_fixed11, f"Attack 11 wrong fixed outcome: {ok_fixed11}, {msg_fixed11}"

    # Attack 12 (Re-Audit 1 Defect B): Full cheating-prover DRATOracle on SAT phi = (x0)
    # rupEnd(1) = z_oob = T_res = 3 with cstep_int(3) = 2 cancels [3 <= 3] + 1 - 2 == 0 in legacy L133!
    for p12 in (2129, P):
        bad12 = DRATOracle(
            1,
            [[x0]],
            [[x0], []],
            [2, 2],
            [None, None],
            [[x0], [x0], [x0]],
            [1, 1, 1],
            [1, 1, 1],
            [0, 0, 0],
            [1, 1, 1],
            [0, 0, 0],
            {1: 3},
            [], [], [], [],
            custom_p_chain_polys={3: (lambda _x: 0)},
            cstep_int_override={3: 2},
            prime=p12,
        )
        ok_legacy12, msg_legacy12 = verify_drat_eac_exhaustive(bad12, prime=p12, legacy_merged_l133=True)
        assert ok_legacy12, f"Attack 12 should break legacy L133 at p={p12}: {msg_legacy12}"
        ok_fixed12, msg_fixed12 = verify_drat_eac_exhaustive(bad12, prime=p12, legacy_merged_l133=False)
        assert not ok_fixed12 and "GadgetRupEnd(oob)" in msg_fixed12, (
            f"Attack 12 wrong fixed outcome at p={p12}: {ok_fixed12}, {msg_fixed12}"
        )


def main():
    for idx, builder in enumerate(
        [
            build_benchmark_1_non_rup_rat_with_deletion,
            build_benchmark_2_taut_and_pure_rat,
            build_benchmark_3_pure_rup_r_rat_zero,
        ],
        start=1,
    ):
        oracle = builder()
        ok, msg = verify_drat_eac_exhaustive(oracle)
        assert ok, f"Benchmark {idx} failed: {msg}"

    run_adversarial_attacks()
    print("PASS")


if __name__ == "__main__":
    main()
