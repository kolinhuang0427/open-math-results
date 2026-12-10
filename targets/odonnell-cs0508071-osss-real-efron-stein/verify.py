"""Exact pure-stdlib verification suite for OSSS Corollary 3.4 sharpening.

Verifies Theorems 1, 2, 3 and Lemmas 2.1-2.4 of PROOF.md using only exact
integer and fractions.Fraction arithmetic (zero float, zero complex,
zero ast.Div, zero negative ast.Pow, zero random).
"""

import ast
import itertools
from fractions import Fraction
from pathlib import Path


def frac(num, den=1):
    """Exact Fraction helper avoiding ast.Div."""
    return Fraction(num, den)


def frac_div(a, b):
    """Exact Fraction division a / b without using ast.Div."""
    fa = Fraction(a)
    fb = Fraction(b)
    if fb == 0:
        raise ZeroDivisionError("division by zero")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def h_signed_sq(z):
    """h(z) = z * |z| over exact Fraction."""
    return z * abs(z)


def s_sign(z):
    """s(z) in {-1, 0, 1}."""
    if z > 0:
        return 1
    if z < 0:
        return -1
    return 0


def build_product_space(p_list):
    """Return (pts, mu, pt_to_idx) for finite product space Omega."""
    n = len(p_list)
    for pi in p_list:
        assert sum(pi) == Fraction(1)
        for v in pi:
            assert v >= 0
    domains = [range(len(pi)) for pi in p_list]
    pts = list(itertools.product(*domains))
    mu = []
    pt_to_idx = {}
    for idx, x in enumerate(pts):
        pr = Fraction(1)
        for i in range(n):
            pr *= p_list[i][x[i]]
        mu.append(pr)
        pt_to_idx[x] = idx
    assert sum(mu) == Fraction(1)
    return pts, mu, pt_to_idx


class TreeNode:
    """Deterministic decision tree node (leaf if var is None)."""

    def __init__(self, var=None, children=None, value=None):
        self.var = var
        self.children = children  # dict {val: TreeNode}
        self.value = value        # Fraction if leaf

    def eval_path(self, x):
        """Return (queried_list, leaf_value) on input tuple x."""
        q = []
        node = self
        seen = set()
        while node.var is not None:
            v = node.var
            assert v not in seen, "DDT queried coordinate twice on a path"
            seen.add(v)
            q.append(v)
            node = node.children[x[v]]
        return q, node.value

    def depth(self):
        if self.var is None:
            return 0
        return 1 + max(ch.depth() for ch in self.children.values())

    def restrict(self, fixed):
        """Restrict DDT by fixing coordinates in dict fixed."""
        if self.var is None:
            return TreeNode(value=self.value)
        if self.var in fixed:
            return self.children[fixed[self.var]].restrict(fixed)
        return TreeNode(
            var=self.var,
            children={k: ch.restrict(fixed) for k, ch in self.children.items()},
        )

    def truncate_before(self, stop_var):
        """Return T_{< stop_var}: turn every node labeled stop_var into a leaf."""
        if self.var is None or self.var == stop_var:
            return TreeNode(value=Fraction(0))
        return TreeNode(
            var=self.var,
            children={k: ch.truncate_before(stop_var) for k, ch in self.children.items()},
        )


def exact_tree_stats(tree, p_list):
    """Compute exact (pts, mu, fx, queried_sets, mean, var, delta, inf2, R)."""
    n = len(p_list)
    pts, mu, pt_to_idx = build_product_space(p_list)
    M = len(pts)
    fx = []
    q_lists = []
    for x in pts:
        q, val = tree.eval_path(x)
        fx.append(Fraction(val))
        q_lists.append(q)
    mean_f = sum(mu[idx] * fx[idx] for idx in range(M))
    var_f = sum(mu[idx] * (fx[idx] - mean_f) ** 2 for idx in range(M))
    delta = [Fraction(0)] * n
    for idx in range(M):
        for v in q_lists[idx]:
            delta[v] += mu[idx]
    inf2 = [Fraction(0)] * n
    for i in range(n):
        tot = Fraction(0)
        pi = p_list[i]
        di = len(pi)
        for idx, x in enumerate(pts):
            mx = mu[idx]
            if mx == 0:
                continue
            fi = fx[idx]
            for val in range(di):
                pv = pi[val]
                if pv == 0:
                    continue
                y = x[:i] + (val,) + x[i + 1 :]
                diff = fi - fx[pt_to_idx[y]]
                tot += mx * pv * diff * diff
        inf2[i] = frac(1, 2) * tot
    R_val = sum(delta[i] * inf2[i] for i in range(n))
    return pts, mu, pt_to_idx, fx, q_lists, mean_f, var_f, delta, inf2, R_val


def exact_inf1(vals, p_list, pts, mu, pt_to_idx, i):
    """Exact Inf_i^{rho_1}(vals) = E[|vals(x) - vals(x^(i))|]."""
    tot = Fraction(0)
    pi = p_list[i]
    di = len(pi)
    for idx, x in enumerate(pts):
        mx = mu[idx]
        if mx == 0:
            continue
        vi = vals[idx]
        for val in range(di):
            pv = pi[val]
            if pv == 0:
                continue
            y = x[:i] + (val,) + x[i + 1 :]
            tot += mx * pv * abs(vi - vals[pt_to_idx[y]])
    return tot


def exact_cov(f_vals, g_vals, mu):
    """Exact Cov(f, g)."""
    M = len(mu)
    mf = sum(mu[i] * f_vals[i] for i in range(M))
    mg = sum(mu[i] * g_vals[i] for i in range(M))
    return sum(mu[i] * (f_vals[i] - mf) * (g_vals[i] - mg) for i in range(M))


def build_tree_from_leaves(leaves, p_list, f_vals):
    """Reconstruct a TreeNode from a complete prefix-free leaf partition."""
    # Leaves are dicts {var: val}; find the root variable present in every leaf.
    if len(leaves) == 1 and not leaves[0]:
        return TreeNode(value=Fraction(f_vals[0]))
    common = set(leaves[0].keys())
    for lf in leaves[1:]:
        common &= set(lf.keys())
    assert common, "Leaf list does not form a valid DDT"
    root_var = min(common)
    children = {}
    for val in range(len(p_list[root_var])):
        sub_l = []
        sub_f = []
        for lf, fv in zip(leaves, f_vals):
            if lf[root_var] == val:
                nlf = {k: v for k, v in lf.items() if k != root_var}
                sub_l.append(nlf)
                sub_f.append(fv)
        assert sub_l, "Missing branch for domain value"
        children[val] = build_tree_from_leaves(sub_l, p_list, sub_f)
    return TreeNode(var=root_var, children=children)


