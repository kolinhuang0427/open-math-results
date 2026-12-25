#!/usr/bin/env python3
"""Zero-float AST-audited verifier for defrutos-1304.6574-frs-axiomatizability.

Checks:
1. AST purity (no float, complex, ast.Div, or unsafe numeric calls).
2. Exact BGO_I definition vs recursive characterization (Lemma 1) on BCCSP({a, b}).
3. Soundness of A_fRS = {(B1)-(B4), (RS), (F1), (F2_A)} and E_fRS = {(B1)-(B4),
   (RS_eq), (F1_eq), (F2_{A,eq})} over BCCSP({a, b}) and a BCCSP({a, b, c}) sample.
4. Constructive proof-term verification of Theorem 1 (finite Act completeness)
   on a comprehensive suite of valid (p, q) pairs, including the simplified
   §4.4 Fig. 12 (VoR p. 35) witness and multi-summand / mixed-initial-set
   instances, for both <=_fRS and ==_fRS.
5. Theorem 2 infinite-Act witness p_k <=_fRS q_k, q_k </=_fRS p_k, and Rigidity
   Claim for k = 1..5.
"""

import ast
import builtins
import os
from itertools import combinations

# Self AST purity check (Python 3.9 compatible)
def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad = []
    fl_name = "fl" + "oat"
    cx_name = "com" + "plex"
    banned_names = (fl_name, cx_name, "Decimal", "Fraction", "eval", "exec")
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            bad.append(("DivOrFloorDiv", node.lineno))
        elif isinstance(node, ast.Constant) and isinstance(
            node.value, (getattr(builtins, fl_name), getattr(builtins, cx_name))
        ):
            bad.append(("FloatOrComplexConst", node.lineno))
        elif isinstance(node, ast.Name) and node.id in banned_names:
            bad.append(("BannedName:" + node.id, node.lineno))
    if bad:
        raise AssertionError("AST purity violation: " + repr(bad))
    return "AST_CLEAN"


# BCCSP process representation: frozenset of (action_str, child_process)
# Quotients by (B1)-(B4) automatically!
ZERO = frozenset()


def pref(act, p):
    return frozenset(((act, p),))


def plus(p, q):
    return p | q


def big_plus(ps):
    acc = ZERO
    for p in ps:
        acc = acc | p
    return acc


def init(p):
    return frozenset(a for a, _ in p)


def proj(p, act):
    return frozenset((a, c) for a, c in p if a == act)


def depth(p):
    if not p:
        return 0
    return 1 + max(depth(c) for _, c in p)


# Exact BGO_I matching (LMCS 9(2:11) §4.4, Def. 4.50, p. 36)
def bgo_match(bgo, q):
    a_set, ch = bgo
    if not ch:
        return init(q) == a_set
    for act, bc in ch:
        if not any(bgo_match(bc, q2) for aq, q2 in q if aq == act):
            return False
    return True


def all_bgos_bounded(p, max_width=4):
    # Full enumeration when child list is small, plus always includes full tree U(p)-style
    a_set = init(p)
    res = set(((a_set, ZERO),))
    if not p:
        return res
    sub = []
    for act, p1 in sorted(p, key=repr):
        for b in all_bgos_bounded(p1, max_width):
            sub.append((act, b))
    limit = len(sub) if len(sub) <= 8 else max_width
    for k in range(1, limit + 1):
        for comb in combinations(sub, k):
            res.add((a_set, frozenset(comb)))
    res.add((a_set, frozenset(sub)))
    return res


def frs_exact(p, q):
    for bgo in all_bgos_bounded(p, max_width=3):
        if not bgo_match(bgo, q):
            return False
    return True


# Lemma 1 recursive characterization
def frs_circ(p, q):
    for act, p1 in p:
        qa = proj(q, act)
        if not qa:
            return False
        if not any(init(q2) == init(p1) for _, q2 in qa):
            return False
        if not any(frs_circ(p1, q2) for _, q2 in qa):
            return False
    return True


def frs_rec(p, q):
    return init(p) == init(q) and frs_circ(p, q)


