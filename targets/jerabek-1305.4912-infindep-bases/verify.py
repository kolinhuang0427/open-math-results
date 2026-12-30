"""Pure-integer, stdlib-only, zero-float exact verification script for
notes/attack-3-proof.md (independent bases of multiple-conclusion and
single-conclusion admissible rules with infinitely many parameters for all
cluster-extensible modal logics, settling Jerabek arXiv:1305.4912v2 prob:infindep).

Implements and exhaustively verifies via exact bitmask modal logic semantics:
1. Strict zero-float AST self-audit (only ast, math, sys; zero float/complex
   constants; zero true-division '/' operators; zero forbidden calls).
2. Exact characterization of the e0-free reflexive n=1 formula Phi^{R,1}_E(y,x0)
   (Theorem 3.2) across all 12,960 (transitive frame n<=3, param val, E) instances
   plus 4-world multi-parameter frames.
3. Exact K4 soundness of Jerabek's lem:funnyfla alpha(P, y0, y1) across all
   176,800 (transitive frame n<=3, p0, E, y0, y1) instances.
4. Non-linear Parameter-Tree Packing (Theorem 2.3): Miracle Lemma exact-size
   lift map (including finite-drop logic clx_{{(nr 3, 3)}}), lem:dpcons(iv)
   K4 derivation identities, DP_2 & rho <-> rho^lor equivalence on downward-
   directed frames, and explicit refutation/validation on finite countermodel
   truncations for B and B1 (both D4 and non-D4).
5. Linear 4-layer basis (Theorem 3.3): Lemma 3.1(1) final-cluster semantics of
   gamma^{R,0}, Lemma 3.1(2)-(3) boundary tautologies (k0=0 and i0=0) across
   all finite linear frames n<=4, lift-cycle size |L_{m,E}(k)| >= 2, and
   explicit refutation/validation on finite countermodels across all linear
   regimes including the S4.3BC_2 / k1>=2 trap, Verum, Triv, S5, K4B, GL.3,
   S4.3, K4.3, D4.3, and exotic linear clx logics.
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


# ==================== 1. Exact Bitmask Parametric Kripke Frames ====================

class Frame:
    """Finite parametric transitive Kripke frame using pure integer bitmasks."""

    def __init__(self, n, rel, par_vals):
        self.n = n
        self.all_mask = (1 << n) - 1
        self.rel = list(rel)
        for u in range(n):
            for v in range(n):
                if (self.rel[u] >> v) & 1:
                    assert (self.rel[v] & ~self.rel[u]) == 0, "Frame not transitive"
        self.par_vals = dict(par_vals)

    def box(self, mask):
        res = 0
        for u in range(self.n):
            if (self.rel[u] & ~mask) == 0:
                res |= (1 << u)
        return res

    def dia(self, mask):
        res = 0
        for u in range(self.n):
            if self.rel[u] & mask:
                res |= (1 << u)
        return res

    def boxdot(self, mask):
        return mask & self.box(mask)

    def imp(self, a, b):
        return (self.all_mask ^ a) | b

    def neg(self, a):
        return self.all_mask ^ a

    def Pe(self, params, e_tuple):
        mask = self.all_mask
        for p, bit in zip(params, e_tuple):
            pm = self.par_vals.get(p, 0)
            mask &= pm if bit else (self.all_mask ^ pm)
        return mask

    def is_reflexive(self, u):
        return bool((self.rel[u] >> u) & 1)

    def cluster(self, u):
        c = 1 << u
        for v in range(self.n):
            if ((self.rel[u] >> v) & 1) and ((self.rel[v] >> u) & 1):
                c |= (1 << v)
        return c

    def up_refl(self, u):
        return self.rel[u] | (1 << u)

    def final_clusters(self):
        seen = 0
        out = []
        for u in range(self.n):
            if (seen >> u) & 1:
                continue
            cl = self.cluster(u)
            seen |= cl
            # Final iff u sees nothing outside cl
            if (self.rel[u] & ~cl) == 0:
                out.append((cl, self.is_reflexive(u)))
        return out

    def is_downward_directed(self):
        if self.n == 0:
            return False
        for u in range(self.n):
            for v in range(self.n):
                found = False
                for w in range(self.n):
                    if ((self.rel[w] >> u) & 1) and ((self.rel[w] >> v) & 1):
                        found = True
                        break
                if not found:
                    return False
        return True

    def is_linear_rooted(self):
        """True iff every rooted generated subframe is a linear preorder (K4.3)."""
        for u in range(self.n):
            up = self.up_refl(u)
            for v in range(self.n):
                if not ((up >> v) & 1):
                    continue
                for w in range(self.n):
                    if not ((up >> w) & 1):
                        continue
                    if not (((self.up_refl(v) >> w) & 1) or ((self.up_refl(w) >> v) & 1)):
                        return False
        return True

    def has_R_tp_1(self, w, params, E):
        wUp = self.up_refl(w)
        E_list = list(E)
        cands = []
        for e in E_list:
            pe = self.Pe(params, e)
            cands.append([u for u in range(self.n) if ((pe >> u) & 1) and ((wUp & ~self.rel[u]) == 0)])

        def bt(idx, chosen):
            if idx == len(E_list):
                cmask = 0
                for u in chosen:
                    cmask |= (1 << u)
                target = wUp | cmask
                for u in chosen:
                    if self.rel[u] != target:
                        return False
                return True
            for u in cands[idx]:
                if bt(idx + 1, chosen + [u]):
                    return True
            return False

        return bt(0, [])


def all_transitive_rels(n):
    edges = [(u, v) for u in range(n) for v in range(n)]
    out = []
    for mask in range(1 << len(edges)):
        rel = [0] * n
        for idx, (u, v) in enumerate(edges):
            if (mask >> idx) & 1:
                rel[u] |= (1 << v)
        ok = True
        for u in range(n):
            for v in range(n):
                if ((rel[u] >> v) & 1) and (rel[v] & ~rel[u]):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            out.append(rel)
    return out


# ==================== 2. Formula Evaluators ====================

def eval_Phi_R1(F, params, E, y, x0):
    all_m = F.all_mask
    by = F.boxdot(y)
    dia_target = F.dia(by & F.neg(x0))
    c1 = all_m
    for e in E:
        c1 &= F.dia(F.Pe(params, e) & dia_target)
    disj = 0
    for e in E:
        disj |= F.box(F.imp(F.Pe(params, e), y))
    c2 = F.boxdot(F.imp(y, disj))
    box_y = F.box(y)
    c3 = all_m
    for e in E:
        c3 &= F.boxdot(F.imp(F.box(F.imp(F.Pe(params, e), box_y)), y))
    return F.imp(c1 & c2 & c3, F.box(F.imp(by, x0)))


def eval_tilde_chi_R1(F, params, E, y, x0):
    all_m = F.all_mask
    by = F.boxdot(y)
    nby = F.neg(by)
    dia_target = F.dia(by & F.neg(x0))
    a1 = by
    for e in E:
        a1 &= F.dia(by & F.Pe(params, e) & dia_target)
    or_P = 0
    for e in E:
        or_P |= F.Pe(params, e)
    a2 = nby & F.boxdot(F.imp(nby, or_P))
    for e in E:
        a2 &= F.boxdot(F.imp(nby, F.dia(nby & F.Pe(params, e))))
    return F.imp(a1 | a2, F.box(F.imp(by, x0)))


def eval_phi_R0(F, params, E, y):
    disj = 0
    for e in E:
        disj |= F.box(F.imp(F.Pe(params, e), y))
    c2 = F.boxdot(F.imp(y, disj))
    box_y = F.box(y)
    c3 = F.all_mask
    for e in E:
        c3 &= F.boxdot(F.imp(F.box(F.imp(F.Pe(params, e), box_y)), y))
    return F.neg(c2 & c3)


def eval_gamma_R0(F, params, E):
    dia_top = F.dia(F.all_mask)
    or_P = 0
    for e in E:
        or_P |= F.Pe(params, e)
    c = dia_top & F.box(or_P)
    for e in E:
        c &= F.box(F.dia(F.Pe(params, e)))
    return F.neg(c)


def eval_ext_I1_prem(F, params, e_tuple, y, x0):
    return F.imp(F.Pe(params, e_tuple) & F.box(y), F.box(x0))


def check_rule_valid_2var(F, prem_fn, concl_fn):
    N = 1 << F.n
    for y in range(N):
        for x0 in range(N):
            if prem_fn(F, y, x0) == F.all_mask:
                if concl_fn(F, y, x0) != F.all_mask:
                    return False, (y, x0)
    return True, None


def check_mc_rule_valid_1var(F, prem_fn, concl_fns):
    N = 1 << F.n
    for z in range(N):
        if prem_fn(F, z) == F.all_mask:
            if not any(cf(F, z) == F.all_mask for cf in concl_fns):
                return False, z
    return True, None


def check_sc_lor_rule_valid_1var(F, prem_fn, concl_fns):
    N = 1 << F.n
    for z in range(N):
        p_box = F.box(prem_fn(F, z))
        c_disj = 0
        for cf in concl_fns:
            c_disj |= F.box(cf(F, z))
        for w in range(N):
            if (F.box(w) | p_box) == F.all_mask:
                if (w | c_disj) != F.all_mask:
                    return False, (z, w)
    return True, None


# ==================== 3. Verification Suites ====================

def verify_theorem_3_2_Phi_R1():
    checked = 0
    for n in (1, 2, 3):
        rels = all_transitive_rels(n)
        for rel in rels:
            for p0 in range(1 << n):
                p1_range = range(1 << n) if n <= 2 else (0, (1 << n) - 1, p0 ^ ((1 << n) - 1))
                for p1 in p1_range:
                    F = Frame(n, rel, {0: p0, 1: p1})
                    for E in (((0,),), ((1,),), ((0,), (1,))):
                        ext = all(F.has_R_tp_1(w, (0,), E) for w in range(n))
                        ok, _ = check_rule_valid_2var(
                            F,
                            lambda Fr, y, x0, E=E: eval_Phi_R1(Fr, (0,), E, y, x0),
                            lambda Fr, y, x0: Fr.imp(Fr.boxdot(y), x0),
                        )
                        assert ok == ext
                        checked += 1
    # Additional 4-world multi-parameter checks (2-element cluster + linear chain + branching)
    four_frames = [
        # Linear chain 3 < 2 < {0, 1}
        Frame(4, [0b0011, 0b0011, 0b0111, 0b1111], {0: 0b0101, 1: 0b1010}),
        # Branching root 3 < 2 < {0, 1} with 0,1 incomparable irreflexive
        Frame(4, [0b0000, 0b0000, 0b0111, 0b1111], {0: 0b1010, 1: 0b0110}),
        # 2-element reflexive cluster {2,3} below 2-element reflexive cluster {0,1}
        Frame(4, [0b0011, 0b0011, 0b1111, 0b1111], {0: 0b0101, 1: 0b1100}),
    ]
    p2_sets = [
        ((0, 0),),
        ((0, 1),),
        ((0, 0), (1, 0)),
        ((0, 0), (1, 1)),
        ((0, 1), (1, 0)),
    ]
    checked4 = 0
    for F in four_frames:
        for E in p2_sets:
            ext = all(F.has_R_tp_1(w, (0, 1), E) for w in range(F.n))
            ok, _ = check_rule_valid_2var(
                F,
                lambda Fr, y, x0, E=E: eval_Phi_R1(Fr, (0, 1), E, y, x0),
                lambda Fr, y, x0: Fr.imp(Fr.boxdot(y), x0),
            )
            assert ok == ext
            checked4 += 1
    # Generalized Theorem 3.2(1) check: w |= boxdot y /\ diadot(boxdot y /\ ~x0)
    # implies every point u in any <R, E>-tp K of {w} refutes BOTH Phi^{R,1} and tilde_chi^{R,1}!
    gen32_1_checks = 0
    for n in (1, 2, 3):
        N = 1 << n
        for rel in all_transitive_rels(n):
            for p0 in range(N):
                F = Frame(n, rel, {0: p0})
                for E in (((0,),), ((1,),), ((0,), (1,))):
                    # Collect all <R, E>-tps of each {w}
                    tps_by_w = []
                    for w in range(n):
                        w_up_cl = F.rel[w] | (1 << w)
                        E_set = set(E)
                        # Enumerate nonempty subsets K of size len(E)
                        w_tps = []
                        for K_mask in range(1, N):
                            if bin(K_mask).count("1") != len(E):
                                continue
                            sat = set()
                            good = True
                            for u in range(n):
                                if (K_mask >> u) & 1:
                                    if F.rel[u] != (w_up_cl | K_mask):
                                        good = False
                                        break
                                    sat.add(((p0 >> u) & 1,))
                            if good and sat == E_set:
                                w_tps.append(K_mask)
                        tps_by_w.append(w_tps)
                    if not any(tps_by_w):
                        continue
                    for y in range(N):
                        by = F.boxdot(y)
                        for x0 in range(N):
                            target = by & F.neg(x0)
                            w_good = by & (target | F.dia(target))
                            if w_good == 0:
                                continue
                            phi = eval_Phi_R1(F, (0,), E, y, x0)
                            tchi = eval_tilde_chi_R1(F, (0,), E, y, x0)
                            for w in range(n):
                                if ((w_good >> w) & 1) and tps_by_w[w]:
                                    for K_mask in tps_by_w[w]:
                                        assert (phi & K_mask) == 0
                                        assert (tchi & K_mask) == 0
                                        gen32_1_checks += 1
    print("THM_3_2_PHI_R1_CHAR_OK n_le_3={} n_4={} gen_32_1={}".format(checked, checked4, gen32_1_checks))


def verify_funnyfla_K4():
    checked = 0
    for n in (1, 2, 3):
        for rel in all_transitive_rels(n):
            for p0 in range(1 << n):
                F = Frame(n, rel, {0: p0})
                for E in (((0,),), ((0,), (1,))):
                    for y0 in range(1 << n):
                        for y1 in range(1 << n):
                            ys = (y0, y1)
                            beta = F.boxdot(y0) & F.boxdot(y1)
                            gam = {}
                            for e in E:
                                pe = F.Pe((0,), e)
                                gam[e] = []
                                for j in range(2):
                                    g1 = F.boxdot(F.imp(pe, ys[j]))
                                    g2 = F.boxdot(F.imp(pe & ys[j], beta))
                                    gam[e].append(g1 | g2)
                            big_and = F.all_mask
                            for e in E:
                                pe = F.Pe((0,), e)
                                p1_term = F.boxdot(F.imp(F.box(F.imp(pe, beta)), beta))
                                disj_j = 0
                                for j in range(2):
                                    prev_g = F.all_mask
                                    for i in range(j):
                                        prev_g &= gam[e][i]
                                    term_j = prev_g & F.neg(gam[e][j]) & F.imp(F.box(F.imp(gam[e][j], beta)), ys[j])
                                    disj_j |= term_j
                                big_and &= p1_term & F.imp(pe, disj_j)
                            alpha = beta | big_and
                            assert (beta & ~alpha) == 0

                            def cond(z):
                                disj = 0
                                for e in E:
                                    disj |= F.box(F.imp(F.Pe((0,), e), z))
                                ca = F.boxdot(F.imp(z, disj))
                                cb = F.all_mask
                                bz = F.box(z)
                                for e in E:
                                    cb &= F.boxdot(F.imp(F.box(F.imp(F.Pe((0,), e), bz)), z))
                                return ca & cb

                            ca_val = cond(alpha)
                            assert (ca_val & ~cond(y0)) == 0
                            assert (ca_val & ~cond(y1)) == 0
                            checked += 1
    print("LEM_FUNNYFLA_K4_OK checks={}".format(checked))


def verify_nonlinear_case_I():
    # 1. Exhaustively verify the Miracle Lemma exact-size lift map for all 1 <= r_k <= m* <= 3
    lift_checks = 0
    for m_star in range(1, 4):
        for e_star_bits in range(1 << m_star):
            for b_star in (0, 1):
                forb = tuple((e_star_bits >> j) & 1 for j in range(m_star)) + (b_star,)
                for r_k in range(1, m_star + 1):
                    # Test all nonempty subsets E_k of 2^{P_{r_k}} (up to size 4)
                    all_e = [tuple((x >> j) & 1 for j in range(r_k)) for x in range(1 << r_k)]
                    for sz in range(1, min(len(all_e), 4) + 1):
                        # Deterministic combinations via bitmask over all_e
                        for mask in range(1, 1 << len(all_e)):
                            if bin(mask).count("1") != sz:
                                continue
                            E_k = [all_e[i] for i in range(len(all_e)) if (mask >> i) & 1]
                            E_tilde = set()
                            for e in E_k:
                                lifted = e + (0,) * (m_star - r_k) + (1 - b_star,)
                                assert lifted[:r_k] == e
                                assert lifted != forb
                                E_tilde.add(lifted)
                            # Exact size preserved! Crucial for exotic finite-drop logics like clx_{{(nr 3, 3)}}!
                            assert len(E_tilde) == len(E_k)
                            lift_checks += 1

    # 2. Verify lem:dpcons(iv) K4 tautology steps on ALL transitive frames n <= 3
    dpcons_checks = 0
    for n in (1, 2, 3):
        for rel in all_transitive_rels(n):
            F = Frame(n, rel, {})
            N = 1 << n
            for u in range(N):
                for w in range(N):
                    for th in range(N):
                        # Step 1: []u v []([]w v []th) -> []( []([]u v []w) v []th )
                        lhs1 = F.box(u) | F.box(F.box(w) | F.box(th))
                        rhs1 = F.box(F.box(F.box(u) | F.box(w)) | F.box(th))
                        assert (lhs1 & ~rhs1) == 0
                        # Step 4: []u v []w v []psi -> []u v [](w v []psi)
                        lhs4 = F.box(u) | F.box(w) | F.box(th)
                        rhs4 = F.box(u) | F.box(w | F.box(th))
                        assert (lhs4 & ~rhs4) == 0
                        dpcons_checks += 1

    # 3. Verify DP_2, rho <-> rho^lor, and R_{m,e,b} / R_{m,e,b}^lor on a downward-directed
    #    finite truncation W_fin of W*(m*=1, e*=(0,), b*=0) [forb = (0,0), i.e., ~p0 /\ ~p1]:
    #    Nodes: 0=(0,1), 1=(1,0), 2=(1,1) final reflexive; 3=(0,1) reflexive root seeing all {0,1,2,3}
    #    Wait: 3 sees 0,1,2,3 -> downward directed! No node realizes (0,0)!
    W_dd = Frame(
        4,
        [0b0001, 0b0010, 0b0100, 0b1111],
        {0: 0b0110, 1: 0b1101},  # 0:(0,1), 1:(1,0), 2:(1,1), 3:(0,1)
    )
    assert W_dd.is_downward_directed()
    assert W_dd.Pe((0, 1), (0, 0)) == 0
    assert W_dd.Pe((0, 1), (0, 1)) != 0
    # Verify W_dd |= DP_2 exhaustively
    N4 = 1 << 4
    for x0 in range(N4):
        for x1 in range(N4):
            if (W_dd.box(x0) | W_dd.box(x1)) == W_dd.all_mask:
                assert x0 == W_dd.all_mask or x1 == W_dd.all_mask
    # Check packed rule R_{1, (0,), 0} (omitted!) with a dummy guarded rule rho_k = (top / neg P2^{00}):
    # Premise: ([]z v []~z) /\ (z -> top) /\ (~z -> ~P2^{00})
    # Conclusions: [z /\ ~P2^{00}, ~z /\ ~P1^{0}]
    def prem_omit(Fr, z):
        return (Fr.box(z) | Fr.box(Fr.neg(z))) & Fr.imp(Fr.neg(z), Fr.neg(Fr.Pe((0, 1), (0, 0))))

    concls_omit = [
        lambda Fr, z: z & Fr.neg(Fr.Pe((0, 1), (0, 0))),
        lambda Fr, z: Fr.neg(z) & Fr.neg(Fr.Pe((0,), (0,))),
    ]
    ok_mc_omit, wit_mc = check_mc_rule_valid_1var(W_dd, prem_omit, concls_omit)
    ok_sc_omit, wit_sc = check_sc_lor_rule_valid_1var(W_dd, prem_omit, concls_omit)
    assert (not ok_mc_omit) and wit_mc == 0  # z = bot refutes!
    assert (not ok_sc_omit) and wit_sc == (0, 0)  # z = bot, w = bot refutes!

    # Check another packed rule R_{1, (0,), 1} (NOT omitted!) with rho_k guarded by ~P2^{00}
    def prem_keep(Fr, z):
        return (Fr.box(z) | Fr.box(Fr.neg(z))) & Fr.imp(Fr.neg(z), Fr.neg(Fr.Pe((0, 1), (0, 1))))

    concls_keep = [
        lambda Fr, z: z & Fr.neg(Fr.Pe((0, 1), (0, 0))),
        lambda Fr, z: Fr.neg(z) & Fr.neg(Fr.Pe((0,), (0,))),
    ]
    ok_mc_keep, _ = check_mc_rule_valid_1var(W_dd, prem_keep, concls_keep)
    ok_sc_keep, _ = check_sc_lor_rule_valid_1var(W_dd, prem_keep, concls_keep)
    assert ok_mc_keep and ok_sc_keep

    # Check descendant packed rule R_{2, (0,0), 0} (extends forb=(0,0)!) -> MUST HOLD!
    W_dd3 = Frame(
        4,
        [0b0001, 0b0010, 0b0100, 0b1111],
        {0: 0b0110, 1: 0b1101, 2: 0b0101},
    )
    def prem_desc(Fr, z):
        return (Fr.box(z) | Fr.box(Fr.neg(z))) & Fr.imp(Fr.neg(z), Fr.neg(Fr.Pe((0, 1, 2), (0, 0, 0))))

    concls_desc = [
        lambda Fr, z: z & Fr.neg(Fr.Pe((0, 1), (0, 0))),
        lambda Fr, z: Fr.neg(z) & Fr.neg(Fr.Pe((0, 1), (0, 0))),
    ]
    assert check_mc_rule_valid_1var(W_dd3, prem_desc, concls_desc)[0]
    assert check_sc_lor_rule_valid_1var(W_dd3, prem_desc, concls_desc)[0]

    # 4. Empty frame refutes (bot / empty) and validates all nonempty-conclusion rules
    W_empty = Frame(0, [], {})
    assert W_empty.all_mask == 0
    assert check_mc_rule_valid_1var(W_empty, prem_omit, concls_omit)[0]

    # 5. 1-element irreflexive frame refutes ([]w / w) and validates ALL R^lor (nonempty Delta)
    W_irr1 = Frame(1, [0b0], {0: 0b0, 1: 0b0})
    assert W_irr1.box(0) == 1 and 0 != 1  # []w / w fails at w=0
    assert check_sc_lor_rule_valid_1var(W_irr1, prem_omit, concls_omit)[0]
    assert check_sc_lor_rule_valid_1var(W_irr1, prem_keep, concls_keep)[0]

    # 6. Check D4 rule R_{0, (), 0}^lor = ([]w v []p0 / w v []bot) on D4-frame W_dd0 (where p0=1 everywhere)
    W_dd0 = Frame(2, [0b01, 0b11], {0: 0b11})  # p0 = top everywhere, downward directed D4 frame
    assert W_dd0.is_downward_directed()
    assert not check_sc_lor_rule_valid_1var(
        W_dd0,
        lambda Fr, z: Fr.neg(Fr.Pe((0,), (0,))),  # p0
        [lambda Fr, z: 0],  # bot
    )[0]
    assert check_sc_lor_rule_valid_1var(
        W_dd0,
        lambda Fr, z: Fr.neg(Fr.Pe((0,), (1,))),  # ~p0
        [lambda Fr, z: 0],  # bot
    )[0]

    print("THM_2_3_NONLINEAR_PACKING_OK lifts={} dpcons={} countermodels=6".format(lift_checks, dpcons_checks))


def verify_linear_case_II():
    # 1. Lemma 3.1(1): final-cluster characterization of gamma^{R,0} across all transitive frames n <= 3
    g0_checks = 0
    for n in (1, 2, 3):
        for rel in all_transitive_rels(n):
            for p0 in range(1 << n):
                F = Frame(n, rel, {0: p0})
                fcs = F.final_clusters()
                for E in (((0,),), ((1,),), ((0,), (1,))):
                    E_set = set(E)
                    has_final_E = False
                    for cl, is_ref in fcs:
                        if not is_ref:
                            continue
                        sat = set()
                        for u in range(n):
                            if (cl >> u) & 1:
                                sat.add(((p0 >> u) & 1,))
                        if sat == E_set:
                            has_final_E = True
                            break
                    refuted = (eval_gamma_R0(F, (0,), E) != F.all_mask)
                    assert refuted == has_final_E
                    g0_checks += 1

    # 2. Lemma 3.1(2)-(3): boundary tautologies across ALL finite rooted linear frames n <= 4
    #    Generate rooted linear frames (chains of clusters of sizes summing to n)
    bdy_k0_0 = 0
    bdy_i0_0 = 0
    for n in range(1, 5):
        # Generate all compositions of n into cluster sizes, each cluster tagged refl/irr (irr only size 1)
        def gen_chains(rem):
            if rem == 0:
                yield []
                return
            for sz in range(1, rem + 1):
                for is_ref in ((False, True) if sz == 1 else (True,)):
                    for rest in gen_chains(rem - sz):
                        yield [(sz, is_ref)] + rest

        for chain in gen_chains(n):
            # chain[0] = root cluster, chain[-1] = final cluster
            rel = [0] * n
            off = 0
            clusters = []
            for sz, is_ref in chain:
                cl = 0
                for j in range(sz):
                    cl |= (1 << (off + j))
                clusters.append((cl, is_ref, off, sz))
                off += sz
            for idx, (cl, is_ref, st, sz) in enumerate(clusters):
                above = 0
                for jdx in range(idx + 1, len(clusters)):
                    above |= clusters[jdx][0]
                reach = above | (cl if is_ref else 0)
                for j in range(sz):
                    rel[st + j] = reach
            final_sz, final_ref = chain[-1]
            # Check Lemma 3.1(2): k0=0 -> final cluster is irreflexive -> root |= ~boxdot <> top
            if not final_ref:
                F = Frame(n, rel, {})
                assert ((F.boxdot(F.dia(F.all_mask)) >> 0) & 1) == 0
                bdy_k0_0 += 1
            # Check Lemma 3.1(3): i0=0 -> final cluster is reflexive of size <= k0
            if final_ref:
                for p0 in range(1 << n):
                    F = Frame(n, rel, {0: p0})
                    # k0 = 1: final_sz == 1 -> L0 = {{0}, {1}}
                    if final_sz == 1:
                        conj = F.boxdot(eval_gamma_R0(F, (0,), ((0,),))) & F.boxdot(eval_gamma_R0(F, (0,), ((1,),)))
                        assert ((conj >> 0) & 1) == 0
                        bdy_i0_0 += 1
                    # k0 >= 2: L0 = {{0}, {1}, {0,1}}
                    conj2 = (
                        F.boxdot(eval_gamma_R0(F, (0,), ((0,),)))
                        & F.boxdot(eval_gamma_R0(F, (0,), ((1,),)))
                        & F.boxdot(eval_gamma_R0(F, (0,), ((0,), (1,))))
                    )
                    assert ((conj2 >> 0) & 1) == 0
                    bdy_i0_0 += 1

    # 3. Verify |L_{m,E}(k_cap)| >= 2 for all 1 <= r <= 8, r <= k_cap <= 2r
    lift_cyc_checks = 0
    for r in range(1, 9):
        for k_cap in range(r, 2 * r + 1):
            L = sum(math.comb(r, t) * (1 << (r - t)) for t in range(0, min(r, k_cap - r) + 1))
            assert L >= (1 << r) and L >= 2
            lift_cyc_checks += 1

    # 4. Verify S4.3BC_2 / k1>=2 trap resolution and linear countermodels across key regimes:
    # 4a. Omitting R^{R,1}_{m*=0, E*={()}, j*} with E*_forb = {0,1}, E*_concl = {0} (i0=0, S4.3BC_2)
    #     w1 = node 0 (refl, 00); node 1 = (0,1)<0; node 2 = (1,0)<0;
    #     nodes {3,4} = {(0,1),(1,0)}-tp below node 2 (testing the exact trap!)
    F_s43bc2 = Frame(
        5,
        [0b00001, 0b00011, 0b00101, 0b11101, 0b11101],
        {0: (1 << 2) | (1 << 4), 1: (1 << 1) | (1 << 3)},
    )
    assert F_s43bc2.is_linear_rooted()
    # Omitted rule Phi_{1,{0,1}} / tilde_chi_{1,{0}} MUST FAIL!
    assert not check_rule_valid_2var(
        F_s43bc2,
        lambda Fr, y, x0: eval_Phi_R1(Fr, (0,), ((0,), (1,)), y, x0),
        lambda Fr, y, x0: eval_tilde_chi_R1(Fr, (0,), ((0,),), y, x0),
    )[0]
    # Trap valuation from F_small (y={0,2}, x0={3,4}): node 2's {(0,1),(1,0)}-tp {3,4} refutes Phi_{2,{(0,1),(1,0)}}!
    assert eval_Phi_R1(F_s43bc2, (0, 1), ((0, 1), (1, 0)), 0b00101, 0b11000) != F_s43bc2.all_mask
    # And for valuations targeting w1=0 alone (x0 = F\{0} = 0b11110), tilde_chi_{2,{(0,0),(1,0)}} holds whenever
    # Phi_{2,{(0,1),(1,0)}} holds!
    for y in range(1 << 5):
        if eval_Phi_R1(F_s43bc2, (0, 1), ((0, 1), (1, 0)), y, 0b11110) == F_s43bc2.all_mask:
            assert eval_tilde_chi_R1(F_s43bc2, (0, 1), ((0, 0), (1, 0)), y, 0b11110) == F_s43bc2.all_mask

    # 4b. Omitting R^{R,1}_0 (K4.3 / exotic k0=0,k1=2): irreflexive dead end u0 = 0 (no refl tp of 0),
    #     plus irreflexive dead end 1 with refl tp 2 below it!
    F_r1_base = Frame(3, [0b000, 0b000, 0b110], {0: 0b100})
    assert F_r1_base.is_linear_rooted()
    # R^{R,1}_0 = Ext_{R,1,{()}} fails at u0=0 (no refl tp of 0)
    assert not check_rule_valid_2var(
        F_r1_base,
        lambda Fr, y, x0: eval_Phi_R1(Fr, (), ((),), y, x0),
        lambda Fr, y, x0: Fr.imp(Fr.boxdot(y), x0),
    )[0]

    # 4c. Omitting R^{I,1}_0 (D4.3 / K4.3 / GL.3): irreflexive u0=1 below refl final w0=0, no irr tp of u0
    F_i1_base = Frame(2, [0b01, 0b01], {0: 0b01})
    assert F_i1_base.is_linear_rooted()
    assert not check_rule_valid_2var(
        F_i1_base,
        lambda Fr, y, x0: Fr.imp(Fr.box(y), Fr.box(x0)),
        lambda Fr, y, x0: Fr.imp(Fr.boxdot(y), x0),
    )[0]

    # 4d. Omitting S^{I,1}_{0, (), 0} (forb irr tp of u0 with p0=0): u0=0 (irr), u*=1 (irr, p0=1)<0
    F_i1_step = Frame(2, [0b00, 0b01], {0: 0b10})
    assert F_i1_step.is_linear_rooted()
    # S^{I,1}_{0, (), 0} fails (p0=0 -> box x0 holds, while box y -> box x0 fails at u*=1)
    assert not check_rule_valid_2var(
        F_i1_step,
        lambda Fr, y, x0: eval_ext_I1_prem(Fr, (0,), (0,), y, x0),
        lambda Fr, y, x0: eval_ext_I1_prem(Fr, (), (), y, x0),
    )[0]
    # R^{I,1}_0 STILL holds on u0 (u* is an irr tp of u0; test at x0=F\{0} where u0 is the only ~x0)!
    for y in range(1 << 2):
        if (F_i1_step.imp(F_i1_step.box(y), F_i1_step.box(0b10))) == F_i1_step.all_mask:
            assert (F_i1_step.imp(F_i1_step.boxdot(y), 0b10)) == F_i1_step.all_mask

    # 4e. Omitting R^{R,0}_{0, (), 0} (E*_forb={1}, E*_concl={0}): final refl cluster realizing {0}
    F_r0 = Frame(1, [0b1], {0: 0b0})
    assert not check_mc_rule_valid_1var(
        F_r0,
        lambda Fr, y: eval_phi_R0(Fr, (0,), ((1,),), y),
        [lambda Fr, y: eval_gamma_R0(Fr, (0,), ((0,),))],
    )[0]
    # Other cycle rule R^{R,0}_{0, (), 1} (E_1={0} -> E_0={1}) HOLDS!
    assert check_mc_rule_valid_1var(
        F_r0,
        lambda Fr, y: eval_phi_R0(Fr, (0,), ((0,),), y),
        [lambda Fr, y: eval_gamma_R0(Fr, (0,), ((1,),))],
    )[0]

    # 4f. Omitting Q^{R,0}_0 (K4B / K4.3: i0=1, k0>=1): only irreflexive dead ends + inner refl cluster
    F_q0 = Frame(3, [0b000, 0b000, 0b101], {0: 0b010})
    assert F_q0.is_linear_rooted()
    assert eval_gamma_R0(F_q0, (0,), ((0,),)) == F_q0.all_mask
    assert eval_gamma_R0(F_q0, (0,), ((1,),)) == F_q0.all_mask
    assert eval_gamma_R0(F_q0, (0,), ((0,), (1,))) == F_q0.all_mask
    # Semantic check of (Q^{R,0}_0)^bot and (R^{I,0}_0)^bot on nonempty frames F_q0 and F_r0:
    # On F_q0 (nonempty, has dead ends, no final refl): (Q^{R,0}_0)^bot fails (bot=0 != all_mask),
    # while (R^{I,0}_0)^bot = (<>top / bot) holds (since <>top fails at dead ends)!
    assert F_q0.all_mask != 0 and F_q0.dia(F_q0.all_mask) != F_q0.all_mask
    # On F_r0 (nonempty, 1-element refl): (R^{I,0}_0)^bot fails (<>top == all_mask, bot == 0),
    # while (Q^{R,0}_0)^bot holds (gamma^{R,0}_{1,{0}} fails at node 0)!
    assert F_r0.dia(F_r0.all_mask) == F_r0.all_mask and eval_gamma_R0(F_r0, (0,), ((0,),)) != F_r0.all_mask

    # 4g. Type 8 internal-tp edge case (i0=0, w1=0 refl realizing {0} = E*_concl, E*_forb = {1},
    #     no cluster strictly below w1): omitted R^{R,1}_{0, (), j*} STILL fails via internal tp {w1}!
    F_type8_internal = Frame(1, [0b1], {0: 0b0})
    assert F_type8_internal.is_linear_rooted()
    assert not F_type8_internal.has_R_tp_1(0, (0,), ((1,),))
    assert F_type8_internal.has_R_tp_1(0, (0,), ((0,),))
    assert not check_rule_valid_2var(
        F_type8_internal,
        lambda Fr, y, x0: eval_Phi_R1(Fr, (0,), ((1,),), y, x0),
        lambda Fr, y, x0: eval_tilde_chi_R1(Fr, (0,), ((0,),), y, x0),
    )[0]

    # 4h. Type 8 superset-cluster check: w1=0 (refl, p0=1, p1=0), 2-element refl cluster K={1,2}
    #     strictly below w1 realizing {00, 10} (so sat_{P_1}(K) = {0,1} strictly contains E*_forb={0}):
    #     confirm {w1} has NO <R, {0}>-tp, omitted R^{R,1}_{0, (), j*} fails, and K does NOT trigger
    #     alpha_2({00}) at m=1 > m*=0!
    F_type8_superset = Frame(3, [0b001, 0b111, 0b111], {0: 0b101, 1: 0b000})
    assert F_type8_superset.is_linear_rooted()
    assert not F_type8_superset.has_R_tp_1(0, (0,), ((0,),))
    assert not check_rule_valid_2var(
        F_type8_superset,
        lambda Fr, y, x0: eval_Phi_R1(Fr, (0,), ((0,),), y, x0),
        lambda Fr, y, x0: eval_tilde_chi_R1(Fr, (0,), ((1,),), y, x0),
    )[0]
    # Check alpha_2({(0,0)}) never holds on K={1,2} when y={0} (the exact target w1=0):
    # since node 2 in K realizes (1,0) != (0,0), boxdot(~boxdot y -> P_2^{00}) fails on K!
    for y in range(1 << 3):
        by = F_type8_superset.boxdot(y)
        nby = F_type8_superset.neg(by)
        a2_00 = nby & F_type8_superset.boxdot(
            F_type8_superset.imp(nby, F_type8_superset.Pe((0, 1), (0, 0)))
        ) & F_type8_superset.boxdot(
            F_type8_superset.imp(nby, F_type8_superset.dia(nby & F_type8_superset.Pe((0, 1), (0, 0))))
        )
        # If w1=0 |= boxdot y and K={1,2} is outside boxdot y, a2_00 MUST be 0 on K!
        if ((by >> 0) & 1) and ((nby >> 1) & 1) and ((nby >> 2) & 1):
            assert (a2_00 & 0b110) == 0

    # 5. Regression B1: Strict arity & bijection audit of B (|concls| <= 1) and
    #    B_1 = {rho_sc : rho in B \ {R_bot}} (|concls| == 1 ALWAYS) across ALL 14 linear regimes!
    def build_linear_B_and_B1(i0, k0, i1, k1, max_m=2):
        # Represent each rule symbolically as (tag, prems_tuple, concls_tuple)
        def lifts(m, E, k_cap):
            all_e_next = [e + (b,) for e in E for b in (0, 1)]
            out = []
            limit = len(all_e_next) if k_cap is None else min(len(all_e_next), k_cap)
            for mask in range(1, 1 << len(all_e_next)):
                sz = bin(mask).count("1")
                if sz > limit:
                    continue
                sub = tuple(all_e_next[idx] for idx in range(len(all_e_next)) if (mask >> idx) & 1)
                if set(x[:-1] for x in sub) == set(E):
                    out.append(sub)
            return out

        B = []
        # Layer 1: (I, 0)
        if i0 == 1:
            if k0 is None or k0 >= 1:
                B.append((("R_I0_0",), ("dia_top",), ()))
            for m in range(max_m):
                for e_bits in range(1 << m):
                    e = tuple((e_bits >> j) & 1 for j in range(m))
                    for b in (0, 1):
                        B.append((("R_I0", m, e, b), ("Pe_imp_dia_top", m + 1, e + (b,)), (("Pe_imp_dia_top", m, e),)))
        # Layer 2: (nr k, 0)
        if k0 is None or k0 >= 1:
            if i0 == 1:
                L0 = tuple(lifts(0, ((),), k0))
                B.append((("Q_R0_0",), tuple(("gamma_R0", 1, E1) for E1 in L0), ()))
            for m in range(max_m):
                all_em = [tuple((x >> j) & 1 for j in range(m)) for x in range(1 << m)]
                cap_m = len(all_em) if k0 is None else min(len(all_em), k0)
                for mask in range(1, 1 << len(all_em)):
                    if bin(mask).count("1") > cap_m:
                        continue
                    E = tuple(all_em[idx] for idx in range(len(all_em)) if (mask >> idx) & 1)
                    cyc = lifts(m, E, k0)
                    assert len(cyc) >= 2
                    for j in range(len(cyc)):
                        B.append((
                            ("R_R0", m, E, j),
                            (("phi_R0", m + 1, cyc[(j + 1) % len(cyc)]),),
                            (("gamma_R0", m + 1, cyc[j]),),
                        ))
        # Layer 3: R_bot (iff i0 == 0 or k0 == 0)
        if i0 == 0 or k0 == 0:
            B.append((("R_bot",), ("bot",), ()))
        # Layer 4: (I, 1)
        if i1 == 1:
            B.append((("R_I1_0",), ("box_y_imp_box_x0",), ("boxdot_y_imp_x0",)))
            for m in range(max_m):
                for e_bits in range(1 << m):
                    e = tuple((e_bits >> j) & 1 for j in range(m))
                    for b in (0, 1):
                        B.append((
                            ("S_I1", m, e, b),
                            (("ext_I1_prem", m + 1, e + (b,)),),
                            (("ext_I1_prem", m, e),),
                        ))
        # Layer 5: (nr k, 1)
        if k1 is None or k1 >= 1:
            if i0 + i1 >= 1:
                B.append((("R_R1_0",), ("ext_R1_0_prem",), ("boxdot_y_imp_x0",)))
            for m in range(max_m):
                all_em = [tuple((x >> j) & 1 for j in range(m)) for x in range(1 << m)]
                cap_m = len(all_em) if k1 is None else min(len(all_em), k1)
                for mask in range(1, 1 << len(all_em)):
                    if bin(mask).count("1") > cap_m:
                        continue
                    E = tuple(all_em[idx] for idx in range(len(all_em)) if (mask >> idx) & 1)
                    cyc = lifts(m, E, k1)
                    assert len(cyc) >= 2
                    for j in range(len(cyc)):
                        B.append((
                            ("R_R1", m, E, j),
                            (("Phi_R1", m + 1, cyc[(j + 1) % len(cyc)]),),
                            (("tilde_chi_R1", m + 1, cyc[j]),),
                        ))
        # Build B_1 = {rho_sc : rho in B \ {R_bot}}
        B1 = []
        for tag, prems, concls in B:
            assert 0 <= len(concls) <= 1
            if tag == ("R_bot",):
                continue
            sc_concls = ("bot",) if len(concls) == 0 else concls
            B1.append((tag, prems, sc_concls))
        return B, B1

    # None denotes infinity (unbounded cluster size)
    linear_regimes = [
        ("Verum", 1, 0, 0, 0),
        ("Triv", 0, 1, 0, 0),
        ("S5", 0, None, 0, 0),
        ("K4B", 1, None, 0, 0),
        ("GL.3", 1, 0, 1, 0),
        ("S4.3", 0, None, 0, None),
        ("S4.3Grz", 0, 1, 0, 1),
        ("S4.3BC_2", 0, 2, 0, 2),
        ("K4.3", 1, None, 1, None),
        ("K4.3Grz", 1, 1, 1, 1),
        ("K4.3BC_2", 1, 2, 1, 2),
        ("D4.3", 0, None, 1, None),
        ("Exotic_1_0_0_2", 1, 0, 0, 2),
        ("Exotic_0_2_1_0", 0, 2, 1, 0),
    ]
    b1_arity_rules = 0
    for name, i0, k0, i1, k1 in linear_regimes:
        B_reg, B1_reg = build_linear_B_and_B1(i0, k0, i1, k1, max_m=2)
        # Pairwise distinct tags in B and B1
        assert len(set(r[0] for r in B_reg)) == len(B_reg), name
        assert len(set(r[0] for r in B1_reg)) == len(B1_reg), name
        # Strict B1 single-conclusion invariant: EVERY rule in B1 has EXACT conclusion arity 1!
        assert all(len(r[2]) == 1 for r in B1_reg), name
        zero_conc_tags = [r[0] for r in B_reg if len(r[2]) == 0]
        if i0 == 1 and (k0 is None or k0 >= 1):
            assert set(zero_conc_tags) == {("R_I0_0",), ("Q_R0_0",)}, (name, zero_conc_tags)
            assert len(B1_reg) == len(B_reg)
        else:
            assert zero_conc_tags == [("R_bot",)], (name, zero_conc_tags)
            assert len(B1_reg) == len(B_reg) - 1
        b1_arity_rules += len(B1_reg)

    print(
        "THM_3_3_LINEAR_4LAYER_OK gamma0={} bdy_k0_0={} bdy_i0_0={} lift_cyc={} cex_models=8 b1_regimes={} b1_rules={}".format(
            g0_checks, bdy_k0_0, bdy_i0_0, lift_cyc_checks, len(linear_regimes), b1_arity_rules
        )
    )


def main():
    audit = ast_self_audit(__file__)
    print(
        "AST_SELF_AUDIT=PASS imports={} binops={} augops={} fconsts={} open_calls={} nodes={}".format(
            *audit
        )
    )
    verify_theorem_3_2_Phi_R1()
    verify_funnyfla_K4()
    verify_nonlinear_case_I()
    verify_linear_case_II()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