def exact_anova_components(fx, p_list, pts, mu):
    """Compute exact Efron-Stein ANOVA components f^{=S} on Omega."""
    n = len(p_list)
    M = len(pts)
    # Precompute E_avg_T(f) for each subset T of coordinates averaged out:
    # E_J f(x) = expectation over coordinates NOT in J (depends only on x_J).
    # For each J (bitmask), group indices by x_J.
    E_by_mask = {}
    for mask in range(1 << n):
        keep = [i for i in range(n) if (mask >> i) & 1]
        drop = [i for i in range(n) if not ((mask >> i) & 1)]
        # Group by x_keep
        groups = {}
        for idx, x in enumerate(pts):
            key = tuple(x[i] for i in keep)
            groups.setdefault(key, []).append(idx)
        avg = [Fraction(0)] * M
        for key, idxs in groups.items():
            # Exact conditional expectation over x_drop using product measure mu_drop!
            # Works even if mu_keep(key) == 0!
            val = Fraction(0)
            for idx in idxs:
                x = pts[idx]
                pr_drop = Fraction(1)
                for j in drop:
                    pr_drop *= p_list[j][x[j]]
                val += pr_drop * fx[idx]
            for idx in idxs:
                avg[idx] = val
        E_by_mask[mask] = avg

    # Inclusion-exclusion: f^{=S} = sum_{T subset S} (-1)^{|S| - |T|} E_T f
    comps = {}
    for mask in range(1 << n):
        # Iterate submasks of mask
        comp = [Fraction(0)] * M
        pc = mask.bit_count()
        sub = mask
        while True:
            sign = 1 if ((pc - sub.bit_count()) % 2 == 0) else -1
            es = E_by_mask[sub]
            for idx in range(M):
                comp[idx] += sign * es[idx]
            if sub == 0:
                break
            sub = (sub - 1) & mask
        comps[mask] = comp
    return comps