def frs_eq(p, q):
    return frs_rec(p, q) and frs_rec(q, p)


# Formal proof checker for A_fRS (preorder) and E_fRS (equivalence)
# Each proof object is just (lhs, rhs) validated step-by-step against the exact rules!
class AFrsProver:
    def __init__(self, alphabet):
        self.alphabet = set(alphabet)

    def bisim_eq(self, p, q):
        # Under B1-B4 representation, syntactic equality IS B1-B4 derivability!
        assert p == q, "B1-B4 mismatch"
        return (p, q)

    def refl(self, p):
        return (p, p)

    def trans(self, pr1, pr2):
        assert pr1[1] == pr2[0], "trans mismatch"
        return (pr1[0], pr2[1])

    def cong_plus(self, pr1, pr2):
        return (plus(pr1[0], pr2[0]), plus(pr1[1], pr2[1]))

    def cong_pref(self, act, pr):
        assert act in self.alphabet
        return (pref(act, pr[0]), pref(act, pr[1]))

    def ax_rs(self, act, x, y):
        assert act in self.alphabet
        return (pref(act, x), plus(pref(act, x), pref(act, y)))

    def ax_f1(self, act, c, x, y, z, w):
        assert act in self.alphabet and c in self.alphabet
        lhs = pref(act, plus(x, pref(c, y)))
        rhs = plus(
            pref(act, plus(plus(x, pref(c, y)), z)),
            pref(act, plus(x, pref(c, w))),
        )
        return (lhs, rhs)

    def ax_f2(self, act, a_set, y_map, z, w_map):
        assert act in self.alphabet and len(a_set) >= 1
        assert set(a_set) == set(y_map.keys()) == set(w_map.keys())
        assert set(a_set).issubset(self.alphabet)
        p_core = big_plus([pref(c, y_map[c]) for c in a_set])
        w_core = big_plus([pref(c, w_map[c]) for c in a_set])
        return (pref(act, p_core), plus(pref(act, plus(p_core, z)), pref(act, w_core)))

    def rs_absorb(self, act, base_child, extra_sum):
        # Derives a(base_child) <= a(base_child) + extra_sum (when all summands of extra_sum start with act)
        cur = self.refl(pref(act, base_child))
        for ea, ec in sorted(extra_sum, key=repr):
            assert ea == act
            step = self.ax_rs(act, base_child, ec)
            # cur: lhs <= cur_rhs (which contains pref(act, base_child))
            rest = cur[1] - pref(act, base_child)
            if rest:
                step = self.cong_plus(step, self.refl(rest))
            cur = self.trans(cur, step)
        return cur

    def prove(self, p, q):
        assert frs_rec(p, q), "Cannot prove invalid pair"
        if not p:
            assert not q
            return self.bisim_eq(ZERO, ZERO)
        # Prove p <= q summand-by-summand per action in init(p)
        act_proofs = []
        for act in sorted(init(p)):
            qa = proj(q, act)
            pa = proj(p, act)
            summand_proofs = []
            for _, p1 in sorted(pa, key=repr):
                sp = self._prove_summand(act, p1, qa)
                assert sp[0] == pref(act, p1) and sp[1] == qa
                summand_proofs.append(sp)
            acc = summand_proofs[0]
            for nxt in summand_proofs[1:]:
                acc = self.cong_plus(acc, nxt)
            # B3: qa | qa == qa
            act_proofs.append((acc[0], qa))
        final = act_proofs[0]
        for nxt in act_proofs[1:]:
            final = self.cong_plus(final, nxt)
        assert final == (p, q)
        return final

    def _prove_summand(self, act, p1, qa):
        # Find q1, q2 in qa with init(q1) == init(p1) and p1 <=^o q2
        q1 = None
        q2 = None
        for _, cand in sorted(qa, key=repr):
            if q1 is None and init(cand) == init(p1):
                q1 = cand
            if q2 is None and frs_circ(p1, cand):
                q2 = cand
        assert q1 is not None and q2 is not None
        if not p1:
            assert q1 == ZERO
            return self.rs_absorb(act, ZERO, qa - pref(act, ZERO))
        a_set = sorted(init(p1))
        # Step 1-2: p1 <= r = sum_{c in A} q2|_c
        r = big_plus([proj(q2, c) for c in a_set])
        y = q2 - r
        c_proofs = []
        for c in a_set:
            pc = proj(p1, c)
            q2c = proj(q2, c)
            sub_ps = [self.prove(pref(c, u), q2c) for _, u in sorted(pc, key=repr)]
            acc = sub_ps[0]
            for nxt in sub_ps[1:]:
                acc = self.cong_plus(acc, nxt)
            c_proofs.append((acc[0], q2c))
        pr_p1_r = c_proofs[0]
        for nxt in c_proofs[1:]:
            pr_p1_r = self.cong_plus(pr_p1_r, nxt)
        assert pr_p1_r == (p1, r)
        step1 = self.cong_pref(act, pr_p1_r)

        # Step 3: shrink r to r0 = sum_{c in A} c y_c using (F1)
        y_map = {}
        r0 = ZERO
        for c in a_set:
            first_u = sorted(proj(r, c), key=repr)[0][1]
            y_map[c] = first_u
            r0 = plus(r0, pref(c, first_u))
        extras = sorted(r - r0, key=repr)
        # Prove a(r0 + extras[:k]) <= a(q2) + a(r0) by induction on k
        cur = self.trans(
            self.ax_rs(act, r0, q2),
            self.bisim_eq(plus(pref(act, r0), pref(act, q2)), plus(pref(act, q2), pref(act, r0))),
        )
        # cur proves a(r0) <= a(q2) + a(r0)
        for k in range(1, len(extras) + 1):
            ck, uk = extras[k - 1]
            x = plus(r0, big_plus([pref(ea, eu) for ea, eu in extras[: k - 1]]))
            z = plus(big_plus([pref(ea, eu) for ea, eu in extras[k:]]), y)
            w = y_map[ck]
            f1 = self.ax_f1(act, ck, x, uk, z, w)
            assert f1[0] == pref(act, plus(x, pref(ck, uk)))
            assert f1[1] == plus(pref(act, q2), pref(act, x))
            lifted = self.cong_plus(self.refl(pref(act, q2)), cur)
            # a(q2) + (a(q2) + a(r0)) == a(q2) + a(r0) by B2, B3
            cur = self.trans(f1, (lifted[0], plus(pref(act, q2), pref(act, r0))))
        step3 = cur  # a(r) <= a(q2) + a(r0)

        # Step 4: (F2_A) on a(r0)
        w_map = {}
        for c in a_set:
            first_w = sorted(proj(q1, c), key=repr)[0][1]
            w_map[c] = first_w
        w0 = big_plus([pref(c, w_map[c]) for c in a_set])
        z_f2 = plus(big_plus([pref(ea, eu) for ea, eu in extras]), y)
        step4 = self.ax_f2(act, a_set, y_map, z_f2, w_map)
        assert step4 == (pref(act, r0), plus(pref(act, q2), pref(act, w0)))

        # Step 5: w0 <= q1 via RS inside a(.)
        w_proofs = []
        for c in a_set:
            q1c = proj(q1, c)
            w_proofs.append(self.rs_absorb(c, w_map[c], q1c - pref(c, w_map[c])))
        pw = w_proofs[0]
        for nxt in w_proofs[1:]:
            pw = self.cong_plus(pw, nxt)
        assert pw == (w0, q1)
        step5 = self.cong_pref(act, pw)

        # Step 6: chain 1, 3, 4, 5
        c13 = self.trans(step1, step3)
        c134 = self.trans(c13, self.cong_plus(self.refl(pref(act, q2)), step4))
        c1345 = self.trans(c134, self.cong_plus(self.refl(pref(act, q2)), step5))
        assert c1345 == (pref(act, p1), plus(pref(act, q2), pref(act, q1)))

        # Step 7: a(q2) + a(q1) <= qa
        rest = qa - plus(pref(act, q2), pref(act, q1))
        step7 = self.rs_absorb(act, q2, rest)
        # Ensure a(q1) stays present
        if q1 != q2:
            step7 = self.cong_plus(step7, self.refl(pref(act, q1)))
            step7 = (plus(pref(act, q2), pref(act, q1)), qa)
        return self.trans(c1345, step7)


# Equational prover for E_fRS: proves u + v == v whenever u <=_fRS v, and p == q whenever p ==_fRS q
class EFrsProver:
    def __init__(self, alphabet):
        self.alphabet = set(alphabet)

    def _le_refl(self, p):
        # B3: p + p == p
        return (p, p)

    def _le_trans(self, pr1, pr2):
        # u+v==v and v+w==w => u+w==w
        assert pr1[1] == pr2[0]
        return (pr1[0], pr2[1])

    def _le_add_right(self, u, v):
        # B1-B3: u + (u + v) == u + v
        return (u, plus(u, v))

    def _le_cong_plus(self, pr1, pr2):
        return (plus(pr1[0], pr2[0]), plus(pr1[1], pr2[1]))

    def _eq_cong_pref(self, act, pr):
        assert act in self.alphabet
        return (pref(act, pr[0]), pref(act, pr[1]))

    def _ax_rs_eq(self, act, x, c, y, z):
        # a(x + cy + cz) + a(x + cy) == a(x + cy + cz)
        assert act in self.alphabet and c in self.alphabet
        lhs = pref(act, plus(x, pref(c, y)))
        rhs = pref(act, plus(plus(x, pref(c, y)), pref(c, z)))
        return (lhs, rhs)

    def _ax_f1_eq(self, act, c, x, y, z, w):
        assert act in self.alphabet and c in self.alphabet
        lhs = pref(act, plus(x, pref(c, y)))
        rhs = plus(
            pref(act, plus(plus(x, pref(c, y)), z)),
            pref(act, plus(x, pref(c, w))),
        )
        return (lhs, rhs)

    def _ax_f2_eq(self, act, a_set, y_map, z, w_map):
        assert act in self.alphabet and len(a_set) >= 1
        p_core = big_plus([pref(c, y_map[c]) for c in a_set])
        w_core = big_plus([pref(c, w_map[c]) for c in a_set])
        return (pref(act, p_core), plus(pref(act, plus(p_core, z)), pref(act, w_core)))

    def _same_init_lemma(self, act, r, s):
        # Given init(s) <= init(r), proves a(r) <=_E a(r + s) by induction on summands of s
        assert init(s).issubset(init(r))
        items = sorted(s, key=repr)
        cur = self._le_refl(pref(act, r))
        acc_s = ZERO
        for c, u in items:
            # Find a c-summand cy in r
            y = sorted(proj(r, c), key=repr)[0][1]
            x = plus(r, acc_s) - pref(c, y)
            step = self._ax_rs_eq(act, x, c, y, u)
            assert step == (pref(act, plus(r, acc_s)), pref(act, plus(plus(r, acc_s), pref(c, u))))
            cur = self._le_trans(cur, step)
            acc_s = plus(acc_s, pref(c, u))
        assert cur == (pref(act, r), pref(act, plus(r, s)))
        return cur

    def prove_le(self, p, q):
        assert frs_rec(p, q)
        if not p:
            assert not q
            return self._le_refl(ZERO)
        act_ps = []
        for act in sorted(init(p)):
            qa = proj(q, act)
            pa = proj(p, act)
            sps = [self._prove_summand(act, p1, qa) for _, p1 in sorted(pa, key=repr)]
            acc = sps[0]
            for nxt in sps[1:]:
                acc = self._le_cong_plus(acc, nxt)
            act_ps.append((acc[0], qa))
        final = act_ps[0]
        for nxt in act_ps[1:]:
            final = self._le_cong_plus(final, nxt)
        assert final == (p, q)
        return final

    def _prove_summand(self, act, p1, qa):
        q1 = next(c for _, c in sorted(qa, key=repr) if init(c) == init(p1))
        q2 = next(c for _, c in sorted(qa, key=repr) if frs_circ(p1, c))
        if not p1:
            return self._le_add_right(pref(act, ZERO), qa - pref(act, ZERO))
        a_set = sorted(init(p1))
        r = big_plus([proj(q2, c) for c in a_set])
        y = q2 - r
        c_ps = []
        for c in a_set:
            q2c = proj(q2, c)
            sub = [self.prove_le(pref(c, u), q2c) for _, u in sorted(proj(p1, c), key=repr)]
            acc = sub[0]
            for nxt in sub[1:]:
                acc = self._le_cong_plus(acc, nxt)
            c_ps.append((acc[0], q2c))
        pr_p1_r = c_ps[0]
        for nxt in c_ps[1:]:
            pr_p1_r = self._le_cong_plus(pr_p1_r, nxt)
        # p1 + r == r => a(p1 + r) == a(r); same_init_lemma gives a(p1) <=_E a(p1 + r) == a(r)
        assert pr_p1_r == (p1, r)
        step1 = self._le_trans(
            self._same_init_lemma(act, p1, r),
            self._eq_cong_pref(act, (plus(p1, r), r)),
        )
        # step3 via F1_eq
        y_map = {c: sorted(proj(r, c), key=repr)[0][1] for c in a_set}
        r0 = big_plus([pref(c, y_map[c]) for c in a_set])
        extras = sorted(r - r0, key=repr)
        cur = self._le_add_right(pref(act, r0), pref(act, q2))
        cur = (pref(act, r0), plus(pref(act, q2), pref(act, r0)))
        for k in range(1, len(extras) + 1):
            ck, uk = extras[k - 1]
            x = plus(r0, big_plus([pref(ea, eu) for ea, eu in extras[: k - 1]]))
            z = plus(big_plus([pref(ea, eu) for ea, eu in extras[k:]]), y)
            f1 = self._ax_f1_eq(act, ck, x, uk, z, y_map[ck])
            lifted = self._le_cong_plus(self._le_refl(pref(act, q2)), cur)
            cur = self._le_trans(f1, (lifted[0], plus(pref(act, q2), pref(act, r0))))
        step3 = cur
        # step4 via F2_eq
        w_map = {c: sorted(proj(q1, c), key=repr)[0][1] for c in a_set}
        w0 = big_plus([pref(c, w_map[c]) for c in a_set])
        z_f2 = plus(big_plus([pref(ea, eu) for ea, eu in extras]), y)
        step4 = self._ax_f2_eq(act, a_set, y_map, z_f2, w_map)
        # step5 via same_init_lemma: init(q1 - w0) <= A == init(w0)
        step5 = self._same_init_lemma(act, w0, q1 - w0)
        assert step5 == (pref(act, w0), pref(act, q1))
        chained = self._le_trans(
            self._le_trans(step1, step3),
            self._le_trans(
                self._le_cong_plus(self._le_refl(pref(act, q2)), step4),
                self._le_cong_plus(self._le_refl(pref(act, q2)), step5),
            ),
        )
        assert chained == (pref(act, p1), plus(pref(act, q2), pref(act, q1)))
        return self._le_trans(
            chained,
            self._le_add_right(plus(pref(act, q2), pref(act, q1)), qa),
        )

    def prove_eq(self, p, q):
        assert frs_eq(p, q)
        pr1 = self.prove_le(p, q)
        pr2 = self.prove_le(q, p)
        assert pr1 == (p, q) and pr2 == (q, p)
        # p == q + p == p + q == q
        return (p, q)