# ---------------------------------------------------------------------------
# Suite 1: Lemma 2.4 & Theorem 1 (all intermediate steps + RDTs + mixed alphabets)
# ---------------------------------------------------------------------------
def suite_1_theorem_1():
    print("=== Suite 1: Lemma 2.4 & Theorem 1 (6*sqrt(k-1), 8*Delta, 8*k*delta_max) ===")

    # 1A. Exhaustive check of Lemma 2.4(2)-(4) over rational grid
    grid = [frac(a, 4) for a in range(-20, 21)]
    for z in grid:
        assert s_sign(z) * h_signed_sq(z) == z * z
    for a in grid:
        ha = h_signed_sq(a)
        sa = s_sign(a)
        for b in grid:
            hb = h_signed_sq(b)
            sb = s_sign(b)
            assert (sb - sa) * hb <= 2 * (a - b) ** 2
            assert abs(ha - hb) <= abs(a - b) * (abs(a) + abs(b))

    # 1B. Exact verification of ALL intermediate inequalities of Theorem 1(b)-(c)
    # Build several non-trivial DDTs (binary, ternary, 0-prob atoms, depth 2, 3, 4, 5)
    # Tree A: OSSS Figure 1 (depth 3, uniform)
    fig1 = TreeNode(
        var=0,
        children={
            0: TreeNode(
                var=1,
                children={
                    0: TreeNode(var=2, children={0: TreeNode(value=0), 1: TreeNode(value=2)}),
                    1: TreeNode(value=-1),
                },
            ),
            1: TreeNode(
                var=2,
                children={
                    0: TreeNode(value=-1),
                    1: TreeNode(var=1, children={0: TreeNode(value=2), 1: TreeNode(value=0)}),
                },
            ),
        },
    )

    # Tree B: Depth 5 asymmetric biased binary tree (k=5 -> tau = 2/(3*sqrt(4)) = 1/3 EXACT RATIONAL!)
    # x0 root; if x0=0 -> OR-chain on x1, x2, x3, x4; if x0=1 -> reverse OR-chain x4, x3, x2, x1
    leaves_b = [
        {0: 0, 1: 1},
        {0: 0, 1: 0, 2: 1},
        {0: 0, 1: 0, 2: 0, 3: 1},
        {0: 0, 1: 0, 2: 0, 3: 0, 4: 1},
        {0: 0, 1: 0, 2: 0, 3: 0, 4: 0},
        {0: 1, 4: 1},
        {0: 1, 4: 0, 3: 1},
        {0: 1, 4: 0, 3: 0, 2: 1},
        {0: 1, 4: 0, 3: 0, 2: 0, 1: 1},
        {0: 1, 4: 0, 3: 0, 2: 0, 1: 0},
    ]
    p_b = [[frac(1, 2), frac(1, 2)]] + [[frac(1, 3), frac(2, 3)]] * 4
    f_b = [0, 3, 19, 61, 200, 0, 3, 19, 61, 200]
    tree_b = build_tree_from_leaves(leaves_b, p_b, f_b)

    # Tree C: Mixed binary + ternary alphabet with a ZERO-probability atom!
    # n=4: x0 in {0,1,2} with probs (1/5, 4/5, 0); x1 in {0,1} (1/4, 3/4);
    # x2 in {0,1,2} (1/2, 1/3, 1/6); x3 in {0,1} (2/5, 3/5).
    p_c = [
        [frac(1, 5), frac(4, 5), frac(0)],
        [frac(1, 4), frac(3, 4)],
        [frac(1, 2), frac(1, 3), frac(1, 6)],
        [frac(2, 5), frac(3, 5)],
    ]
    tree_c = TreeNode(
        var=0,
        children={
            0: TreeNode(
                var=1,
                children={
                    0: TreeNode(
                        var=2,
                        children={
                            0: TreeNode(value=12),
                            1: TreeNode(var=3, children={0: TreeNode(value=-7), 1: TreeNode(value=15)}),
                            2: TreeNode(value=4),
                        },
                    ),
                    1: TreeNode(var=3, children={0: TreeNode(value=-3), 1: TreeNode(value=2)}),
                },
            ),
            1: TreeNode(
                var=2,
                children={
                    0: TreeNode(value=1),
                    1: TreeNode(var=1, children={0: TreeNode(value=-5), 1: TreeNode(value=8)}),
                    2: TreeNode(var=3, children={0: TreeNode(value=9), 1: TreeNode(value=-11)}),
                },
            ),
            2: TreeNode(value=999),  # zero-prob atom branch!
        },
    )

    # Tree D: Depth 5 tree where some branches have depth 2 (mixed depths, biased)
    p_d = [
        [frac(3, 4), frac(1, 4)],
        [frac(1, 5), frac(4, 5)],
        [frac(2, 5), frac(3, 5)],
        [frac(1, 2), frac(1, 2)],
        [frac(1, 3), frac(2, 3)],
    ]
    tree_d = TreeNode(
        var=0,
        children={
            0: TreeNode(var=1, children={0: TreeNode(value=5), 1: TreeNode(value=-2)}),
            1: TreeNode(
                var=2,
                children={
                    0: TreeNode(
                        var=3,
                        children={
                            0: TreeNode(var=4, children={0: TreeNode(value=40), 1: TreeNode(value=-30)}),
                            1: TreeNode(var=1, children={0: TreeNode(value=7), 1: TreeNode(value=1)}),
                        },
                    ),
                    1: TreeNode(var=4, children={0: TreeNode(value=-8), 1: TreeNode(value=13)}),
                },
            ),
        },
    )

    cases = [
        ("Figure 1 (k=3, unif)", fig1, [[frac(1, 2), frac(1, 2)]] * 3, frac(1, 2)),
        ("FwdRev k=5 (tau=1/3 exact!)", tree_b, p_b, frac(1, 3)),
        ("Mixed bin/tern + 0-atom (k=4)", tree_c, p_c, frac(2, 5)),
        ("Unbalanced k=5 (tau=1/3 exact!)", tree_d, p_d, frac(1, 3)),
    ]

    for name, tr, pl, tau_test in cases:
        k = tr.depth()
        pts, mu, pt_to_idx, fx, q_lists, mean_f, var_f, delta, inf2, R_val = exact_tree_stats(tr, pl)
        n = len(pl)
        M = len(pts)

        # Verify Lemma 2.3 (query-event invariance and support) exhaustively!
        for i in range(n):
            di = len(pl[i])
            for idx, x in enumerate(pts):
                ei_x = 1 if i in q_lists[idx] else 0
                for val in range(di):
                    y = x[:i] + (val,) + x[i + 1 :]
                    jdx = pt_to_idx[y]
                    ei_y = 1 if i in q_lists[jdx] else 0
                    assert ei_x == ei_y, "Lemma 2.3(1) failed"
                    if ei_x == 0:
                        assert fx[idx] == fx[jdx], "Lemma 2.3(2) failed"

        # Verify Theorem 1(b) intermediate steps at rational threshold tau_test <= 2/3!
        H = [i for i in range(n) if delta[i] >= tau_test]
        L_set = [i for i in range(n) if delta[i] < tau_test]
        assert tr.var in H, "Root must lie in H"
        for idx in range(M):
            assert sum(1 for i in L_set if i in q_lists[idx]) <= k - 1

        # Compute g_0(x_L) = E_{x_H}[f(x_H, x_L)]
        groups = {}
        for idx, x in enumerate(pts):
            key = tuple(x[i] for i in L_set)
            groups.setdefault(key, []).append(idx)
        g0 = [Fraction(0)] * M
        for key, idxs in groups.items():
            val = Fraction(0)
            for idx in idxs:
                x = pts[idx]
                pr_H = Fraction(1)
                for j in H:
                    pr_H *= pl[j][x[j]]
                val += pr_H * fx[idx]
            for idx in idxs:
                g0[idx] = val

        # Bracket unique zero m* of Phi(m) = E[h(g0 - m)] using pure-Fraction bisection!
        # Also verify exact sign-centering monotonicity and check exact covariance step!
        lo = min(g0) - Fraction(1)
        hi = max(g0) + Fraction(1)
        assert sum(mu[i] * h_signed_sq(g0[i] - lo) for i in range(M)) > 0
        assert sum(mu[i] * h_signed_sq(g0[i] - hi) for i in range(M)) < 0
        for _ in range(120):
            mid = frac(1, 2) * (lo + hi)
            phi_mid = sum(mu[i] * h_signed_sq(g0[i] - mid) for i in range(M))
            if phi_mid == 0:
                lo = hi = mid
                break
            elif phi_mid > 0:
                lo = mid
            else:
                hi = mid
        m_rat = frac(1, 2) * (lo + hi)
        fx_s = [fx[i] - m_rat for i in range(M)]
        gx_s = [g0[i] - m_rat for i in range(M)]
        V = sum(mu[i] * gx_s[i] ** 2 for i in range(M))
        eps1 = sum(mu[i] * (fx_s[i] - gx_s[i]) ** 2 for i in range(M))
        var_g = sum(mu[i] * (g0[i] - mean_f) ** 2 for i in range(M))
        R_H = sum(delta[i] * inf2[i] for i in H)
        R_L = sum(delta[i] * inf2[i] for i in L_set)

        # (2) Law of Total Variance
        assert var_f == var_g + eps1
        assert var_f <= V + eps1
        # (3) Efron-Stein on H
        assert eps1 <= sum(inf2[i] for i in H)
        assert eps1 * tau_test <= R_H

        # (4) Exact OSSS covariance inequality on restricted trees T_{x_H} averaged over x_H!
        # Account for exact tiny residual E[s(f)]*E[h(g)] (which is 0 at exact m*)!
        hg = [h_signed_sq(gx_s[i]) for i in range(M)]
        sf = [Fraction(s_sign(fx_s[i])) for i in range(M)]
        # Verify E_{x_H}[Cov_{x_L}(s o f_{x_H}, h o g)] <= sum_{i in L} delta_i(T) Inf_i^{rho_1}(h o g)
        # Note E_{x_H}[Cov_{x_L}(s o f_{x_H}, h o g)] = E[s(f)*h(g)] - E[s(f)]*E[h(g)]
        cov_avg = sum(mu[i] * sf[i] * hg[i] for i in range(M)) - (
            sum(mu[i] * sf[i] for i in range(M)) * sum(mu[i] * hg[i] for i in range(M))
        )
        sum_L_inf1 = Fraction(0)
        for i in L_set:
            inf1_i = exact_inf1(hg, pl, pts, mu, pt_to_idx, i)
            # Check Step 5 per-coordinate bound squared: inf1_i^2 <= 8 * inf2[i] * E[E_i * g^2]
            eg2_i = sum(mu[idx] * gx_s[idx] ** 2 for idx in range(M) if i in q_lists[idx])
            assert inf1_i * inf1_i <= 8 * inf2[i] * eg2_i
            sum_L_inf1 += delta[i] * inf1_i
        assert cov_avg <= sum_L_inf1, f"OSSS cov failed on {name}"

        # Check (6) squared: sum_L_inf1^2 <= 8 * tau_test * (k - 1) * R_L * V
        assert sum_L_inf1 * sum_L_inf1 <= 8 * tau_test * (k - 1) * R_L * V

        # Check Theorem 1(b) final inequality squared: Var[f]^2 <= 36 * (k - 1) * R^2
        assert var_f * var_f <= 36 * (k - 1) * R_val * R_val
        # Also verify exact algebraic step for tau = tau_test:
        # Var[f] <= (4/tau_test)*R_H + 9*tau_test*(k-1)*R_L (modulo residual <= 10^-25 from m_rat vs m*)
        rhs_tau = frac_div(4 * R_H, tau_test) + 9 * tau_test * (k - 1) * R_L
        assert var_f <= rhs_tau

        # Check Theorem 1(c) on DDT: 8*Delta and 8*k*delta_max
        Delta_T = sum(delta)
        dmax_T = max(delta)
        assert var_f <= 8 * Delta_T * R_val
        assert var_f <= 8 * k * dmax_T * R_val

        # Check Corollary 1 max-influence bound
        max_inf = max(inf2)
        assert max_inf * max_inf * 36 * (k - 1) * Delta_T * Delta_T >= var_f * var_f
        assert max_inf * 8 * Delta_T * Delta_T >= var_f

    # 1C. Genuine multi-tree RDT check (random-order Maj_3 on uniform {0,1}^3, 3 DDTs!)
    # Every DDT in support computes Maj_3 (with real output 0 -> -3, 1 -> +5)
    def make_maj3_tree(order, v0, v1):
        a, b, c = order
        return TreeNode(
            var=a,
            children={
                0: TreeNode(
                    var=b,
                    children={
                        0: TreeNode(value=v0),
                        1: TreeNode(var=c, children={0: TreeNode(value=v0), 1: TreeNode(value=v1)}),
                    },
                ),
                1: TreeNode(
                    var=b,
                    children={
                        0: TreeNode(var=c, children={0: TreeNode(value=v0), 1: TreeNode(value=v1)}),
                        1: TreeNode(value=v1),
                    },
                ),
            },
        )

    p_m3 = [[frac(1, 2), frac(1, 2)]] * 3
    rdt_trees = [
        make_maj3_tree((0, 1, 2), -3, 5),
        make_maj3_tree((1, 2, 0), -3, 5),
        make_maj3_tree((2, 0, 1), -3, 5),
    ]
    weights = [frac(1, 3), frac(1, 3), frac(1, 3)]
    stats_list = [exact_tree_stats(t, p_m3) for t in rdt_trees]
    # Verify all trees compute the EXACT same function f!
    fx_ref = stats_list[0][3]
    for st in stats_list[1:]:
        assert st[3] == fx_ref
    var_m3 = stats_list[0][6]
    inf2_m3 = stats_list[0][8]
    delta_rdt = [sum(weights[j] * stats_list[j][7][i] for j in range(3)) for i in range(3)]
    assert delta_rdt == [frac(5, 6), frac(5, 6), frac(5, 6)]
    R_rdt = sum(delta_rdt[i] * inf2_m3[i] for i in range(3))
    Delta_rdt = sum(delta_rdt)
    dmax_rdt = max(delta_rdt)
    assert var_m3 * var_m3 <= 36 * (3 - 1) * R_rdt * R_rdt
    assert var_m3 <= 8 * Delta_rdt * R_rdt
    assert var_m3 <= 8 * 3 * dmax_rdt * R_rdt
    print("  Suite 1 PASSED (41x41 Lemma 2.4 grid + 4 mixed-alphabet/0-atom DDTs + 3-tree RDT).")


# ---------------------------------------------------------------------------
# Suite 2: Theorem 2(a)-(b) (Co-ordered DDTs & Depth-2 / 2-stage non-adaptive)
# ---------------------------------------------------------------------------
def suite_2_ordered_and_depth2():
    print("=== Suite 2: Theorem 2(a)-(b) (Co-ordered DDTs & 2-stage non-adaptive) ===")

    # 2A. Non-separated ordered DDTs: fixed-order Maj_3 and Maj_5 (with arbitrary real leaf labels!)
    def build_ordered_threshold(m, a_ones, b_zeros, leaf_fn):
        def rec(idx, ones, zeros, path):
            if ones == a_ones or zeros == b_zeros or idx == m:
                return TreeNode(value=leaf_fn(path))
            return TreeNode(
                var=idx,
                children={
                    0: rec(idx + 1, ones, zeros + 1, path + ((idx, 0),)),
                    1: rec(idx + 1, ones + 1, zeros, path + ((idx, 1),)),
                },
            )
        return rec(0, 0, 0, ())

    def leaf_val_a(path):
        # Non-symmetric real values depending on exact path!
        return Fraction(sum((i + 1) * (2 * v - 1) for i, v in path) + len(path) * len(path))

    def leaf_val_b(path):
        return Fraction(sum((2 * i + 3) * v for i, v in path) - 3 * len(path))

    # Test co-ordered pairs (T_g, T_h) on biased {0,1}^5!
    p5 = [[frac(1, 3), frac(2, 3)], [frac(2, 5), frac(3, 5)], [frac(1, 2), frac(1, 2)],
          [frac(3, 4), frac(1, 4)], [frac(1, 4), frac(3, 4)]]
    tg1 = build_ordered_threshold(5, 3, 3, leaf_val_a)  # Maj_5 (non-separated!)
    th1 = build_ordered_threshold(5, 2, 4, leaf_val_b)  # Asymmetric threshold (co-ordered!)
    # Also an ordered tree that SKIPS coordinate 0 and coordinate 2!
    th2 = TreeNode(
        var=1,
        children={
            0: TreeNode(var=3, children={0: TreeNode(value=7), 1: TreeNode(value=-4)}),
            1: TreeNode(
                var=3,
                children={
                    0: TreeNode(var=4, children={0: TreeNode(value=2), 1: TreeNode(value=11)}),
                    1: TreeNode(value=-9),
                },
            ),
        },
    )
    for t1, t2 in [(tg1, tg1), (th1, th1), (tg1, th1), (tg1, th2), (th1, th2)]:
        st1 = exact_tree_stats(t1, p5)
        st2 = exact_tree_stats(t2, p5)
        mu = st1[1]
        cov = exact_cov(st1[3], st2[3], mu)
        s_12 = sum(st1[7][i] * st2[8][i] for i in range(5))
        s_21 = sum(st2[7][i] * st1[8][i] for i in range(5))
        assert cov * cov <= s_12 * s_21, f"Co-ordered covariance failed: {cov}^2 > {s_12}*{s_21}"
        assert st1[6] <= st1[9]
        assert st2[6] <= st2[9]

    # Also test ternary co-ordered pair on {0,1,2}^3!
    p3t = [[frac(1, 6), frac(1, 3), frac(1, 2)], [frac(2, 5), frac(2, 5), frac(1, 5)], [frac(1, 2), frac(1, 4), frac(1, 4)]]
    t_tern1 = TreeNode(
        var=0,
        children={
            0: TreeNode(var=1, children={0: TreeNode(value=3), 1: TreeNode(value=-5), 2: TreeNode(value=7)}),
            1: TreeNode(var=2, children={0: TreeNode(value=-2), 1: TreeNode(value=4), 2: TreeNode(value=9)}),
            2: TreeNode(
                var=1,
                children={
                    0: TreeNode(value=1),
                    1: TreeNode(var=2, children={0: TreeNode(value=-8), 1: TreeNode(value=6), 2: TreeNode(value=0)}),
                    2: TreeNode(value=11),
                },
            ),
        },
    )
    t_tern2 = TreeNode(
        var=1,
        children={
            0: TreeNode(value=-4),
            1: TreeNode(var=2, children={0: TreeNode(value=5), 1: TreeNode(value=-1), 2: TreeNode(value=8)}),
            2: TreeNode(var=2, children={0: TreeNode(value=2), 1: TreeNode(value=3), 2: TreeNode(value=-6)}),
        },
    )
    st1 = exact_tree_stats(t_tern1, p3t)
    st2 = exact_tree_stats(t_tern2, p3t)
    cov = exact_cov(st1[3], st2[3], st1[1])
    s_12 = sum(st1[7][i] * st2[8][i] for i in range(3))
    s_21 = sum(st2[7][i] * st1[8][i] for i in range(3))
    assert cov * cov <= s_12 * s_21
    assert st1[6] <= st1[9]
    assert st2[6] <= st2[9]

    # 2B. Theorem 2(b): 2-stage non-adaptive selector tree (including depth-2!)
    # Root x0 in {0,1,2} chooses non-adaptive subsets S_0={1,2}, S_1={2,3}, S_2={1,3} (NOT ordered!)
    p_2s = [[frac(1, 5), frac(2, 5), frac(2, 5)], [frac(1, 3), frac(2, 3)], [frac(3, 5), frac(2, 5)], [frac(1, 4), frac(3, 4)]]
    t_2stage = TreeNode(
        var=0,
        children={
            0: TreeNode(
                var=1,
                children={
                    0: TreeNode(var=2, children={0: TreeNode(value=10), 1: TreeNode(value=-3)}),
                    1: TreeNode(var=2, children={0: TreeNode(value=4), 1: TreeNode(value=7)}),
                },
            ),
            1: TreeNode(
                var=3,
                children={
                    0: TreeNode(var=2, children={0: TreeNode(value=-2), 1: TreeNode(value=9)}),
                    1: TreeNode(var=2, children={0: TreeNode(value=6), 1: TreeNode(value=-5)}),
                },
            ),
            2: TreeNode(
                var=3,
                children={
                    0: TreeNode(var=1, children={0: TreeNode(value=1), 1: TreeNode(value=12)}),
                    1: TreeNode(var=1, children={0: TreeNode(value=-8), 1: TreeNode(value=3)}),
                },
            ),
        },
    )
    st_2s = exact_tree_stats(t_2stage, p_2s)
    assert st_2s[6] <= st_2s[9], "2-stage non-adaptive failed"

    # Depth-2 non-ordered DDT on {0,1,2} x {0,1}^2 (x0=0->x1, x0=1->x2, x0=2->leaf)
    t_d2 = TreeNode(
        var=0,
        children={
            0: TreeNode(var=1, children={0: TreeNode(value=5), 1: TreeNode(value=-7)}),
            1: TreeNode(var=2, children={0: TreeNode(value=9), 1: TreeNode(value=-4)}),
            2: TreeNode(value=2),
        },
    )
    st_d2 = exact_tree_stats(t_d2, p_2s[:3])
    assert st_d2[6] <= st_d2[9], "Depth-2 failed"
    print("  Suite 2 PASSED (co-ordered binary/ternary pairs + 2-stage non-adaptive + depth-2).")