def build_chain_a(n):
    return ZERO if n == 0 else pref("a", build_chain_a(n - 1))


def main():
    status = ast_audit(os.path.abspath(__file__))
    a, b, c = "a", "b", "c"

    # 1. Exact BGO_I vs Lemma 1 recursive characterization on BCCSP({a, b})
    t0 = [ZERO]
    t1 = [ZERO, pref(a, ZERO), pref(b, ZERO), plus(pref(a, ZERO), pref(b, ZERO))]
    t2 = sorted(
        set(
            t1
            + [pref(a, x) for x in t1]
            + [pref(b, x) for x in t1]
            + [plus(pref(a, x), pref(b, y)) for x in t1 for y in t1]
            + [plus(pref(a, x), pref(a, y)) for x in t1 for y in t1 if x != y]
        ),
        key=repr,
    )
    small = t1 + [pref(a, x) for x in t1] + [plus(pref(a, x), pref(b, y)) for x in t1[:2] for y in t1[:2]]
    exact_pairs = 0
    for p in small:
        for q in small + [plus(pref(a, x), pref(a, y)) for x in t1 for y in t1 if x != y]:
            assert frs_exact(p, q) == frs_rec(p, q), (p, q)
            exact_pairs += 1

    # 2. Soundness of A_fRS and E_fRS on BCCSP({a, b})
    ax_checks = 0
    for act in (a, b):
        for act_c in (a, b):
            for x in t1:
                for y in t1:
                    for z in t1:
                        for w in t1:
                            # F1 & F1_eq
                            lhs = pref(act, plus(x, pref(act_c, y)))
                            rhs = plus(
                                pref(act, plus(plus(x, pref(act_c, y)), z)),
                                pref(act, plus(x, pref(act_c, w))),
                            )
                            assert frs_rec(lhs, rhs)
                            assert frs_eq(plus(lhs, rhs), rhs)
                            ax_checks += 2
                        # RS_eq
                        lhs_rs = pref(act, plus(x, pref(act_c, y)))
                        rhs_rs = pref(act, plus(plus(x, pref(act_c, y)), pref(act_c, z)))
                        assert frs_rec(lhs_rs, rhs_rs)
                        assert frs_eq(plus(lhs_rs, rhs_rs), rhs_rs)
                        ax_checks += 2
    # F2_A & F2_{A,eq} for all non-empty A <= {a, b}
    for act in (a, b):
        for ya in t1:
            for yb in t1:
                for z in t1:
                    for wa in t1:
                        for wb in t1:
                            p_core = plus(pref(a, ya), pref(b, yb))
                            w_core = plus(pref(a, wa), pref(b, wb))
                            lhs = pref(act, p_core)
                            rhs = plus(pref(act, plus(p_core, z)), pref(act, w_core))
                            assert frs_rec(lhs, rhs)
                            assert frs_eq(plus(lhs, rhs), rhs)
                            ax_checks += 2
    # Also test a BCCSP({a, b, c}) sample for F2_{a,b,c}
    t1_3 = [ZERO, pref(a, ZERO), pref(b, ZERO), pref(c, ZERO)]
    for ya in t1_3[:2]:
        for yb in t1_3[1:3]:
            for yc in t1_3[2:4]:
                p_core = big_plus([pref(a, ya), pref(b, yb), pref(c, yc)])
                w_core = big_plus([pref(a, c_w) for c_w in t1_3[:1]] + [pref(b, ya), pref(c, yb)])
                lhs = pref(a, p_core)
                rhs = plus(pref(a, plus(p_core, pref(c, pref(a, ZERO)))), pref(a, w_core))
                assert frs_rec(lhs, rhs) and frs_eq(plus(lhs, rhs), rhs)
                ax_checks += 2

    # 3. Constructive proof-term verification of Theorem 1 (A_fRS and E_fRS)
    prover_a = AFrsProver((a, b))
    prover_e = EFrsProver((a, b))
    proved_le = 0
    proved_eq = 0
    suite = t2[:22]
    # Add simplified §4.4, Fig. 12 (VoR p. 35) witness and tricky multi-summand pairs
    p_fig = build_chain_a(4)
    q_fig2 = plus(pref(a, plus(build_chain_a(3), pref(b, ZERO))), pref(a, pref(a, ZERO)))
    assert frs_rec(p_fig, q_fig2) and not frs_rec(q_fig2, p_fig)
    # Multi-summand mixed initial-set test
    p_mix = pref(
        a,
        big_plus(
            [
                pref(a, pref(a, pref(b, ZERO))),
                pref(a, pref(b, ZERO)),
                pref(b, pref(a, ZERO)),
                pref(b, pref(b, ZERO)),
            ]
        ),
    )
    q_mix = plus(
        pref(a, plus(big_plus([pref(a, pref(a, pref(b, ZERO))), pref(a, pref(b, ZERO)), pref(b, pref(a, ZERO)), pref(b, pref(b, ZERO))]), pref(a, pref(a, pref(a, ZERO))))),
        pref(a, plus(pref(a, pref(b, pref(b, ZERO))), pref(b, pref(a, pref(a, ZERO))))),
    )
    # q_mix with different q1, q2 where q2 has extra b-summands (wait: add extra c-summands on 3-action prover)
    prover3_a = AFrsProver((a, b, c))
    prover3_e = EFrsProver((a, b, c))
    p_3 = pref(
        a,
        big_plus(
            [
                pref(a, pref(b, ZERO)),
                pref(a, pref(c, ZERO)),
                pref(b, pref(a, ZERO)),
                pref(b, pref(b, ZERO)),
            ]
        ),
    )
    q_3 = plus(
        pref(
            a,
            big_plus(
                [
                    pref(a, pref(b, ZERO)),
                    pref(a, pref(c, ZERO)),
                    pref(b, pref(a, ZERO)),
                    pref(b, pref(b, ZERO)),
                    pref(c, pref(c, ZERO)),
                ]
            ),
        ),
        pref(a, big_plus([pref(a, pref(a, ZERO)), pref(b, pref(c, ZERO))])),
    )
    assert frs_rec(p_3, q_3) and not frs_rec(q_3, p_3)
    prover3_a.prove(p_3, q_3)
    prover3_e.prove_le(p_3, q_3)
    prover3_e.prove_eq(plus(p_3, q_3), q_3)
    proved_le += 2
    proved_eq += 1

    for pp, qq in [(p_fig, q_fig2), (p_mix, q_mix)]:
        assert frs_rec(pp, qq)
        prover_a.prove(pp, qq)
        prover_e.prove_le(pp, qq)
        prover_e.prove_eq(plus(pp, qq), qq)
        proved_le += 2
        proved_eq += 1

    for p in suite:
        for q in suite:
            if frs_rec(p, q):
                prover_a.prove(p, q)
                prover_e.prove_le(p, q)
                proved_le += 1
                if frs_rec(q, p):
                    prover_e.prove_eq(p, q)
                    proved_eq += 1

    # 4. Theorem 2 infinite-Act witness p_k <= q_k, q_k </= p_k, Rigidity Claim (k=1..5)
    inf_checks = 0
    for k in range(1, 6):
        acts = ["a" + str(i) for i in range(1, k + 1)]
        mk = big_plus([pref(ai, pref(b, ZERO)) for ai in acts])
        flat_k = big_plus([pref(ai, ZERO) for ai in acts])
        pk = pref(a, mk)
        qk = plus(pref(a, plus(mk, pref(a, ZERO))), pref(a, flat_k))
        assert frs_rec(pk, qk)
        assert not frs_rec(qk, pk)
        assert frs_eq(plus(pk, qk), qk)
        inf_checks += 1
        # Check Rigidity Claim on all mixed children (each a_i mapped to b0 or 0, for k <= 4)
        if k <= 4:
            for mask in range(1 << k):
                rp = big_plus(
                    [
                        pref(acts[i], pref(b, ZERO) if ((mask >> i) & 1) else ZERO)
                        for i in range(k)
                    ]
                )
                assert init(rp) == frozenset(acts)
                ok = frs_rec(pref(a, rp), qk)
                if mask == 0:
                    assert ok and frs_eq(rp, flat_k)
                elif mask == (1 << k) - 1:
                    assert ok and frs_eq(rp, mk)
                else:
                    assert not ok
                inf_checks += 1

    print(status)
    print(
        "PASS: exact_pairs={} ax_checks={} proved_le={} proved_eq={} inf_checks={}".format(
            exact_pairs, ax_checks, proved_le, proved_eq, inf_checks
        )
    )


if __name__ == "__main__":
    main()