# ---------------------------------------------------------------------------
# Suite 3: Theorem 2(c) (Level-r martingale, combinatorial identity, degree-2/3)
# ---------------------------------------------------------------------------
def suite_3_low_degree():
    print("=== Suite 3: Theorem 2(c) (Level-r martingales & Efron-Stein degree d) ===")

    # 3A. OSSS Figure 1: verify exact Var = 3/2, R = 23/16, degree = 2, and Theorem 2(c) (ratio <= 2)
    fig1 = TreeNode(
        var=0,
        children={
            0: TreeNode(
                var=1,
                children={
                    0: TreeNode(var=2, children={0: TreeNode(value=0), 1: TreeNode(value=2)}),
                    1: TreeNode(value=-1),
                },
            ),
            1: TreeNode(
                var=2,
                children={
                    0: TreeNode(value=-1),
                    1: TreeNode(var=1, children={0: TreeNode(value=2), 1: TreeNode(value=0)}),
                },
            ),
        },
    )
    p3 = [[frac(1, 2), frac(1, 2)]] * 3
    pts, mu, _, fx, q_lists, mean_f, var_f, delta, inf2, R_val = exact_tree_stats(fig1, p3)
    assert var_f == frac(3, 2)
    assert delta == [frac(1), frac(3, 4), frac(3, 4)]
    assert inf2 == [frac(1, 8), frac(7, 8), frac(7, 8)]
    assert R_val == frac(23, 16)

    comps = exact_anova_components(fx, p3, pts, mu)
    # Confirm OSSS Figure 1 has Efron-Stein degree exactly 2 (top level mask=7 is identically 0!)
    assert all(v == 0 for v in comps[7]), "Figure 1 should have degree 2"
    assert var_f <= 2 * R_val

    # 3B. Verify Lemma 2.1, exact martingale M_{k_T}^{(r)} second moment (8),
    # and the exact pointwise combinatorial identity sum_{i in S} 1{Q_{T_{<i}} cap (S\{i}) != 0} = (r-1)*1{Q_T cap S != 0}
    # on a non-ordered biased depth-4 tree on {0,1}^4!
    p4 = [[frac(1, 2), frac(1, 2)], [frac(1, 3), frac(2, 3)], [frac(2, 5), frac(3, 5)], [frac(1, 4), frac(3, 4)]]
    t4 = TreeNode(
        var=0,
        children={
            0: TreeNode(
                var=1,
                children={
                    0: TreeNode(
                        var=2,
                        children={
                            0: TreeNode(var=3, children={0: TreeNode(value=14), 1: TreeNode(value=-2)}),
                            1: TreeNode(value=5),
                        },
                    ),
                    1: TreeNode(var=3, children={0: TreeNode(value=-7), 1: TreeNode(value=3)}),
                },
            ),
            1: TreeNode(
                var=3,
                children={
                    0: TreeNode(
                        var=2,
                        children={
                            0: TreeNode(var=1, children={0: TreeNode(value=11), 1: TreeNode(value=-4)}),
                            1: TreeNode(value=6),
                        },
                    ),
                    1: TreeNode(var=1, children={0: TreeNode(value=-9), 1: TreeNode(value=1)}),
                },
            ),
        },
    )
    pts4, mu4, _, fx4, q_lists4, _, var4, delta4, inf4, R4 = exact_tree_stats(t4, p4)
    comps4 = exact_anova_components(fx4, p4, pts4, mu4)
    M4 = len(pts4)

    # Check ANOVA orthogonality and Lemma 2.1 identities
    for m1 in range(16):
        for m2 in range(m1 + 1, 16):
            ip = sum(mu4[idx] * comps4[m1][idx] * comps4[m2][idx] for idx in range(M4))
            assert ip == 0
    W_S = {m: sum(mu4[idx] * comps4[m][idx] ** 2 for idx in range(M4)) for m in range(16)}
    assert sum(W_S[m] for m in range(1, 16)) == var4
    for i in range(4):
        assert sum(W_S[m] for m in range(1, 16) if (m >> i) & 1) == inf4[i]

    # Precompute truncated trees T_{< i}
    trunc = [t4.truncate_before(i) for i in range(4)]
    q_trunc = [[set(trunc[i].eval_path(x)[0]) for x in pts4] for i in range(4)]

    # Check pointwise combinatorial identity AND martingale bound (8) for r = 1, 2, 3, 4!
    fact = {1: 1, 2: 1, 3: 2, 4: 6}
    for r in [1, 2, 3, 4]:
        masks_r = [m for m in range(1, 16) if m.bit_count() == r]
        # Combinatorial identity for every |S|=r and every x in Omega
        for m in masks_r:
            S = {i for i in range(4) if (m >> i) & 1}
            for idx in range(M4):
                Q_x = set(q_lists4[idx])
                lhs_id = sum(1 for i in S if q_trunc[i][idx] & (S - {i}))
                rhs_id = (r - 1) * (1 if (Q_x & S) else 0)
                assert lhs_id == rhs_id, f"Combinatorial identity failed for S={S}, x={pts4[idx]}"

        # Martingale M_{k_T}^{(r)} exact second moment and inner product with f
        M_vals = []
        for idx in range(M4):
            q_mask = 0
            for v in q_lists4[idx]:
                q_mask |= 1 << v
            val = sum(comps4[m][idx] for m in masks_r if (m & q_mask) == m)
            M_vals.append(val)
        assert sum(mu4[idx] * M_vals[idx] for idx in range(M4)) == 0
        EM2 = sum(mu4[idx] * M_vals[idx] ** 2 for idx in range(M4))
        W_r = sum(W_S[m] for m in masks_r)
        assert sum(mu4[idx] * fx4[idx] * M_vals[idx] for idx in range(M4)) == W_r
        R_r = sum(sum(delta4[i] for i in range(4) if (m >> i) & 1) * W_S[m] for m in masks_r)
        assert EM2 <= fact[r] * R_r, f"Martingale bound (8) failed at r={r}"
        assert W_r * W_r <= fact[r] * var4 * R_r

    # Check degree-4 bound: sum_{r=1}^4 (r-1)! = 1 + 1 + 2 + 6 = 10
    assert var4 <= 10 * R4
    print("  Suite 3 PASSED (Figure 1 exact + ANOVA + combinatorial identity + r=1..4 martingales).")


# ---------------------------------------------------------------------------
# Suite 4: Theorem 2(d) (Exact Root Decomposition & 2-Branch Separated Barrier)
# ---------------------------------------------------------------------------
def suite_4_root_decomposition():
    print("=== Suite 4: Theorem 2(d) (Exact Root Decomposition & 2-Branch Barrier) ===")

    # Ternary non-uniform root x0 in {0,1,2} with arbitrary non-separated subtrees on {x1, x2, x3}
    p = [[frac(1, 6), frac(1, 2), frac(1, 3)], [frac(2, 5), frac(3, 5)], [frac(1, 4), frac(3, 4)], [frac(1, 2), frac(1, 2)]]
    t_sub0 = TreeNode(
        var=1,
        children={
            0: TreeNode(var=2, children={0: TreeNode(value=8), 1: TreeNode(value=-3)}),
            1: TreeNode(var=3, children={0: TreeNode(value=1), 1: TreeNode(value=5)}),
        },
    )
    t_sub1 = TreeNode(
        var=2,
        children={
            0: TreeNode(var=3, children={0: TreeNode(value=-2), 1: TreeNode(value=7)}),
            1: TreeNode(var=1, children={0: TreeNode(value=4), 1: TreeNode(value=-6)}),
        },
    )
    t_sub2 = TreeNode(
        var=3,
        children={
            0: TreeNode(var=1, children={0: TreeNode(value=9), 1: TreeNode(value=0)}),
            1: TreeNode(var=2, children={0: TreeNode(value=-5), 1: TreeNode(value=2)}),
        },
    )
    t_full = TreeNode(var=0, children={0: t_sub0, 1: t_sub1, 2: t_sub2})
    st_full = exact_tree_stats(t_full, p)
    var_full = st_full[6]
    R_full = st_full[9]

    # Remap subtrees to 3-variable space (indices 0,1,2 representing x1,x2,x3)
    def shift_vars(node):
        if node.var is None:
            return TreeNode(value=node.value)
        return TreeNode(var=node.var - 1, children={k: shift_vars(ch) for k, ch in node.children.items()})

    sub_trees = [shift_vars(t_sub0), shift_vars(t_sub1), shift_vars(t_sub2)]
    p_sub = p[1:]
    sub_stats = [exact_tree_stats(ts, p_sub) for ts in sub_trees]
    pa = p[0]
    mu_sub = sub_stats[0][1]
    M_sub = len(mu_sub)
    means = [st[5] for st in sub_stats]
    vars_a = [st[6] for st in sub_stats]
    R_a = [st[9] for st in sub_stats]
    mean_m = sum(pa[a] * means[a] for a in range(3))
    var_m = sum(pa[a] * (means[a] - mean_m) ** 2 for a in range(3))

    # Exact LHS identity from Theorem 2(d)
    lhs_decomp = var_m + sum(pa[a] ** 2 * vars_a[a] for a in range(3))
    for a in range(3):
        for b in range(3):
            if a != b:
                lhs_decomp += pa[a] * pa[b] * frac(1, 2) * (vars_a[a] + vars_a[b])
    assert lhs_decomp == var_full

    # Exact RHS identity from Theorem 2(d)
    rhs_decomp = var_m + sum(pa[a] ** 2 * R_a[a] for a in range(3))
    for a in range(3):
        for b in range(3):
            if a != b:
                fa = sub_stats[a][3]
                fb = sub_stats[b][3]
                diff = [fa[i] - fb[i] for i in range(M_sub)]
                md = sum(mu_sub[i] * diff[i] for i in range(M_sub))
                var_diff = sum(mu_sub[i] * (diff[i] - md) ** 2 for i in range(M_sub))
                S_ab = sum(sub_stats[a][7][i] * sub_stats[b][8][i] for i in range(3))
                S_ba = sum(sub_stats[b][7][i] * sub_stats[a][8][i] for i in range(3))
                rhs_decomp += pa[a] * pa[b] * frac(1, 2) * (var_diff + S_ab + S_ba)
    assert rhs_decomp == R_full

    # Verify 2-branch uniform-root separated barrier (Var <= 2*R)
    p2b = [[frac(1, 2), frac(1, 2)]] + p_sub
    t_2b = TreeNode(var=0, children={0: t_sub0, 1: t_sub1})
    st_2b = exact_tree_stats(t_2b, p2b)
    assert st_2b[6] <= 2 * st_2b[9]
    print("  Suite 4 PASSED (exact ternary root decomposition identities + 2-branch barrier).")


# ---------------------------------------------------------------------------
# Suite 5: Theorem 3(a)-(b) (Forward-vs-Reverse witnesses + OR-tree projection refutation)
# ---------------------------------------------------------------------------
def exact_fwd_rev_closed_form(m, py, a_vals):
    """Exact Fraction (Var, R) for Forward-vs-Reverse OR-stopping T_m^{FR}."""
    assert len(a_vals) == m + 1
    p = Fraction(py)
    q = Fraction(1) - p
    a = [Fraction(v) for v in a_vals]

    mean = (q ** m) * a[m] + sum((q ** j) * p * a[j] for j in range(m))
    var = (q ** m) * (a[m] - mean) ** 2 + sum((q ** j) * p * (a[j] - mean) ** 2 for j in range(m))

    # Inf_0^{rho_2}(f)
    inf0 = Fraction(0)
    for j in range(m):
        inf0 += p * (q ** (m - 1)) * (a[j] - a[m - 1 - j]) ** 2
        for j2 in range(j + 1, m):
            inf0 += (p ** 2) * (q ** (j + m - 1 - j2)) * (a[j] - a[m - 1 - j2]) ** 2
    inf0 *= frac(1, 4)

    # I_r for r = 0..m-1
    I_r = []
    for r in range(m):
        val = p * (q ** m) * (a[r] - a[m]) ** 2
        for s in range(r + 1, m):
            val += (p ** 2) * (q ** s) * (a[r] - a[s]) ** 2
        I_r.append(val)

    rhs = inf0
    for r in range(m):
        dr = frac(1, 2) * (q ** r + q ** (m - 1 - r))
        infr = frac(1, 2) * (I_r[r] + I_r[m - 1 - r])
        rhs += dr * infr

    return var, rhs


def build_fwd_rev_tree(m, a_vals):
    """Explicitly construct TreeNode for T_m^{FR} for brute-force cross-check."""
    def make_chain(order, vals):
        # order[j] -> if 1 output vals[j], else continue; all 0 -> vals[m]
        node = TreeNode(value=Fraction(vals[m]))
        for idx in range(m - 1, -1, -1):
            node = TreeNode(var=order[idx], children={0: node, 1: TreeNode(value=Fraction(vals[idx]))})
        return node

    fwd = make_chain([j + 1 for j in range(m)], a_vals)
    rev = make_chain([m - j for j in range(m)], a_vals)
    return TreeNode(var=0, children={0: fwd, 1: rev})


def suite_5_theorem_3():
    print("=== Suite 5: Theorem 3(a)-(b) (Lower Bound Witnesses & Projection Refutation) ===")

    # 5A. Explicit integer witnesses from Theorem 3(a)
    witnesses = [
        (3, frac(4, 5), [0, 2, 30, 100], 11327, 10000, True),
        (8, frac(1, 2), [0, -5, -8, -4, 24, 98, 236, 441, 1000], 11706, 10000, True),
        (12, frac(1, 2), [0, -3, -7, -11, -13, -6, 24, 131, 435, 1145, 2466, 4448, 10000], 11774, 10000, False),
        (
            40,
            frac(1, 5),
            [0, 0, -1, -1, -2, -3, -3, -4, -5, -6, -6, -7, -7, -8, -8, -8, -7, -6, -4, -1,
             5, 13, 25, 42, 69, 107, 161, 237, 342, 484, 670, 909, 1209, 1577, 2015, 2527,
             3111, 3765, 4485, 5264, 10000],
            11844,
            10000,
            False,
        ),
    ]

    for m, py, a_vals, num_lb, den_lb, do_bruteforce in witnesses:
        var_cf, rhs_cf = exact_fwd_rev_closed_form(m, py, a_vals)
        # Strict cross-multiplied comparison (zero float!): var / rhs > num_lb / den_lb
        assert var_cf * den_lb > rhs_cf * num_lb, f"Witness m={m} failed threshold"
        # Also verify Theorem 2(d)(1) upper bound <= 2!
        assert var_cf <= 2 * rhs_cf
        if do_bruteforce:
            tr = build_fwd_rev_tree(m, a_vals)
            pl = [[frac(1, 2), frac(1, 2)]] + [[Fraction(1) - py, py]] * m
            st = exact_tree_stats(tr, pl)
            assert st[6] == var_cf, f"Brute-force Var mismatch at m={m}"
            assert st[9] == rhs_cf, f"Brute-force R mismatch at m={m}"

    # 5B. Theorem 3(b): Exact Walsh-Fourier + brute-force check of OR-tree projection refutation for k = 1..8!
    for k in range(1, 9):
        N = 1 << k
        # delta_i(T_k) = 2^{-(i-1)} for i = 0..k-1
        deltas = [frac(1, 1 << i) for i in range(k)]
        # Build exact h = L_{T_k}^{-1} g_0 on {-1, 1}^k (represented by bitmasks x in 0..2^k-1, bit i=1 -> x_i=+1, bit i=0 -> x_i=-1)
        # g(x) = 1 iff x == 0 (all -1). For every nonempty S (mask 1..N-1), g_hat(S) = (-1)^|S| / 2^k.
        # chi_S(x) = (-1)^{# of 0-bits of x in S} = (-1)^{|S| - popcount(x & S)}.
        # So g_hat(S) * chi_S(x) = (-1)^{popcount(x & S)} / 2^k !
        h_hat = {}
        quad_form = Fraction(0)
        for S in range(1, N):
            lam_S = sum(deltas[i] for i in range(k) if (S >> i) & 1)
            g_hat_S = frac(-1 if (S.bit_count() % 2 == 1) else 1, N)
            h_hat[S] = frac_div(g_hat_S, lam_S)
            quad_form += frac_div(g_hat_S * g_hat_S, lam_S)

        var_g = frac(1, N) * (Fraction(1) - frac(1, N))
        # Verify exact Theorem 3(b) algebraic lower bound: quad_form / var_g > k / 4
        assert 4 * quad_form > k * var_g

        # Direct brute-force check on all 2^k inputs for k <= 6!
        if k <= 6:
            # Evaluate h(x) directly on all 2^k points
            hx = []
            for x in range(N):
                val = Fraction(0)
                for S in range(1, N):
                    # chi_S(x): x_i = +1 if bit i of x is 1 else -1
                    neg_cnt = S.bit_count() - (x & S).bit_count()
                    chi = -1 if (neg_cnt % 2 == 1) else 1
                    val += h_hat[S] * chi
                hx.append(val)
            # Compute <h, L_{T_k} h> directly from coordinate flips!
            energy = Fraction(0)
            for i in range(k):
                bit = 1 << i
                # Inf_i^{rho_2}(h) = (1 / (4 * N)) * sum_x (h(x) - h(x ^ bit))^2
                # Wait: (x, x^(i)) differs with prob 1/2, times 1/2 from rho_2 -> 1/4!
                inf_i = frac(1, 4 * N) * sum((hx[x] - hx[x ^ bit]) ** 2 for x in range(N))
                energy += deltas[i] * inf_i
            assert energy == quad_form

            # Compute Pi_{T_k} h directly on the k+1 leaves of the OR-tree!
            # Leaf j (0 <= j < k): bits 0..j-1 are 0 (-1), bit j is 1 (+1).
            # Leaf k: x == 0 (all -1).
            proj_h = [Fraction(0)] * N
            for j in range(k):
                low_mask = (1 << j) - 1
                bit_j = 1 << j
                leaf_pts = [x for x in range(N) if (x & low_mask) == 0 and (x & bit_j) != 0]
                avg_leaf = frac_div(sum(hx[x] for x in leaf_pts), len(leaf_pts))
                for x in leaf_pts:
                    proj_h[x] = avg_leaf
            proj_h[0] = hx[0]

            # Mean of proj_h is 0 since mean of h is 0!
            assert sum(proj_h) == 0
            var_proj = frac_div(sum(v * v for v in proj_h), N)
            # Verify Var(Pi_{T_k} h) >= quad_form^2 / var_g and Var(Pi_{T_k} h) / energy > k / 4!
            assert var_proj * var_g >= quad_form * quad_form
            assert 4 * var_proj > k * energy

    print("  Suite 5 PASSED (4 exact rational witnesses + brute-force m=3,8 + k=1..8 projection refutation).")


# ---------------------------------------------------------------------------
# Suite 6: AST Purity Audit (zero float, zero complex, zero ast.Div, neg Pow, random)
# ---------------------------------------------------------------------------
def suite_6_ast_purity():
    print("=== Suite 6: AST Purity Audit ===")
    src_path = Path(__file__).resolve()
    tree = ast.parse(src_path.read_text(encoding="utf-8"), filename=str(src_path))
    allowed_imports = {"ast", "fractions", "itertools", "pathlib"}

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Forbidden import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"Forbidden from-import: {node.module}"
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in {"float", "complex"}, (
                f"Forbidden constant: {node.value!r}"
            )
        elif isinstance(node, ast.Div):
            raise AssertionError("Forbidden ast.Div (/) operator detected")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                raise AssertionError("Forbidden negative ast.Pow detected")
        elif isinstance(node, ast.Name):
            assert node.id not in {"float", "complex", "random", "pow"}, (
                f"Forbidden identifier: {node.id}"
            )

    print("  Suite 6 PASSED (pure stdlib; zero float/complex/ast.Div/neg-Pow/random).")


def main():
    suite_1_theorem_1()
    suite_2_ordered_and_depth2()
    suite_3_low_degree()
    suite_4_root_decomposition()
    suite_5_theorem_3()
    suite_6_ast_purity()
    print("\nALL 6 VERIFICATION SUITES PASSED: PASS")


if __name__ == "__main__":
    main()
